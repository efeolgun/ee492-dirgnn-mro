"""Closed loop with the empirical risk rule: Eq. 2 as written against Eq. 2 split by failure type.

The proposal's baseline (c) uses Eq. 2 with the observed risk of each edge in
place of the GNN output. This script runs that loop with both update rules in
`mro/cio_update.py`:

- "eq2": Eq. 2 as written, one risk r = f / h (too-late + too-early + wrong-cell
  per attempt); edges with a higher risk than their row get a lower CIO.
- "split": too-late failures raise the CIO, too-early / wrong-cell failures and
  ping-pongs lower it; mean-centred per row like Eq. 2;
- "split_nc": the same without the row centring, so each edge moves only by
  its own risks.

Each iteration simulates the training seeds with the current CIO matrix, pools
the per-edge counts, takes one update step and passes it through the safety
gate. The final matrix is then run on unseen test seeds against zero CIO.

Settings (all inherited from experiments/phase2_sweep.py unless listed):
- Phase 2 channel, RLF, 200 ms steps, 400 steps, ping-pong window 15 steps;
- two starting points: Hys 3 dB / TTT 0 (ping-pong heavy) and Hys 6 dB /
  TTT 600 ms (too-late heavy), both from the Phase 2 sweep;
- training seeds 42-51, test seeds 52-61, 10 iterations;
- eta = 5 dB per unit of risk [my choice: with typical risk differences of
  0.1-0.3 it gives steps of 0.5-1.5 dB, about one Q-OffsetRange step];
- neighbours N(i): cells j with at least one handover attempt or ping-pong
  i -> j in the zero-CIO training runs [stand-in until Phase 3's neighbour graph];
- safety gate as in the proposal: a step is halved (at most twice, then
  dropped) if the handovers fall below 90% of the zero-CIO count or the
  failure rate goes up. Each loop is also run without the gate, to show what
  the rule alone does.

Run from the repository root:
    uv run python experiments/closed_loop.py               # about 25 minutes on 4 cores
    uv run python experiments/closed_loop.py --plots-only
    uv run python experiments/closed_loop.py --model tr36839_ff --gates pingpong none
Options: --model (failure model, experiments/failure_model.py), --methods, --gates
(proposal: the proposal's gate; pingpong: the same with ping-pongs and handover failures on the
right target counted as problems and only needed handovers kept at 90%; none), --regimes, --merge.
"""
import argparse
import dataclasses
import itertools
import pathlib
import sys
from multiprocessing import Pool

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments"))

from mro.cio_update import (add_counts, apply_delta, edge_counts, edge_risks,  # noqa: E402
                            eq2_delta, split_delta)
from failure_model import MODELS  # noqa: E402
from mro.simulator import simulate  # noqa: E402
from phase2_sweep import ENV, N, STEPS  # noqa: E402

TRAIN_SEEDS = list(range(42, 52))
TEST_SEEDS = list(range(52, 62))
REGIMES = [(3.0, 0), (6.0, 3)]  # (Hys dB, TTT steps)
METHODS = ["eq2", "split", "split_nc"]
ITERATIONS = 10
ETA_DB = 5.0
GATE_HANDOVERS = 0.9
GATE_SCALES = [1.0, 0.5, 0.25]
GATES = {"proposal": "", "none": "_nogate", "pingpong": "_ppgate"}  # gate -> suffix of the method label
HOF_COUNTS = ("hof", "hof_state2", "hof_on_target", "rlf")


def out_dir(model, metric=None):
    name = "closed_loop" if model == "phase2" and metric is None else f"closed_loop_{model}"
    if metric is not None:
        name += f"_{metric}"
    return ROOT / "experiments" / "results" / name


def evaluate(cio, hys, ttt, seeds, model, metric=None):
    """Run the seeds; return (pooled edge counts, per-run means and failure rate)."""
    channel, rlf, execution, pp_steps = MODELS[model]
    if metric is not None:
        channel = dataclasses.replace(channel, metric=metric)
    pooled, rows = None, []
    for seed in seeds:
        res = simulate(ENV, seed, STEPS, cio_db=cio, hys_db=hys, ttt_steps=ttt, channel=channel, rlf=rlf,
                       execution=execution)
        c = edge_counts(N, res.events, res.failures, pp_steps)
        pooled = c if pooled is None else add_counts(pooled, c)
        rows.append(run_row(res, c, seed, rlf))
    extra = {k: sum(r[k] for r in rows) for k in HOF_COUNTS}
    return pooled, summary(pooled, len(seeds), extra), rows


def run_row(res, c, seed, rlf):
    us = res.user_steps
    return {"seed": seed, **{k: int(v.sum()) for k, v in c.items()},
            "coverage": sum(1 for f in res.failures if f["type"] == "coverage"),
            "hof": len(res.handover_failures),
            "hof_state2": sum(h["state"] == 2 for h in res.handover_failures),
            # a handover that failed at the end of execution and re-established on its own target
            "hof_on_target": sum(f["type"] == "coverage" and f.get("during_handover", False) for f in res.failures),
            "rlf": sum(not f.get("during_handover", False) for f in res.failures),
            "mean_serving_sinr_db": float(np.mean([u["serving_sinr_db"] for u in us])),
            "outage_share": float(np.mean([u["serving_sinr_db"] < rlf.q_out_db for u in us]))}


def summary(pooled, runs, extra=None):
    tot = {k: int(v.sum()) for k, v in pooled.items()}
    tot.update(extra or {k: 0 for k in HOF_COUNTS})
    attempts = tot["handovers"] + tot["too_late"]
    out = {k: tot[k] / runs for k in tot}
    out["failure_rate"] = (tot["too_late"] + tot["too_early"] + tot["wrong_cell"]) / max(attempts, 1)
    out["ping_pong_rate"] = tot["ping_pong"] / max(tot["handovers"], 1)
    # Ping-pongs counted as problems too (20.10.2026), per attempt.
    # Handover failures on the right target (TR 36.839 state 3, re-established on the target) count too:
    # each is a dropped connection, though no edge's CIO is to blame.
    out["problem_rate"] = (tot["too_late"] + tot["too_early"] + tot["wrong_cell"] + tot["ping_pong"]
                           + tot["hof_on_target"]) / max(attempts, 1)
    # TR 36.839: handover failures per handover attempt (a state-2 failure is an attempt with no handover)
    out["hof_rate"] = tot["hof"] / max(tot["handovers"] + tot["hof_state2"], 1)
    # Handovers that were needed: a ping-pong is two handovers that were not.
    out["needed_handovers"] = (tot["handovers"] - 2 * tot["ping_pong"]) / runs
    return out


def passes(gate, cand, current, base):
    """The safety gate: the proposal's, or the same with ping-pongs counted as problems."""
    if gate == "none":
        return True
    if gate == "proposal":
        return cand["handovers"] >= GATE_HANDOVERS * base["handovers"] and cand["failure_rate"] <= current["failure_rate"]
    return (cand["needed_handovers"] >= GATE_HANDOVERS * base["needed_handovers"]
            and cand["problem_rate"] <= current["problem_rate"])


def loop(job):
    model, metric, (hys, ttt), method, gate = job
    cio = np.zeros((N, N))
    pooled, current, _ = evaluate(cio, hys, ttt, TRAIN_SEEDS, model, metric)
    base = current
    neighbours = (pooled["handovers"] + pooled["too_late"] + pooled["ping_pong"]) > 0
    np.fill_diagonal(neighbours, False)
    trace = [{"iteration": 0, "scale": None, **current, **cio_stats(cio)}]
    for it in range(1, ITERATIONS + 1):
        r = edge_risks(pooled)
        if method == "eq2":
            delta = eq2_delta(r["failure"], neighbours, ETA_DB)
        else:
            delta = split_delta(r["late"], r["early"], neighbours, ETA_DB, center=(method == "split"))
        accepted = None
        for scale in (GATE_SCALES if gate != "none" else [1.0]):
            cand = apply_delta(cio, scale * delta)
            c_pooled, c_sum, _ = evaluate(cand, hys, ttt, TRAIN_SEEDS, model, metric)
            if passes(gate, c_sum, current, base):
                accepted = scale
                cio, pooled, current = cand, c_pooled, c_sum
                break
        trace.append({"iteration": it, "scale": accepted, **current, **cio_stats(cio)})
    for row in trace:
        row.update({"model": model, "metric": metric, "hys_db": hys, "ttt_steps": ttt, "method": method, "gate": gate})
    return job, cio, trace


def cio_stats(cio):
    off = cio[~np.eye(N, dtype=bool)]
    return {"cio_mean_db": float(off.mean()), "cio_min_db": float(off.min()), "cio_max_db": float(off.max()),
            "cio_nonzero": int((np.abs(off) > 0.5).sum())}


def test_job(job):
    model, metric, (hys, ttt), label, cio = job
    _, s, rows = evaluate(cio, hys, ttt, TEST_SEEDS, model, metric)
    for row in rows:
        row.update({"hys_db": hys, "ttt_steps": ttt, "method": label})
    return rows


def gate_name(gate):
    """Saved results from the first runs store the gate as True (proposal) / False (none)."""
    return {"True": "proposal", "False": "none", True: "proposal", False: "none"}.get(gate, gate)


def plot(trace, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    colors = {"eq2": "#eb6834", "split": "#2a78d6", "split_nc": "#1baf7a"}
    names = {"eq2": "Eq. 2 as written", "split": "Eq. 2 split", "split_nc": "Eq. 2 split, not centred"}
    styles = {"proposal": "-", "none": "--", "pingpong": ":"}
    gate_labels = {"proposal": "", "none": ", no gate", "pingpong": ", gate counting ping-pongs"}
    regimes = sorted({(h, t) for h, t in zip(trace.hys_db, trace.ttt_steps)})
    fig, axes = plt.subplots(len(regimes), 3, figsize=(13, 3.5 * len(regimes)), sharex=True, squeeze=False)
    for row, (hys, ttt) in enumerate(regimes):
        sub = trace[(trace.hys_db == hys) & (trace.ttt_steps == ttt)]
        for col, (metric, title) in enumerate([("too_late", "Too-late failures per run"),
                                               ("ping_pong", "Ping-pongs per run"),
                                               ("handovers", "Handovers per run")]):
            ax = axes[row, col]
            for (method, gate), g in sub.groupby(["method", "gate"]):
                gate = gate_name(gate)
                ax.plot(g.iteration, g[metric], color=colors[method], ls=styles[gate], marker="o", ms=3,
                        label=f"{names[method]}{gate_labels[gate]}")
            ax.set_title(f"{title}\nHys {hys:g} dB, TTT {ttt * 200} ms", fontsize=10)
            ax.grid(alpha=0.3)
            if row == len(regimes) - 1:
                ax.set_xlabel("Iteration (training seeds 42-51)")
    axes[0, 0].legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(out / "trace.png", dpi=150)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--plots-only", action="store_true")
    parser.add_argument("--model", choices=list(MODELS), default="phase2",
                        help="failure model from experiments/failure_model.py")
    parser.add_argument("--metric", choices=["sinr", "power"], default=None,
                        help="A3 metric; default: the model's (SINR)")
    parser.add_argument("--methods", nargs="+", choices=METHODS, default=METHODS)
    parser.add_argument("--gates", nargs="+", choices=list(GATES), default=["proposal", "none"])
    parser.add_argument("--regimes", nargs="+", default=[f"{h:g}/{t}" for h, t in REGIMES],
                        help="Hys dB / TTT steps, e.g. 3/0 6/3")
    parser.add_argument("--merge", action="store_true",
                        help="replace only these methods' rows in the saved results (the loops are deterministic)")
    args = parser.parse_args()
    out = out_dir(args.model, args.metric)
    out.mkdir(parents=True, exist_ok=True)
    regimes = [(float(r.split("/")[0]), int(r.split("/")[1])) for r in args.regimes]
    if not args.plots_only:
        jobs = list(itertools.product([args.model], [args.metric], regimes, args.methods, args.gates))
        with Pool() as pool:
            results = pool.map(loop, jobs, chunksize=1)
            trace = pd.DataFrame([r for _, _, tr in results for r in tr])
            finals = {f"hys{h:g}_ttt{t}_{m}_{g}": c for (_, _, (h, t), m, g), c, _ in results}
            test_jobs = [] if args.merge else [(args.model, args.metric, regime, "zero", np.zeros((N, N)))
                                               for regime in regimes]
            test_jobs += [(args.model, args.metric, regime, f"{m}{GATES[g]}", c) for (_, _, regime, m, g), c, _ in results]
            test = pd.DataFrame([r for rows in pool.map(test_job, test_jobs, chunksize=1) for r in rows])
        if args.merge:
            old_trace, old_test = pd.read_csv(out / "trace.csv"), pd.read_csv(out / "test_runs.csv")
            trace = pd.concat([old_trace[~old_trace.method.isin(args.methods)], trace], ignore_index=True)
            labels = {f"{m}{s}" for m in args.methods for s in GATES.values()}
            test = pd.concat([old_test[~old_test.method.isin(labels)], test], ignore_index=True)
            finals = {**dict(np.load(out / "final_cio.npz")), **finals}
        np.savez(out / "final_cio.npz", **finals)
        trace.to_csv(out / "trace.csv", index=False)
        test.to_csv(out / "test_runs.csv", index=False)
    trace = pd.read_csv(out / "trace.csv")
    test = pd.read_csv(out / "test_runs.csv")
    for col in HOF_COUNTS:  # results saved before these columns existed (no handover failures there)
        if col not in test:
            test[col] = 0
    keys = ["hys_db", "ttt_steps", "method"]
    agg = test.groupby(keys).agg(
        handovers=("handovers", "mean"), too_late=("too_late", "mean"), too_early=("too_early", "mean"),
        wrong_cell=("wrong_cell", "mean"), ping_pong=("ping_pong", "mean"),
        hof=("hof", "mean"), hof_on_target=("hof_on_target", "mean"), rlf=("rlf", "mean"),
        sinr=("mean_serving_sinr_db", "mean"), outage=("outage_share", "mean")).round(2)
    sums = test.groupby(keys)[["handovers", "too_late", "too_early", "wrong_cell", "ping_pong", *HOF_COUNTS]].sum()
    attempts = sums.handovers + sums.too_late
    agg["failure_rate"] = ((sums.too_late + sums.too_early + sums.wrong_cell) / attempts).round(3)
    agg["problem_rate"] = ((sums.too_late + sums.too_early + sums.wrong_cell + sums.ping_pong + sums.hof_on_target)
                           / attempts).round(3)
    agg["hof_rate"] = (sums.hof / (sums.handovers + sums.hof_state2).clip(lower=1)).round(3)
    agg.to_csv(out / "test_summary.csv")
    print(agg.to_string())
    paired = paired_vs_zero(test)
    paired.to_csv(out / "test_paired.csv", index=False)
    print(paired.to_string(index=False))
    plot(trace, out)


T_975 = {9: 2.262}  # Student t, 97.5% quantile, 9 degrees of freedom (10 seeds); standard table value


def paired_vs_zero(test):
    """Per-seed difference to zero CIO on the same test seed, mean with a 95% confidence interval."""
    test = test.assign(problems=test.too_late + test.too_early + test.wrong_cell + test.ping_pong + test.hof_on_target)
    rows = []
    for (hys, ttt), g in test.groupby(["hys_db", "ttt_steps"]):
        zero = g[g.method == "zero"].set_index("seed")
        for method, m in g[g.method != "zero"].groupby("method"):
            m = m.set_index("seed")
            for col in ("too_late", "too_early", "ping_pong", "problems", "hof", "handovers"):
                d = (m[col] - zero.loc[m.index, col]).to_numpy(dtype=float)
                half = T_975[len(d) - 1] * d.std(ddof=1) / np.sqrt(len(d))
                rows.append({"hys_db": hys, "ttt_steps": ttt, "method": method, "quantity": col,
                             "mean_diff": round(d.mean(), 2), "ci95_low": round(d.mean() - half, 2),
                             "ci95_high": round(d.mean() + half, 2)})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    main()
