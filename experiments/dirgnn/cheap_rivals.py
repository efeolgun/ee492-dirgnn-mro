"""Cheap rivals of the Dir-GNN loop at its own budget (run register R104).

Run from the repository root:
    uv run python experiments/dirgnn/cheap_rivals.py --model dirgnn_pc --graph full --features rsrq --nets 110 ... 129
then experiments/dirgnn/front.py --run <folder> --method <rival> for each rival.

Three rivals, none with a learned model of the failure counts:
  obs_edge  the Dir-GNN loop (loop.dirgnn_loop: the same observation run per iteration, the same 5 gate runs, the same
            acceptance rule, at most 10 iterations, no backoff) with the GNN replaced by the observed labels of the
            observation run: W_ij moves by delta toward fewer failures, +delta if L_ij > E_ij + P_ij, -delta if
            E_ij + P_ij > L_ij (L, E, P as in mro/dirgnn/sample.py). The proposal's methods (c) and (d) on one run.
  obs_cre   the same loop and labels, one bias per cell (CRE form, W_ij = c_j - c_i): c_j moves by delta with the
            sign of s_j = sum_i (L_ij - E_ij - P_ij) - sum_k (L_jk - E_jk - P_jk) (raising c_j moves every border
            of j outwards: earlier into j, later out of j).
  column    no loop: W_ij = c_j with c_j = k (median_l m_l - m_j), rounded to whole dB and clipped, where m_j is the
            mean crossing SINR of the crossings into j on the 5 graph observation runs at W = 0 (the "rsrq" edge
            feature the Dir-GNN sees), and k from COLUMN_K with the lowest problem rate on the training networks
            (3 training runs each). Run register R56's deployable column rule.
  obs_edge_eb  obs_edge with empirical Bayes rates (R112; obs_edge_eb_proposer).
Each loop rival is also scored stopped at the Dir-GNN loop's decision runs on the same network ("<rival>_budget",
the most iterations that fit; replayed from the cache). Scored like loop.py: the 10 test runs (+50..59) of each
network at Hys 3 dB, TTT 0. The decision runs per network (observation + gate runs, or the 5 graph observation runs)
are written to summary.json.
"""
import argparse
import json
import sys

import numpy as np
import pandas as pd

import data as D
import loop as L
from data import C
from direction_ablation import half_toward_zero
from headroom import test_rows
from mro.cio_update import TAU, eb_rates
from mro.dirgnn.sample import EDGE_FEATURES

COLUMN_K = [0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0]


def labels(sample):
    """Per graph edge: L - (E + P) of the sample's observed counts."""
    y = sample.y
    return y[:, 0] - y[:, 1] - y[:, 2]


def obs_edge_proposer(args):
    def propose(sample, cio):
        i, j = sample.edge_index
        d = labels(sample)
        new = cio.copy()
        new[i, j] += args.delta * np.sign(d)
        return np.clip(new, -D.W_MAX_DB, D.W_MAX_DB), np.abs(d)
    return propose


def obs_edge_eb_proposer(args):
    """obs_edge with empirical Bayes rates (R112, the standard answer to thin counts; as rule_eb of the direction rule):
    L / f and (E + P) / f shrunk towards the run's pooled rates (mro.cio_update.eb_rates, exposure f = the edge's
    crossings on the observation run), W_ij moved by delta with the sign of their difference where it passes the
    rule's dead band TAU; edges with no crossing on the run do not move."""
    def propose(sample, cio):
        i, j = sample.edge_index
        f = sample.edge_attr[:, EDGE_FEATURES.index("crossings")]
        late, early = sample.y[:, 0], sample.y[:, 1] + sample.y[:, 2]
        balance = eb_rates(late, f) - eb_rates(early, f)
        step = np.where(f > 0, np.where(balance > TAU, 1.0, np.where(balance < -TAU, -1.0, 0.0)), 0.0)
        new = cio.copy()
        new[i, j] += args.delta * step
        return np.clip(new, -D.W_MAX_DB, D.W_MAX_DB), np.abs(balance)
    return propose


def obs_cre_proposer(args):
    def propose(sample, cio):
        i, j = sample.edge_index
        d = labels(sample)
        s = np.zeros(D.N)
        np.add.at(s, j, d)
        np.add.at(s, i, -d)
        # On the full graph W_ij = c_j - c_i gives sum_i W_ij = N c_j - sum c: the biases up to a constant
        c0 = cio.sum(axis=0) / D.N
        step = args.delta * np.sign(s)
        c = c0 + step
        while c.max() - c.min() > D.W_MAX_DB + 1e-9:  # undo the steps that leave the offset range
            out = ((c == c.max()) & (step > 0)) | ((c == c.min()) & (step < 0))
            c[out] -= step[out]
            step[out] = 0.0
        new = np.zeros_like(cio)
        new[i, j] = c[j] - c[i]
        return new, np.abs(s[j]) + np.abs(s[i])
    return propose


def obs_cre_level_proposer(args):
    """obs_cre plus a common level l moved with the sign of the total L - E - P: W_ij = l + c_j - c_i (secondary,
    R104 amendment A3). The range keeps |l| + max c - min c <= W_MAX_DB, so no W leaves [-W_MAX_DB, +W_MAX_DB]."""
    def propose(sample, cio):
        i, j = sample.edge_index
        d = labels(sample)
        s = np.zeros(D.N)
        np.add.at(s, j, d)
        np.add.at(s, i, -d)
        off = ~np.eye(D.N, dtype=bool)
        level = cio[off].mean()  # the c_j - c_i parts sum to 0 over all pairs
        c0 = (cio.sum(axis=0) - (D.N - 1) * level) / D.N
        new_level = level + args.delta * np.sign(d.sum())
        if abs(new_level) + np.ptp(c0) > D.W_MAX_DB + 1e-9:
            new_level = level
        step = args.delta * np.sign(s)
        c = c0 + step
        while abs(new_level) + np.ptp(c) > D.W_MAX_DB + 1e-9:
            out = ((c == c.max()) & (step > 0)) | ((c == c.min()) & (step < 0))
            c[out] -= step[out]
            step[out] = 0.0
        new = np.zeros_like(cio)
        new[i, j] = new_level + c[j] - c[i]
        return new, np.abs(s[j]) + np.abs(s[i])
    return propose


def column_cio(net, edge_index, k):
    recs = C.runs(C.jobs_for(D.ENV, net, C.obs_traffic(net, 5), D.HYS_DB, D.TTT, np.zeros((D.N, D.N)), D.OBS_STEPS))
    sinr = sum(r["crossing_sinr"] for r in recs)
    count = sum(r["crossings"] for r in recs)
    into = count.sum(axis=0)
    m = np.where(into > 0, sinr.sum(axis=0) / np.maximum(into, 1), np.nan)
    c = np.nan_to_num(half_toward_zero(k * (np.nanmedian(m) - m)), nan=0.0)
    c = np.clip(c, -D.W_MAX_DB, D.W_MAX_DB)
    return D.on_graph(edge_index, c[edge_index[1]])


def tuned_column_k():
    rates = {}
    for k in COLUMN_K:
        jobs = [j for net in D.TRAIN_NETS for j in C.jobs_for(D.ENV, net, C.train_traffic(net, 3), D.HYS_DB, D.TTT,
                                                              column_cio(net, D.graph(net), k))]
        rates[k] = C.problem_rate(C.runs(jobs))
    return min(rates, key=rates.get), rates


def decision_runs(trace, max_iterations=L.MAX_ITERATIONS):
    """Simulated decision runs of a loop: 5 initial gate runs, 1 observation run per iteration started and 5 gate runs
    per attempt. A loop whose last attempt was accepted before max_iterations stopped on an observation that moved
    nothing: one more observation run."""
    if max_iterations == 0:
        return 5
    steps = [t for t in trace if t["iteration"] > 0]
    observations = len({t["iteration"] for t in steps})
    if not steps or (steps[-1]["accepted"] and steps[-1]["iteration"] < max_iterations):
        observations += 1
    return 5 + observations + 5 * len(steps)


def iterations_within(trace, budget):
    """The most iterations whose decision runs (as decision_runs counts them, without the closing observation) fit
    in `budget`."""
    best = 0
    for t in range(1, L.MAX_ITERATIONS + 1):
        steps = [x for x in trace if 0 < x["iteration"] <= t]
        if not steps or steps[-1]["iteration"] < t:
            break
        if 5 + t + 5 * len(steps) > budget:
            break
        best = t
    return best


def main():
    p = argparse.ArgumentParser()
    D.add_arguments(p)
    p.add_argument("--nets", type=int, nargs="+", required=True)
    p.add_argument("--delta", type=float, default=1.0)
    p.add_argument("--dirgnn-run", required=True, help="closed_loop/ folder of the Dir-GNN loop on these networks")
    args = p.parse_args()
    args.backoff = 0
    D.setup(args.model, args.graph, args.features, early_window_s=args.early_window, obs_steps=args.obs_steps)
    assert args.features == "rsrq", "the column rule reads the crossing SINR"
    assert args.graph == "full", "obs_cre reads its biases back from W on the full graph"
    assert not set(args.nets) & (set(D.TRAIN_NETS) | set(D.VAL_NETS))
    L.seed_audit()
    out = D.RESULTS / "closed_loop" / f"nets{min(args.nets)}-{max(args.nets)}_cheap_rivals"
    out.mkdir(parents=True, exist_ok=True)
    k_star, k_rates = tuned_column_k()
    print(f"column rule k = {k_star} (training networks: {k_rates})", flush=True)
    dirgnn_traces = json.load(open(D.RESULTS / "closed_loop" / args.dirgnn_run / "summary.json"))["traces"]
    rows, traces, finals, runs = [], {}, {}, {}
    for net in args.nets:
        g = D.graph(net)
        budget = decision_runs(dirgnn_traces[str(net)])
        settings = {"column": column_cio(net, g, k_star)}
        runs[net] = {"dirgnn": budget, "column": 5}
        decide = set(C.obs_traffic(net, 5)) | {net * 100 + 85 + t for t in range(L.MAX_ITERATIONS)} | set(
            L.gate_traffic(net))
        assert not set(C.test_traffic(net)) & decide, f"net {net}: a scoring run would also decide"
        for name, make in (("obs_edge", obs_edge_proposer), ("obs_edge_eb", obs_edge_eb_proposer),
                           ("obs_cre", obs_cre_proposer), ("obs_cre_level", obs_cre_level_proposer)):
            cio, trace = L.dirgnn_loop(None, net, g, args, proposer=make(args), log=lambda m: None)
            settings[name], traces[f"{net}_{name}"], runs[net][name] = cio, trace, decision_runs(trace)
            # the same rival stopped at the Dir-GNN loop's decision runs on this network (cached runs, no new ones)
            t = iterations_within(trace, budget)
            cio_b, trace_b = L.dirgnn_loop(None, net, g, args, proposer=make(args), log=lambda m: None,
                                           max_iterations=t)
            settings[f"{name}_budget"], runs[net][f"{name}_budget"] = cio_b, decision_runs(trace_b, t)
        for label, w in settings.items():
            rows += test_rows(net, label, C.runs(C.jobs_for(D.ENV, net, C.test_traffic(net), D.HYS_DB, D.TTT, w)))
        finals[net] = {k: v[g[0], g[1]].tolist() for k, v in settings.items()}
        print(f"net {net}: decision runs {runs[net]}", flush=True)
    test = pd.DataFrame(rows)
    test.to_csv(out / "test_runs.csv", index=False)
    with open(out / "summary.json", "w") as fh:
        json.dump({"args": vars(args), "column_k": k_star, "column_rates_train": k_rates, "decision_runs": runs,
                   "mean_per_run": test.groupby("method")[["problems", "handovers"]].mean().to_dict(),
                   "traces": traces, "finals": finals}, fh, indent=1, default=float)
    print(test.groupby("method")[["problems", "handovers"]].mean(), file=sys.stderr)


if __name__ == "__main__":
    main()
