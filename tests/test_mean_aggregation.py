"""R106: the directed_mean variant averages the incoming messages instead of summing them."""
import pathlib
import sys

import torch
from torch_geometric.nn import GINEConv

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "experiments"), str(ROOT / "experiments" / "dirgnn"), str(ROOT / "experiments" / "phase3")]

import train as T  # noqa: E402


def test_mean_variant_is_degree_free():
    conv = next(c for c in T.make_model("directed_mean").modules() if isinstance(c, GINEConv))
    plain = next(c for c in T.make_model("directed").modules() if isinstance(c, GINEConv))
    assert conv.aggr == "mean" and plain.aggr == "add"
    x = torch.ones(4, 64)
    two = torch.tensor([[0, 1], [3, 3]])
    three = torch.tensor([[0, 1, 2], [3, 3, 3]])
    edge = conv.lin.in_channels
    e2, e3 = torch.zeros(2, edge), torch.zeros(3, edge)
    with torch.no_grad():
        conv.nn = torch.nn.Identity()
        plain.nn = torch.nn.Identity()
        plain.load_state_dict(conv.state_dict())
        # identical messages: the mean does not change with the degree, the sum does
        assert torch.allclose(conv(x, two, e2)[3], conv(x, three, e3)[3])
        assert not torch.allclose(plain(x, two, e2)[3], plain(x, three, e3)[3])
