"""Train the draft's Dir-GNN on varied-W samples and score it on held-out networks (draft I.D, Eq. 7).

Run from the repository root:  uv run python experiments/dirgnn/train.py [--sampler iid|shift]
(the W sampler of the training data, experiments/dirgnn/data.py). --seeds and --variants train other seeds or only
some variants [added 07.12.2026, run register R76: a replication with new training seeds]; the report of seeds other
than 0, 1, 2 is prediction_<sampler>_seeds<first>-<last>.json. --train-nets K trains on the first K training networks
only (limited data, the proposal's from-scratch baseline of the transfer test; run register E2): models in
models/<sampler>_train<K>, report prediction_<sampler>_train<K>.json; validation and test sets unchanged.

Variants:
  directed    the draft: Dir-GNN layers (alpha 0.5) with edge attributes (mro/dirgnn/model.py);
  undirected  ablation: one convolution over the edges taken both ways;
  no_mp       ablation: no message passing (the decoder sees each end's own features and e_ij);
  null        one constant rate per label (the training mean).
Score on the test networks: mean Poisson deviance per edge and interval, total and per label, and
D2 = 1 - D / D_null (the share of the null deviance the model explains). "reverse" scores each edge's labels
with the prediction of its reverse edge: if it is no worse, the predictions carry no direction.
Training [my choices]: Adam, lr 1e-3, 32 samples per batch, at most 200 epochs, keep the epoch with the
lowest validation loss, stop after 20 epochs without a better one; hidden 64, 2 layers; seeds 0, 1, 2.
"""
import argparse
import json

import numpy as np
import torch
from torch_geometric.data import Batch, Data
from torch_geometric.nn import GINEConv
from torch_geometric.nn.resolver import aggregation_resolver

import data as D
from mro.dirgnn.model import DirGNN, poisson_nll
from mro.dirgnn.sample import LABELS

VARIANTS = {"directed": dict(layers=2, directed=True), "undirected": dict(layers=2, directed=False),
            "no_mp": dict(layers=0), "directed_mean": dict(layers=2, directed=True)}
# "directed_mean" (run register R106): the directed model with the mean of the incoming messages instead of their sum,
# so a node's message does not grow with its degree (the 13 -> 7 transfer diagnosis R96 blamed the sum). Set here,
# outside mro/, so the simulator's code digest and every cache stay as they are.
MEAN_AGGREGATION = {"directed_mean"}


def make_model(variant):
    model = DirGNN(**VARIANTS[variant], extra_edge=D.EXTRA_EDGE)
    if variant in MEAN_AGGREGATION:
        for conv in model.modules():
            if isinstance(conv, GINEConv):
                conv.aggr, conv.aggr_module = "mean", aggregation_resolver("mean")
    return model
SEEDS = (0, 1, 2)


def model_dir(sampler, train_nets=None):
    return D.RESULTS / "models" / (sampler if train_nets is None else f"{sampler}_train{train_nets}")


def to_data(s):
    return Data(x=torch.tensor(s.x, dtype=torch.float32), edge_index=torch.tensor(s.edge_index, dtype=torch.long),
                edge_attr=torch.tensor(s.edge_attr, dtype=torch.float32), y=torch.tensor(s.y, dtype=torch.float32))


def log_rates(model, batch):
    return model(batch.x, batch.edge_index, batch.edge_attr)


def loss_of(model, batch):
    with torch.no_grad():
        return float(poisson_nll(log_rates(model, batch), batch.y))


def fit(train, val, variant, seed, epochs=200, patience=20, batch_size=32):
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    model = make_model(variant)
    opt = torch.optim.Adam(model.parameters(), lr=1e-3)
    val_batch = Batch.from_data_list(val)
    best, best_state, since = np.inf, None, 0
    for _ in range(epochs):
        model.train()
        order = rng.permutation(len(train))
        for k in range(0, len(train), batch_size):
            b = Batch.from_data_list([train[i] for i in order[k:k + batch_size]])
            opt.zero_grad()
            poisson_nll(log_rates(model, b), b.y).backward()
            opt.step()
        model.eval()
        v = loss_of(model, val_batch)
        if v < best - 1e-6:
            best, best_state, since = v, {k: t.clone() for k, t in model.state_dict().items()}, 0
        else:
            since += 1
            if since >= patience:
                break
    model.load_state_dict(best_state)
    return model


def deviance(y, mu):
    """Poisson deviance per element: 2 (y log(y / mu) - (y - mu))."""
    with np.errstate(divide="ignore", invalid="ignore"):
        t = np.where(y > 0, y * np.log(y / mu), 0.0)
    return 2.0 * (t - (y - mu))


def reverse_index(edge_index):
    """Per edge, the position of its reverse edge in the graph (-1 if none)."""
    pos = {(int(a), int(b)): k for k, (a, b) in enumerate(edge_index.T)}
    return np.array([pos.get((int(b), int(a)), -1) for a, b in edge_index.T])


def pooled_reverse(samples):
    """`reverse_index` over samples stacked in one array."""
    out, off = [], 0
    for s in samples:
        r = reverse_index(s.edge_index)
        out.append(np.where(r >= 0, r + off, -1))
        off += len(r)
    return np.concatenate(out)


def scores(y, mu, mu_null, rev):
    d, d0 = deviance(y, mu), deviance(y, mu_null)
    has_rev = rev >= 0
    d_rev = deviance(y[has_rev], mu[rev[has_rev]])
    out = {"deviance": float(d.sum(1).mean()), "D2": float(1 - d.sum() / d0.sum()),
           "deviance_on_reversible": float(d[has_rev].sum(1).mean()),
           "deviance_reverse_prediction": float(d_rev.sum(1).mean())}
    for k, name in enumerate(LABELS):  # None when the test set has no event of that label
        out[f"D2_{name}"] = float(1 - d[:, k].sum() / d0[:, k].sum()) if y[:, k].any() else None
    return out


def predict(model, samples):
    with torch.no_grad():
        return [torch.exp(log_rates(model, Batch.from_data_list([to_data(s)]))).numpy() for s in samples]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--sampler", choices=["iid", "shift"], default="iid")
    p.add_argument("--seeds", type=int, nargs="+", default=list(SEEDS))
    p.add_argument("--variants", nargs="+", choices=VARIANTS, default=list(VARIANTS))
    p.add_argument("--layout", choices=D.LAYOUTS, default="large", help="cell layout (data.setup)")
    p.add_argument("--train-nets", type=int, help="train on the first K training networks only (limited data)")
    D.add_arguments(p)
    args = p.parse_args()
    if args.train_nets is not None and not 0 < args.train_nets < len(D.TRAIN_NETS):
        p.error(f"--train-nets must be in 1..{len(D.TRAIN_NETS) - 1}")
    D.setup(args.model, args.graph, args.features, early_window_s=args.early_window, layout=args.layout,
            sinr_noise_db=args.sinr_noise, obs_steps=args.obs_steps)
    sampler = args.sampler
    train_s, val_s, test_s = D.datasets(sampler, args.train_nets)
    train, val = [to_data(s) for s in train_s], [to_data(s) for s in val_s]
    y_train = np.concatenate([s.y for s in train_s])
    y = np.concatenate([s.y for s in test_s])
    rev = pooled_reverse(test_s)
    null = np.broadcast_to(y_train.mean(0), y.shape)
    report = {"samples": {"train": len(train_s), "val": len(val_s), "test": len(test_s)},
              "edge_intervals_test": int(y.shape[0]), "label_means_train": y_train.mean(0).tolist(),
              "zero_share_test": (y == 0).mean(0).tolist(), "null": scores(y, null, null, rev)}
    folder = model_dir(sampler, args.train_nets)
    folder.mkdir(parents=True, exist_ok=True)
    for variant in args.variants:
        for seed in args.seeds:
            model = fit(train, val, variant, seed)
            torch.save(model.state_dict(), folder / f"{variant}_seed{seed}.pt")
            mu = np.concatenate(predict(model, test_s))
            report[f"{variant}_seed{seed}"] = scores(y, mu, null, rev)
            print(variant, seed, report[f"{variant}_seed{seed}"], flush=True)
    tag = "" if args.seeds == list(SEEDS) else f"_seeds{args.seeds[0]}-{args.seeds[-1]}"
    tag += "" if args.train_nets is None else f"_train{args.train_nets}"
    with open(D.RESULTS / f"prediction_{sampler}{tag}.json", "w") as fh:
        json.dump(report, fh, indent=1)


if __name__ == "__main__":
    main()
