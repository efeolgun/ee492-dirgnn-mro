"""Directed GNN and count decoder of the draft (Section I.D, Eqs. 6-7).

Layer (Dir-GNN, Rossi et al., LoG 2023, as in PyG's `DirGNNConv`): one convolution aggregates over in-neighbours
and one over out-neighbours, combined as alpha * out + (1 - alpha) * in. PyG's `DirGNNConv` takes no edge
attributes, and the draft puts the CIOs in them, so each direction is a `GINEConv` (Hu et al., ICLR 2020), which adds
a projection of the edge attributes to every message. In the out-direction the edges are flipped and keep their
attributes, so cell i hears from j with e_ij.

Decoder g(h_i, h_j, e_ij): an MLP whose 3 outputs are log rates of (L, E, P). The loss is the Poisson negative
log-likelihood of the counts, Eq. 7 (`torch.nn.PoissonNLLLoss(log_input=True)`: exp(z) - y z).

Input scaling [my choice, fixed]: counts and times through log1p, CIOs in units of 10 dB; the rest as they are.
"""
import torch
from torch import nn
from torch_geometric.nn import GINEConv

from mro.dirgnn.sample import EDGE_FEATURES, NODE_FEATURES

NODE_LOG = [NODE_FEATURES.index("mean_dwell")]
EDGE_LOG = [EDGE_FEATURES.index("crossings")]
EDGE_DB = [EDGE_FEATURES.index("cio"), EDGE_FEATURES.index("cio_reverse")]


def scale_inputs(x, edge_attr):
    """Optional edge features after the draft's are in dB (`crossing_sinr`) and scaled like the CIOs."""
    x, e = x.clone(), edge_attr.clone()
    x[:, NODE_LOG] = torch.log1p(x[:, NODE_LOG])
    e[:, EDGE_LOG] = torch.log1p(e[:, EDGE_LOG])
    db = EDGE_DB + list(range(len(EDGE_FEATURES), e.shape[1]))
    e[:, db] = e[:, db] / 10.0
    return x, e


def mlp(i, h, o):
    return nn.Sequential(nn.Linear(i, h), nn.ReLU(), nn.Linear(h, o))


class DirEdgeConv(nn.Module):
    def __init__(self, channels, edge_dim, alpha=0.5):
        super().__init__()
        self.alpha = alpha
        self.conv_in = GINEConv(mlp(channels, channels, channels), edge_dim=edge_dim)
        self.conv_out = GINEConv(mlp(channels, channels, channels), edge_dim=edge_dim)

    def forward(self, x, edge_index, edge_attr):
        x_in = self.conv_in(x, edge_index, edge_attr)
        x_out = self.conv_out(x, edge_index.flip([0]), edge_attr)
        return self.alpha * x_out + (1.0 - self.alpha) * x_in


class UndirEdgeConv(nn.Module):
    """Ablation: one convolution over the edges taken both ways, so in- and out-neighbours are not told apart."""
    def __init__(self, channels, edge_dim):
        super().__init__()
        self.conv = GINEConv(mlp(channels, channels, channels), edge_dim=edge_dim)

    def forward(self, x, edge_index, edge_attr):
        return self.conv(x, torch.cat([edge_index, edge_index.flip([0])], dim=1), torch.cat([edge_attr, edge_attr]))


class DirGNN(nn.Module):
    """`layers` = 0 gives the decoder on the encoded node features alone (no message passing); `extra_edge` optional
    edge features follow the draft's."""
    def __init__(self, hidden=64, layers=2, alpha=0.5, directed=True, extra_edge=0):
        super().__init__()
        n_in, e_in = len(NODE_FEATURES), len(EDGE_FEATURES) + extra_edge
        self.encode = nn.Linear(n_in, hidden)
        conv = (lambda: DirEdgeConv(hidden, e_in, alpha)) if directed else (lambda: UndirEdgeConv(hidden, e_in))
        self.convs = nn.ModuleList(conv() for _ in range(layers))
        self.decode = mlp(2 * hidden + e_in, hidden, 3)

    def forward(self, x, edge_index, edge_attr):
        """Log rates (m, 3) of L, E, P on each edge."""
        x, e = scale_inputs(x, edge_attr)
        h = self.encode(x)
        for conv in self.convs:
            h = torch.relu(conv(h, edge_index, e))
        i, j = edge_index
        return self.decode(torch.cat([h[i], h[j], e], dim=1))


poisson_nll = nn.PoissonNLLLoss(log_input=True, full=False, reduction="sum")
