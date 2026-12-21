"""Closed loop of the draft (Section I.E) on the test networks against its rivals, scored on unseen traffic.

Run from the repository root (after train.py):
    uv run python experiments/dirgnn/loop.py                 # greedy, delta 1 dB, lambda 1
    uv run python experiments/dirgnn/loop.py --update eq8 --eta 10

Per test network (100-109), from W = 0 at Hys 3 dB, TTT 0, each iteration t = 0, 1, ...:
  1. observe one run at W_t (traffic net*100 + 85 + t) and build its sample;
  2. propose W' from the predicted rates: greedy (per edge, the Q value within delta of its offset that
     minimises the predicted L + E + lambda P; --pair adds the reverse edge's) or Eqs. 8-9; offsets kept in
     the training range -3..+3 dB;
  3. acceptance on the gate runs (traffic + 95..99, the same at W_t and W'), the check of
     experiments/phase3/headroom.py: the problem rate does not rise and useful handovers stay >= 90% of W = 0;
  4. stop at the first rejection, when nothing moves, or after 10 iterations. With --backoff K (greedy only), a
     rejected proposal is first cut to the half of its moved edges with the largest predicted gain and gated again,
     at most K times [added 06.12.2026: the simultaneous greedy step moves every edge at once and so acts as a common
     shift (independent audit, Y2); the cut lets single edges be accepted without a gate run per edge].
The predictor is the mean of the three trained "directed" models (train.py). [My choice: averaging the
training seeds lowers the variance of one fit.] With --trained-on M the models trained on failure model M (same graph
and features) are used on this model's networks, a transfer check; the run's folder starts with from_M_. With
--seeds the models of other training seeds are used (train.py --seeds); the folder then starts with seeds<a>-<b>_.
With --train-nets K the models trained on the first K training networks only (train.py --train-nets, limited data);
the folder then starts with train<K>_. The rivals stay tuned on all training networks.
With --message-scale S every GINEConv message sum of the loaded models is multiplied by S before the node update (a
diagnostic probe of the transfer, run register R96: S = 2 gives 13-cell models on 7 cells as many summed messages per
cell as in training on graph full; not a method); the folder then starts with msg<S>_.
Rivals on the same test traffic (+ 50..59):
  zero      W = 0;
  common    one offset on every cell pair, value in -3..+3 dB with the lowest problem rate on the training
            networks (200-231, traffic + 0..2): tuned without the test networks;
  common_graph  the same, but only on the network's graph edges (0 dB elsewhere), tuned the same way: the
            pairs the Dir-GNN can set (independent audit, 05.12.2026);
  common_fine  one hysteresis for every pair (CIO 0) on the standard 0.5 dB Hysteresis grid (TS 36.331), Hys_eff
            0..4 dB, tuned like "common": the flat rival without the 1 dB Q-OffsetRange grid [added 05.12.2026:
            on UMi + measurement error, the 1 dB grid made a pair-greedy Dir-GNN look better on handovers];
  random    the proposal's baseline (b): every graph edge's offset uniform in -3..+3 dB;
  rule      the direction rule of Phase 3 (experiments/phase3/headroom.py) on the gate runs, so it sees what
            the Dir-GNN's acceptance sees;
  rule_eb   the same rule on empirical Bayes rates (`mro.cio_update.eb_rates`) instead of a minimum event count: a
            standard statistical estimator for sparse per-edge counts [added 05.12.2026, the author].
Comparison as in Phase 3: per network, the mean paired difference over the test runs (problems per
user-minute); over the 10 networks, its mean with a t-based 95% CI.
"""
import argparse
import json
import pathlib

import numpy as np
import pandas as pd
import torch
from torch_geometric.data import Batch
from torch_geometric.nn import GINEConv

import data as D
from data import C
from headroom import USEFUL_SHARE, direction_loop, gate, test_rows
from mro.dirgnn.update import eq8_update, greedy_update
from train import SEEDS, VARIANTS, make_model, model_dir, to_data

MAX_ITERATIONS = 10  # observations use traffic + 85..94, never a gate run
COMMON_VALUES = list(range(-D.W_MAX_DB, D.W_MAX_DB + 1))
FINE_HYS = [x / 2 for x in range(9)]  # Hys_eff 0, 0.5, ..., 4 dB


def load_models(variant="directed", sampler="iid", folder=None, seeds=SEEDS):
    """The trained seeds of `variant` from `folder` (default: this model's models/<sampler>)."""
    folder = folder or model_dir(sampler)
    out = []
    for seed in seeds:
        m = make_model(variant)
        m.load_state_dict(torch.load(folder / f"{variant}_seed{seed}.pt"))
        out.append(m.eval())
    return out


def scale_messages(model, s):
    """Multiply the summed messages of every GINEConv of `model` by s (its (1 + eps) x term and MLP unchanged)."""
    for conv in model.modules():
        if isinstance(conv, GINEConv):
            conv.propagate = (lambda plain: lambda *a, **k: s * plain(*a, **k))(conv.propagate)
    return model


def predictor(models, sample):
    """predict(edge_attr) -> mean predicted rates (m, 3) on the sample's graph and node features."""
    def predict(edge_attr):
        s = to_data(sample)
        s.edge_attr = torch.tensor(edge_attr, dtype=torch.float32)
        b = Batch.from_data_list([s])
        with torch.no_grad():
            return np.mean([torch.exp(m(b.x, b.edge_index, b.edge_attr)).numpy() for m in models], axis=0)
    return predict


def propose(models, sample, cio, args):
    """The proposed CIO matrix and each graph edge's predicted gain (zeros for Eq. 8, which has none)."""
    predict = predictor(models, sample)
    gain = np.zeros(sample.edge_index.shape[1])
    if args.update == "greedy":
        new, gain = greedy_update(cio, sample.edge_index, sample.edge_attr, predict, args.lam, args.delta, args.pair,
                                  return_gain=True)
    else:
        f = sample.edge_attr[:, 2]  # crossings
        new = eq8_update(cio, sample.edge_index, predict(sample.edge_attr), f, args.eta, args.lam)
    return np.clip(new, -D.W_MAX_DB, D.W_MAX_DB), gain


def cut(cio, cand, edge_index, gain):
    """`cand` kept only on the half (rounded up) of its moved edges with the largest predicted gain."""
    i, j = edge_index
    moved = np.flatnonzero(cand[i, j] != cio[i, j])
    keep = moved[np.argsort(-gain[moved], kind="stable")[:(len(moved) + 1) // 2]]
    out = cio.copy()
    out[i[keep], j[keep]] = cand[i[keep], j[keep]]
    return out


def gate_traffic(net):
    return [net * 100 + 95 + k for k in range(5)]


def gate_runs(net, cio):
    return C.runs(C.jobs_for(D.ENV, net, gate_traffic(net), D.HYS_DB, D.TTT, cio))


def dirgnn_loop(models, net, edge_index, args, log=print, proposer=None, max_iterations=MAX_ITERATIONS):
    """`proposer(sample, cio) -> (candidate, gain)` replaces the models' proposal (cheap_rivals.py, R104)."""
    cio = np.zeros((D.N, D.N))
    recs = gate_runs(net, cio)
    rate, base_useful = C.problem_rate(recs), C.useful_handovers(recs)
    trace = [{"iteration": 0, "problem_rate": rate, "moved": 0, "accepted": True}]
    for it in range(max_iterations):
        obs = C.runs(C.jobs_for(D.ENV, net, [net * 100 + 85 + it], D.HYS_DB, D.TTT, cio, D.OBS_STEPS))[0]
        sample = D.sample(obs, edge_index)
        cand, gain = propose(models, sample, cio, args) if proposer is None else proposer(sample, cio)
        if not (cand != cio).any():
            log(f"net {net}: iteration {it + 1}: nothing moves, stop")
            break
        for attempt in range(args.backoff + 1):
            if attempt:
                cand = cut(cio, cand, edge_index, gain)
            moved = int((cand != cio).sum())
            c_recs = gate_runs(net, cand)
            c_rate, c_useful = C.problem_rate(c_recs), C.useful_handovers(c_recs)
            ok = c_rate <= rate and c_useful >= USEFUL_SHARE * base_useful
            trace.append({"iteration": it + 1, "attempt": attempt, "problem_rate": c_rate, "moved": moved,
                          "accepted": bool(ok), "mean_cio": float(cand[edge_index[0], edge_index[1]].mean())})
            log(f"net {net}: iteration {it + 1}.{attempt}: {moved} edges moved, problem rate {rate:.4f} -> "
                f"{c_rate:.4f}, {'accepted' if ok else 'rejected'}")
            if ok or moved == 1:
                break
        if not ok:
            break
        cio, rate = cand, c_rate
    return cio, trace


def seed_audit():
    """No network or traffic seed that trains, tunes or decides is used to score (fails loudly otherwise)."""
    nets = {"train": set(D.TRAIN_NETS), "val": set(D.VAL_NETS), "test": set(D.TEST_NETS)}
    assert not (nets["train"] & nets["test"] or nets["val"] & nets["test"] or nets["train"] & nets["val"])
    for net in D.TEST_NETS:
        score = set(C.test_traffic(net))
        decide = (set(C.obs_traffic(net, 5)) | {net * 100 + 85 + t for t in range(MAX_ITERATIONS)}
                  | set(gate_traffic(net)) | set(C.train_traffic(net, 10)))  # graph, observations, gate, H4 test
        assert not score & decide
        assert not {net * 100 + 85 + t for t in range(MAX_ITERATIONS)} & set(gate_traffic(net))
    return {k: sorted(v) for k, v in nets.items()}


def common_cio(c, edge_index=None):
    """Offset c on every cell pair, or only on the graph's edges when one is given."""
    return np.full((D.N, D.N), float(c)) if edge_index is None else D.on_graph(edge_index, float(c))


def tuned_common(graph_only=False):
    graphs = {net: D.graph(net) if graph_only else None for net in D.TRAIN_NETS}
    rates = {}
    for c in COMMON_VALUES:
        jobs = [j for net in D.TRAIN_NETS for j in C.jobs_for(D.ENV, net, C.train_traffic(net, 3), D.HYS_DB, D.TTT,
                                                              common_cio(c, graphs[net]))]
        rates[c] = C.problem_rate(C.runs(jobs))
    return min(rates, key=rates.get), rates


def tuned_fine():
    """The hysteresis (CIO 0) with the lowest problem rate on the training networks, on the 0.5 dB grid."""
    rates = {}
    for h in FINE_HYS:
        jobs = [j for net in D.TRAIN_NETS for j in C.jobs_for(D.ENV, net, C.train_traffic(net, 3), h, D.TTT,
                                                              np.zeros((D.N, D.N)))]
        rates[h] = C.problem_rate(C.runs(jobs))
    return min(rates, key=rates.get), rates


def trained_layout_dir(folder, layout, trained_layout):
    """The models folder of the same model trained on another layout: data.setup's /layout_<name> part swapped."""
    parts = [x for x in pathlib.Path(folder).parts if x != f"layout_{layout}"]
    if trained_layout != "large":
        parts.insert(parts.index("models"), f"layout_{trained_layout}")
    return pathlib.Path(*parts)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--update", choices=["greedy", "eq8"], default="greedy")
    p.add_argument("--delta", type=float, default=1.0)
    p.add_argument("--lam", type=float, default=1.0)
    p.add_argument("--pair", action="store_true", help="greedy: count the reverse edge too")
    p.add_argument("--eta", type=float, default=10.0)
    p.add_argument("--backoff", type=int, default=0, help="greedy: halvings of a rejected proposal before stopping")
    p.add_argument("--variant", default="directed")
    p.add_argument("--sampler", choices=["iid", "shift"], default="iid", help="W sampler of the training data")
    p.add_argument("--nets", type=int, nargs="*", help="networks (default: the layout's test networks)")
    p.add_argument("--trained-on", choices=D.MODELS, help="use the models trained on this failure model (transfer)")
    p.add_argument("--layout", choices=D.LAYOUTS, default="large", help="cell layout (data.setup)")
    p.add_argument("--trained-layout", choices=D.LAYOUTS, help="use the models trained on this layout (transfer)")
    p.add_argument("--seeds", type=int, nargs="+", default=list(SEEDS), help="training seeds of the models")
    p.add_argument("--train-nets", type=int, help="use the models trained on the first K training networks")
    p.add_argument("--message-scale", type=float, default=1.0, help="multiply GINEConv message sums (probe, R96)")
    D.add_arguments(p)
    args = p.parse_args()
    D.setup(args.model, args.graph, args.features, early_window_s=args.early_window, layout=args.layout,
            sinr_noise_db=args.sinr_noise, obs_steps=args.obs_steps)
    args.nets = D.TEST_NETS if args.nets is None else args.nets
    if args.backoff and args.update != "greedy":
        p.error("--backoff needs --update greedy (it ranks edges by the greedy step's predicted gain)")
    step = f"eta{args.eta:g}" if args.update == "eq8" else f"delta{args.delta:g}" + ("_pair" if args.pair else "")
    step += f"_backoff{args.backoff}" if args.backoff else ""
    name = f"{args.variant}_{args.sampler}_{args.update}_{step}_lam{args.lam:g}"
    if sorted(args.nets) != D.TEST_NETS:  # other networks (validation, fresh) never overwrite the test run
        assert not set(args.nets) & set(D.TRAIN_NETS), "the rivals are tuned on the training networks"
        name = f"nets{min(args.nets)}-{max(args.nets)}_{name}"
    folder = None if args.train_nets is None else model_dir(args.sampler, args.train_nets)
    if args.train_nets is not None:
        name = f"train{args.train_nets}_{name}"
    if args.trained_on and args.trained_on != args.model:
        folder = pathlib.Path(str(model_dir(args.sampler, args.train_nets)).replace(
            f"/results/{args.model}/", f"/results/{args.trained_on}/"))
        name = f"from_{args.trained_on}_{name}"
    if args.trained_layout and args.trained_layout != args.layout:  # e.g. 13-cell models on 7 cells (R53)
        folder = trained_layout_dir(folder or model_dir(args.sampler, args.train_nets), args.layout,
                                    args.trained_layout)
        name = f"from_{args.trained_layout}_{name}"
    if args.seeds != list(SEEDS):
        name = f"seeds{args.seeds[0]}-{args.seeds[-1]}_{name}"
    if args.message_scale != 1.0:
        name = f"msg{args.message_scale:g}_{name}"
    out = D.RESULTS / "closed_loop" / name
    out.mkdir(parents=True, exist_ok=True)
    seed_audit()
    models = load_models(args.variant, args.sampler, folder, args.seeds)
    if args.message_scale != 1.0:
        models = [scale_messages(m, args.message_scale) for m in models]
    c_star, c_rates = tuned_common()
    g_star, g_rates = tuned_common(graph_only=True)
    f_star, f_rates = tuned_fine()
    print(f"tuned common offset {c_star} dB, on the graph only {g_star} dB, hysteresis {f_star} dB (training "
          f"networks: {c_rates}, {g_rates}, {f_rates})")
    rows, traces, finals = [], {}, {}
    for net in args.nets:
        g = D.graph(net)
        cio, traces[net] = dirgnn_loop(models, net, g, args)
        rule_cio, _ = direction_loop(D.ENV, net, D.HYS_DB, D.TTT, gate_traffic(net), log=lambda s: None)
        eb_cio, _ = direction_loop(D.ENV, net, D.HYS_DB, D.TTT, gate_traffic(net), log=lambda s: None, shrink=True)
        settings = {"zero": np.zeros((D.N, D.N)), "common": common_cio(c_star), "common_graph": common_cio(g_star, g),
                    "random": D.random_cio(g, np.random.default_rng([4, net])), "rule": rule_cio, "rule_eb": eb_cio,
                    "dirgnn": cio}
        for label, w in settings.items():
            rows += test_rows(net, label, C.runs(C.jobs_for(D.ENV, net, C.test_traffic(net), D.HYS_DB, D.TTT, w)))
        rows += test_rows(net, "common_fine", C.runs(C.jobs_for(D.ENV, net, C.test_traffic(net), f_star, D.TTT,
                                                                np.zeros((D.N, D.N)))))
        finals[net] = {"dirgnn_offsets": cio[g[0], g[1]].tolist(), "rule_offsets": rule_cio[g[0], g[1]].tolist(),
                       "edges": g.tolist()}
    test = pd.DataFrame(rows)
    test.to_csv(out / "test_runs.csv", index=False)
    summary = {"args": vars(args), "tuned_common_db": c_star, "common_rates_train": c_rates,
               "tuned_common_graph_db": g_star, "common_graph_rates_train": g_rates,
               "tuned_fine_hys_db": f_star, "fine_rates_train": f_rates,
               "mean_per_run": test.groupby("method")[["problems", "too_late", "too_early", "wrong_cell", "ping_pong",
                                                       "handovers", "hof_state2"]].mean().to_dict()}
    for a, b in [("zero", "dirgnn"), ("common", "dirgnn"), ("common_graph", "dirgnn"), ("rule", "dirgnn"),
                 ("rule_eb", "dirgnn"), ("random", "dirgnn"), ("zero", "common"), ("zero", "common_graph"),
                 ("common", "rule_eb"), ("common_fine", "dirgnn")]:
        summary[f"{b}_vs_{a}"] = gate(test, a=a, b=b)
        summary[f"{b}_vs_{a}_handovers"] = gate(test, col="handovers", a=a, b=b)
    with open(out / "summary.json", "w") as fh:
        json.dump({"summary": summary, "traces": traces, "finals": finals}, fh, indent=1, default=float)
    print(json.dumps({k: v for k, v in summary.items() if not k.endswith("rates_train")}, indent=1, default=float))


if __name__ == "__main__":
    main()
