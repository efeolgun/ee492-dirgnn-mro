"""Step 5 of the revised plan: failure-ratio estimators for the direction rule.

Every estimator sees ONE observation run (80 s) of a network at a CIO matrix and
predicts, for each directed neighbour edge i -> j, four long-run rates per
user-minute: the weighted late count L, the weighted early count E, the
handover attempts A and the number of late or early events
(mro/cio_update.py, `late_early_counts`). The direction rule is then applied to
the predicted long-run counts (rates x the long-run user-minutes): +1 / 0 / -1
from the predicted lateness balance d = (L - E) / A with the same dead band tau
and the same minimum of N_MIN events as the ceiling. For raw f/h this is the
rule on the observation's counts scaled to the long run, so one observed event
is enough (19 runs x 1 event >= 5).

The truth for one observation is the long-run count of the same network at the
same CIO matrix: the other 19 runs of the observation set (leave one out), the
same amount of traffic as the ceiling of experiments/phase3/headroom.py. The
long-run decision applies the direction rule to those pooled counts, with the
ceiling's minimum of N_MIN late or early events.

Edges in scope: the directed pairs with at least one attempt or one late or
early event in the long-run pool, a stand-in for the neighbour relation table a
network builds over time (ANR). Scope and graph are the same for every estimator.

Estimators:
- raw f/h: the observation's own counts, the rule with n_min = 1 or N_MIN;
- empirical Bayes f/h (Casella, 1985): the late and early ratios of each edge
  shrunk toward the observation's own network-wide ratios, with a prior
  strength (pseudo-attempts) set by the method of moments from the training
  networks' long-run ratios: m = p (1 - p) / v - 1, p the mean ratio and v the
  between-edge variance of the true ratios;
- MLP on the features of the edge (its own counts, the reverse edge's counts,
  CIO_ij, CIO_ji, Hys, TTT, the loads of both cells);
- cell GNN, undirected: GraphSAGE on the symmetric cell graph (node features =
  cell totals), then an edge head on [h_i, h_j, x_ij, x_ji];
- edge-centred directed GNN: message passing on the line graph, one node per
  directed relation i -> j, with typed links to its reverse j -> i, to the
  relations that leave the same cell (i -> k), enter the same cell (k -> j),
  continue the path (j -> k) and lead into it (k -> i) (RGCN, Schlichtkrull et
  al. 2018; the line-graph idea after Salvatori et al., arXiv 2603.24634);
- the same line-graph model with direction removed: one link type for all.
The learned models share the loss (Poisson negative log-likelihood of the
long-run counts with the long-run user-minutes as exposure), the optimiser and
the training budget. [My choices, fixed before any result: hidden size 64, two
message-passing layers, Adam with learning rate 1e-3 and weight decay 1e-4,
batches of 16 graphs, at most 300 epochs with early stopping on the validation
loss (patience 30), three training seeds per model.]
"""
import numpy as np
import torch
from torch import nn
from torch_geometric.data import Data
from torch_geometric.nn import RGCNConv, SAGEConv

from mro.cio_update import COUNTS, TAU, direction_from_balance, late_early_counts  # noqa: F401

COUNT_FEATURES = ("handovers", "too_late", "too_early", "wrong_cell", "wrong_cell_reest", "ping_pong")
RELATIONS = ("reverse", "same_source", "same_target", "continues", "leads_in")
HIDDEN = 64
LR = 1e-3
WEIGHT_DECAY = 1e-4
BATCH = 16
MAX_EPOCHS = 300
PATIENCE = 30


# ---------------------------------------------------------------- samples

def sum_counts(recs):
    out = {k: np.zeros_like(recs[0]["counts"][k], dtype=float) for k in COUNTS}
    for r in recs:
        for k in COUNTS:
            out[k] += r["counts"][k]
    return out


def make_sample(obs, target_recs, n_min):
    """One sample: an observation record and the long-run truth from `target_recs` (same network, CIO, Hys, TTT)."""
    n = obs["cio"].shape[0]
    tc = sum_counts(target_recs)
    late, early, attempts, events = late_early_counts(tc)
    scope = (attempts > 0) | (events > 0)
    np.fill_diagonal(scope, False)
    src, dst = np.nonzero(scope)
    exposure = sum(r["user_minutes"] for r in target_recs)
    balance = np.where(attempts > 0, (late - early) / np.maximum(attempts, 1), 0.0)
    decision = direction_from_balance(balance, events, TAU, n_min)
    return {
        "n": n, "src": src, "dst": dst, "obs": obs,
        "target": np.stack([late[src, dst], early[src, dst], attempts[src, dst], events[src, dst]],
                           axis=1).astype(float),
        "exposure": float(exposure), "truth_decision": decision[src, dst],
        "truth_balance": balance[src, dst],
    }


def samples_leave_one_out(recs, n_min):
    """Each run of a set (same network and setting) as the observation, the others as the long-run truth."""
    return [make_sample(recs[i], recs[:i] + recs[i + 1:], n_min) for i in range(len(recs))]


# ---------------------------------------------------------------- features

def edge_features(s):
    """Per-edge input features from the observation only: (num_edges, F)."""
    o, src, dst = s["obs"], s["src"], s["dst"]
    um = o["user_minutes"]
    c = {k: o["counts"][k].astype(float) / um for k in COUNT_FEATURES}
    veh = o["vehicle_ho"] / um
    stay = np.where(o["counts"]["handovers"] > 0, o["stay_steps"] / np.maximum(o["counts"]["handovers"], 1), 0.0)
    stay = stay * 0.2  # seconds
    load = o["load_user_steps"] / o["load_user_steps"].sum() * s["n"]  # 1 = an average cell
    cols = []
    for a, b in ((src, dst), (dst, src)):  # the edge itself, then its reverse
        cols += [np.log1p(c[k][a, b]) for k in COUNT_FEATURES]
        cols += [np.log1p(veh[a, b]), np.log1p(stay[a, b])]
    cols += [o["cio"][src, dst] / 8.0, o["cio"][dst, src] / 8.0,
             np.full(len(src), o["hys"] / 4.0), np.full(len(src), o["ttt"] * 0.2),
             load[src], load[dst]]
    return np.stack(cols, axis=1).astype(np.float32)


def cell_features(s):
    """Per-cell totals from the observation (for the cell GNN): (n, F)."""
    o = s["obs"]
    um = o["user_minutes"]
    cols = []
    for k in COUNT_FEATURES:
        m = o["counts"][k].astype(float) / um
        cols += [np.log1p(m.sum(axis=1)), np.log1p(m.sum(axis=0))]
    cols.append(o["load_user_steps"] / o["load_user_steps"].sum() * s["n"])
    cols.append(np.log1p(o["vehicle_ho"].sum(axis=1) / um))
    return np.stack(cols, axis=1).astype(np.float32)


def line_graph(src, dst, typed=True):
    """Links between directed relations: (edge_index (2, M), edge_type (M,))."""
    pairs, types = [], []
    for a in range(len(src)):
        for b in range(len(src)):
            if a == b:
                continue
            i, j, k, m = src[a], dst[a], src[b], dst[b]
            if (k, m) == (j, i):
                t = 0
            elif k == i:
                t = 1
            elif m == j:
                t = 2
            elif k == j:
                t = 3   # b = j -> m continues a = i -> j
            elif m == i:
                t = 4   # b = k -> i leads into a
            else:
                continue
            pairs.append((b, a))  # message from b to a
            types.append(t if typed else 0)
    if not pairs:
        return torch.zeros((2, 0), dtype=torch.long), torch.zeros(0, dtype=torch.long)
    return torch.tensor(pairs, dtype=torch.long).t().contiguous(), torch.tensor(types, dtype=torch.long)


def to_data(s, typed=True):
    x = torch.from_numpy(edge_features(s))
    lei, let = line_graph(s["src"], s["dst"], typed)
    cell_edges = np.unique(np.concatenate([np.stack([s["src"], s["dst"]]), np.stack([s["dst"], s["src"]])], axis=1),
                           axis=1)
    return Data(x=x, line_edge_index=lei, line_edge_type=let,
                cell_x=torch.from_numpy(cell_features(s)), cell_edge_index=torch.from_numpy(cell_edges).long(),
                src=torch.from_numpy(s["src"]).long(), dst=torch.from_numpy(s["dst"]).long(),
                y=torch.from_numpy(s["target"]).float(), exposure=torch.tensor([s["exposure"]]),
                ncell=s["n"], num_nodes=len(s["src"]))


def collate(datas):
    """Batch graphs by hand: line-graph nodes and cells are offset separately."""
    xs, lei, let, cx, cei, src, dst, y, exp_e = [], [], [], [], [], [], [], [], []
    node_off = cell_off = 0
    for d in datas:
        xs.append(d.x)
        lei.append(d.line_edge_index + node_off)
        let.append(d.line_edge_type)
        cx.append(d.cell_x)
        cei.append(d.cell_edge_index + cell_off)
        src.append(d.src + cell_off)
        dst.append(d.dst + cell_off)
        y.append(d.y)
        exp_e.append(d.exposure.expand(d.x.shape[0]))
        node_off += d.x.shape[0]
        cell_off += d.ncell
    return {"x": torch.cat(xs), "line_edge_index": torch.cat(lei, 1), "line_edge_type": torch.cat(let),
            "cell_x": torch.cat(cx), "cell_edge_index": torch.cat(cei, 1), "src": torch.cat(src),
            "dst": torch.cat(dst), "y": torch.cat(y), "exposure": torch.cat(exp_e)}


# ---------------------------------------------------------------- models

class MLP(nn.Module):
    def __init__(self, f_edge, f_cell):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(f_edge, HIDDEN), nn.ReLU(), nn.Linear(HIDDEN, HIDDEN), nn.ReLU(),
                                 nn.Linear(HIDDEN, 4))

    def forward(self, b):
        return self.net(b["x"])


class CellGNN(nn.Module):
    """Undirected GraphSAGE on cells, edge head on [h_i, h_j, x_ij] (x_ij holds the reverse edge's counts too)."""

    def __init__(self, f_edge, f_cell):
        super().__init__()
        self.inp = nn.Linear(f_cell, HIDDEN)
        self.convs = nn.ModuleList([SAGEConv(HIDDEN, HIDDEN) for _ in range(2)])
        self.head = nn.Sequential(nn.Linear(2 * HIDDEN + f_edge, HIDDEN), nn.ReLU(), nn.Linear(HIDDEN, 4))

    def forward(self, b):
        h = torch.relu(self.inp(b["cell_x"]))
        for conv in self.convs:
            h = torch.relu(conv(h, b["cell_edge_index"])) + h
        return self.head(torch.cat([h[b["src"]], h[b["dst"]], b["x"]], dim=1))


class LineGNN(nn.Module):
    """RGCN on the directed line graph (typed=False: one relation type, direction removed)."""

    def __init__(self, f_edge, f_cell, relations=len(RELATIONS)):
        super().__init__()
        self.inp = nn.Linear(f_edge, HIDDEN)
        self.convs = nn.ModuleList([RGCNConv(HIDDEN, HIDDEN, relations, aggr="mean") for _ in range(2)])
        self.relations = relations
        self.head = nn.Sequential(nn.Linear(HIDDEN + f_edge, HIDDEN), nn.ReLU(), nn.Linear(HIDDEN, 4))

    def forward(self, b):
        h = torch.relu(self.inp(b["x"]))
        types = b["line_edge_type"] if self.relations > 1 else torch.zeros_like(b["line_edge_type"])
        for conv in self.convs:
            h = torch.relu(conv(h, b["line_edge_index"], types)) + h
        return self.head(torch.cat([h, b["x"]], dim=1))


def poisson_nll(log_rate, b):
    """Poisson NLL of the long-run counts y with mean exposure * rate (constant terms dropped)."""
    mu = torch.exp(log_rate) * b["exposure"][:, None]
    return (mu - b["y"] * torch.log(mu + 1e-12)).sum() / b["y"].shape[0]


def train_model(kind, train, val, seed, log=None):
    """Fit one model; returns it in eval mode. `train`/`val` are lists of Data."""
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    f_edge, f_cell = train[0].x.shape[1], train[0].cell_x.shape[1]
    model = {"mlp": lambda: MLP(f_edge, f_cell), "cell_gnn": lambda: CellGNN(f_edge, f_cell),
             "line_gnn": lambda: LineGNN(f_edge, f_cell),
             "line_gnn_nodir": lambda: LineGNN(f_edge, f_cell, relations=1)}[kind]()
    opt = torch.optim.Adam(model.parameters(), lr=LR, weight_decay=WEIGHT_DECAY)
    val_b = collate(val)
    best, best_state, wait = np.inf, None, 0
    for epoch in range(MAX_EPOCHS):
        model.train()
        order = rng.permutation(len(train))
        for k in range(0, len(order), BATCH):
            b = collate([train[i] for i in order[k:k + BATCH]])
            opt.zero_grad()
            loss = poisson_nll(model(b), b)
            loss.backward()
            opt.step()
        model.eval()
        with torch.no_grad():
            v = float(poisson_nll(model(val_b), val_b))
        if v < best - 1e-6:
            best, best_state, wait = v, {k: t.clone() for k, t in model.state_dict().items()}, 0
        else:
            wait += 1
            if wait >= PATIENCE:
                break
    model.load_state_dict(best_state)
    model.eval()
    if log:
        log(f"{kind} seed {seed}: stopped after {epoch + 1} epochs, best validation loss {best:.4f}")
    return model


def predict_model(models, datas):
    """Mean predicted rates (per user-minute) over the training seeds: list of (E, 3) arrays."""
    out = []
    with torch.no_grad():
        for d in datas:
            b = collate([d])
            out.append(np.mean([np.exp(m(b).numpy()) for m in models], axis=0))
    return out


# ---------------------------------------------------------------- simple estimators

def raw_rates(s):
    """The observation's own L, E, A and events per user-minute on the edges in scope."""
    late, early, attempts, events = late_early_counts(s["obs"]["counts"])
    um = s["obs"]["user_minutes"]
    src, dst = s["src"], s["dst"]
    return np.stack([late[src, dst], early[src, dst], attempts[src, dst], events[src, dst]], axis=1) / um


def eb_strength(samples):
    """Prior strength m (pseudo-attempts) by the method of moments from long-run ratios (training samples)."""
    out = {}
    for col, name in ((0, "late"), (1, "early")):
        ratios, weights = [], []
        for s in samples:
            a = s["target"][:, 2]
            keep = a > 0
            r = s["target"][keep, col] / a[keep]
            p_net = s["target"][keep, col].sum() / a[keep].sum()
            ratios.append(r - p_net)
            weights.append(np.full(keep.sum(), p_net))
        dev = np.concatenate(ratios)
        p = np.concatenate(weights)
        v = float(np.mean(dev ** 2))           # between-edge variance around each network's own ratio
        pbar = float(p.mean())
        out[name] = max(pbar * (1 - pbar) / v - 1.0, 0.0)
    return out


def eb_rates(s, strength):
    """Shrink each edge's late and early ratios toward the observation's network-wide ratios."""
    rates = raw_rates(s)
    L, E, A, ev = rates.T
    um = s["obs"]["user_minutes"]
    a_cnt = A * um
    late_all, early_all, att_all, _ = late_early_counts(s["obs"]["counts"])
    tot = max(att_all.sum(), 1)
    pl, pe = late_all.sum() / tot, early_all.sum() / tot
    ml, me = strength["late"], strength["early"]
    rl = np.where(a_cnt + ml > 0, (L * um + ml * pl) / np.maximum(a_cnt + ml, 1e-12), pl)
    re = np.where(a_cnt + me > 0, (E * um + me * pe) / np.maximum(a_cnt + me, 1e-12), pe)
    # rates with the ratios shrunk; attempts and events as observed (at least one pseudo-attempt, so d is defined)
    a_rate = np.maximum(A, 1.0 / um)
    return np.stack([rl * a_rate, re * a_rate, a_rate, ev], axis=1)


# ---------------------------------------------------------------- scoring

def decisions(rates, exposure, n_min, tau=TAU):
    """The direction rule on predicted long-run counts: rates (L, E, A, events) per user-minute x exposure."""
    L, E, A, ev = (rates * exposure).T
    d = np.where(A > 0, (L - E) / np.maximum(A, 1e-12), 0.0)
    enough = ev >= n_min - 1e-9
    return np.where(enough & (d > tau), 1, np.where(enough & (d < -tau), -1, 0))


def score(pred_dec, true_dec, pred_rates=None, samples=None):
    """Agreement of decisions with the long-run decisions, and the Poisson deviance of L and E."""
    p, t = np.concatenate(pred_dec), np.concatenate(true_dec)
    out = {"edges": int(len(t)), "agreement": float((p == t).mean()),
           "truth_moves": float((t != 0).mean()),
           "recall_moves": float((p[t != 0] == t[t != 0]).mean()) if (t != 0).any() else float("nan"),
           "wrong_direction": float(((p * t) < 0).mean()),
           "moves_where_truth_stays": float((p[t == 0] != 0).mean()) if (t == 0).any() else float("nan")}
    # Cohen's kappa over the three classes
    classes = (-1, 0, 1)
    po = out["agreement"]
    pe = sum((p == c).mean() * (t == c).mean() for c in classes)
    out["kappa"] = float((po - pe) / (1 - pe)) if pe < 1 else float("nan")
    if pred_rates is not None:
        # mean Poisson deviance per edge; a predicted mean of 0 is floored at 0.01 events
        dev = np.zeros(2)
        for r, s in zip(pred_rates, samples):
            mu = np.maximum(r[:, :2] * s["exposure"], 1e-2)
            y = s["target"][:, :2]
            dev += 2 * (np.where(y > 0, y * np.log(np.maximum(y, 1e-12) / mu), 0.0) - (y - mu)).sum(axis=0)
        n = sum(len(s["src"]) for s in samples)
        out["deviance_late"], out["deviance_early"] = float(dev[0] / n), float(dev[1] / n)
    return out
