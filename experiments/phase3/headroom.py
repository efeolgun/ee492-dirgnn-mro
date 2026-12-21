"""Step 4 of the revised plan: is there room for per-edge CIO tuning? (go / no-go gate)

For each test network (100-109), starting from its network-tuned common setting
(experiments/phase3/baseline.py), the direction rule (mro/cio_update.py) runs on
counts pooled over the network's 20 training traffic runs, which is about 27
user-hours... more exactly 20 runs x 80 s x about 30 users, close to long-run
counts. Each iteration:
  1. pool the per-edge counts of the 20 training runs at the current CIO matrix;
  2. direction rule: one Q-OffsetRange step up where the lateness balance
     d > tau, down where d < -tau, on edges with at least N_MIN late or early
     events; tau = 1% after Alizadeh et al., and the weights of the problem rate
     (`mro.cio_update.WEIGHTS`: a ping-pong counts 1; `--rule-weights alizadeh`
     runs the same with their ping-pong weight 0.1 as a check); CIO kept in +-8 dB;
  3. acceptance check on the same 20 runs: keep the new matrix only if the
     problem rate does not rise and useful handovers stay at least 90% of the
     start (the proposal's 90% handover bar, on useful handovers);
  4. stop when no edge is outside the dead band, a step is rejected, or after
     MAX_ITERATIONS.
Then the final matrix and the common setting are both run on the network's 10
test traffic runs (paired by traffic seed).

The result is a ceiling: the gain the same rule reaches with near-long-run
counts. Any estimator that drives the rule from a short observation can at best
reach it.

Gate (fixed before the run, from the review): GO if the mean over the 10
networks of the per-network paired difference (per-edge - common, problems per
user-minute) has a 95% CI below 0 and the relative reduction (1 - pooled
per-edge rate / pooled common rate over all 100 test runs) is at least 10%, the
proposal's own bar (success criterion 2). The unit of replication is the
network, since the question is whether networks have per-edge needs.

Checks reported next to it: each failure type on its own, the ping-pong weight
in the score at 0.1 and 2, and the layout-wide common setting on the same test
runs. Options run the rule with other choices (--rule-weights, --tau, --n-min,
--window-s, --start-hys, --centre); each writes its own results folder.

[My choices, labelled: N_MIN = 5 events (Alizadeh et al. have a minimum number
of events but give no value), MAX_ITERATIONS = 20, stop at the first rejected
step.]

Run from the repository root:  uv run python experiments/phase3/headroom.py
"""
import json
import pathlib
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as C  # noqa: E402
import argparse  # noqa: E402

from mro.cio_update import TAU, WEIGHTS, WEIGHTS_ALIZADEH, direction_step, step_cio  # noqa: E402

OUT = None  # C.RESULTS / "headroom", set in main after --model
N_MIN = 5
MAX_ITERATIONS = 20
USEFUL_SHARE = 0.9
TYPES = ["too_late", "too_early", "wrong_cell", "ping_pong", "hof_on_target", "problems", "handovers",
         "useful_handovers", "hof_state2", "hof_state3", "coverage_rlf"]


def direction_loop(env, net, hys, ttt, traffic, n_min=N_MIN, tau=TAU, log=print, weights=WEIGHTS, window_steps=None,
                   centre=None, shrink=False):
    """The direction rule on pooled counts with the acceptance check. Returns (cio, trace)."""
    n = C.CELLS[env]
    cio = np.zeros((n, n))
    recs = C.runs(C.jobs_for(env, net, traffic, hys, ttt, cio))
    rate, base_useful = C.problem_rate(recs), C.useful_handovers(recs)
    trace = [{"iteration": 0, "problem_rate": rate, "useful_handovers": base_useful, "moved": 0, "accepted": True}]
    for it in range(1, MAX_ITERATIONS + 1):
        step = direction_step(C.pooled(recs, window_steps), tau=tau, n_min=n_min, weights=weights, centre=centre,
                              shrink=shrink)
        if not step.any():
            log(f"net {net}: iteration {it}: no edge outside the dead band, stop")
            break
        cand = step_cio(cio, step)
        c_recs = C.runs(C.jobs_for(env, net, traffic, hys, ttt, cand))
        c_rate, c_useful = C.problem_rate(c_recs), C.useful_handovers(c_recs)
        ok = c_rate <= rate and c_useful >= USEFUL_SHARE * base_useful
        trace.append({"iteration": it, "problem_rate": c_rate, "useful_handovers": c_useful,
                      "moved": int(np.abs(step).sum()), "up": int((step > 0).sum()), "down": int((step < 0).sum()),
                      "accepted": bool(ok)})
        log(f"net {net}: iteration {it}: {int(np.abs(step).sum())} edges moved, problem rate {rate:.3f} -> "
            f"{c_rate:.3f} per user-minute, useful handovers {c_useful:.1f} ({c_useful / base_useful:.0%}), "
            f"{'accepted' if ok else 'rejected, stop'}")
        if not ok:
            break
        cio, recs, rate = cand, c_recs, c_rate
    return cio, trace


def test_rows(net, label, recs):
    rows = []
    for r in recs:
        row = {"net": net, "method": label, "traffic": r["traffic"]}
        t = C.totals(r)
        row.update({k: t[k] for k in TYPES})
        row["user_minutes"] = t["user_minutes"]
        row["problem_rate"] = t["problem_rate"]
        row["problem_rate_pp0.1"] = C.totals(r, pp_weight=0.1)["problem_rate"]
        row["problem_rate_pp2"] = C.totals(r, pp_weight=2.0)["problem_rate"]
        for w in (10, 25):
            tw = C.totals(r, counts=C.relabel(r, w))
            row[f"problem_rate_window{w * 200 // 1000}s"] = tw["problem_rate"]
            row[f"too_early_window{w * 200 // 1000}s"] = tw["too_early"]
            row[f"too_late_window{w * 200 // 1000}s"] = tw["too_late"]
        rows.append(row)
    return rows


def gate(test, col="problem_rate", a="common", b="per_edge"):
    """Network-level paired difference with its CI, and the pooled relative reduction."""
    per_net = []
    for net, g in test.groupby("net"):
        x = g[g.method == a].set_index("traffic")[col]
        y = g[g.method == b].set_index("traffic")[col]
        per_net.append((y - x.loc[y.index]).mean())
    m, lo, hi = C.mean_ci(per_net)
    probs = {}
    for meth in (a, b):
        g = test[test.method == meth]
        probs[meth] = (g[col] * g.user_minutes).sum() / g.user_minutes.sum()
    rel = 1 - probs[b] / probs[a]
    return {"mean_diff": m, "ci_low": lo, "ci_high": hi, "relative_reduction": rel,
            "rate_" + a: probs[a], "rate_" + b: probs[b], "per_network_diff": per_net}


def main():
    global OUT
    parser = argparse.ArgumentParser()
    parser.add_argument("--rule-weights", choices=["score", "alizadeh"], default="score")
    parser.add_argument("--tau", type=float, default=TAU)
    parser.add_argument("--n-min", type=int, default=N_MIN)
    parser.add_argument("--window-s", type=float, default=None,
                        help="too-early window the rule's counts use (relabelled); default the model's 3 s")
    parser.add_argument("--start-hys", type=float, default=None,
                        help="run the rule from this Hys_eff instead of the network-tuned one (the common "
                             "rival stays the network-tuned setting)")
    parser.add_argument("--centre", choices=["row", "network"], default=None,
                        help="compare each edge's balance with its row's or the network's balance instead of 0")
    C.add_model_argument(parser)
    args = parser.parse_args()
    C.use_model(args.model)
    OUT = C.RESULTS / "headroom"
    weights = WEIGHTS if args.rule_weights == "score" else WEIGHTS_ALIZADEH
    window = None if args.window_s is None else int(round(args.window_s / C.STEP_S))
    tags = []
    if args.rule_weights == "alizadeh":
        tags.append("alizadeh_weights")
    if args.tau != TAU:
        tags.append(f"tau{args.tau:g}")
    if args.n_min != N_MIN:
        tags.append(f"nmin{args.n_min}")
    if window is not None:
        tags.append(f"window{args.window_s:g}s")
    if args.start_hys is not None:
        tags.append(f"start_hys{args.start_hys:g}")
    if args.centre is not None:
        tags.append(f"centre_{args.centre}")
    if tags:
        OUT = OUT.parent / ("headroom_" + "_".join(tags))
    OUT.mkdir(parents=True, exist_ok=True)
    best = json.load(open(C.RESULTS / "baseline" / "best.json"))
    lw = best["layout_wide"]
    rows, traces, finals = [], [], {}
    logf = open(OUT / "log.txt", "w")

    def log(msg):
        print(msg, flush=True)
        logf.write(msg + "\n")
        logf.flush()

    for net in C.TEST_NETS:
        b = best["network_tuned"][str(net)]
        hys, ttt = b["hys_eff_db"], b["ttt_steps"]
        log(f"net {net}: network-tuned common setting Hys_eff {hys} dB, TTT {ttt * 200} ms")
        start = hys if args.start_hys is None else args.start_hys
        cio, trace = direction_loop(C.LARGE, net, start, ttt, C.train_traffic(net), log=log, weights=weights,
                                    tau=args.tau, n_min=args.n_min, window_steps=window, centre=args.centre)
        for t in trace:
            t["net"] = net
        traces += trace
        finals[str(net)] = cio
        n = C.CELLS[C.LARGE]
        common = C.runs(C.jobs_for(C.LARGE, net, C.test_traffic(net), hys, ttt, np.zeros((n, n))))
        edge = C.runs(C.jobs_for(C.LARGE, net, C.test_traffic(net), start, ttt, cio))
        start_common = C.runs(C.jobs_for(C.LARGE, net, C.test_traffic(net), start, ttt, np.zeros((n, n))))
        layout = C.runs(C.jobs_for(C.LARGE, net, C.test_traffic(net), lw["hys_eff_db"], lw["ttt_steps"],
                                   np.zeros((n, n))))
        rows += test_rows(net, "common", common) + test_rows(net, "per_edge", edge) + \
            test_rows(net, "layout_wide", layout)
        if args.start_hys is not None:
            rows += test_rows(net, "start_common", start_common)
        off = cio[~np.eye(n, dtype=bool)]
        d = C.mean_ci(C.per_run_rates(edge) - C.per_run_rates(common))
        log(f"net {net}: TEST common {C.problem_rate(common):.3f}, per-edge {C.problem_rate(edge):.3f} problems per "
            f"user-minute, paired diff {d[0]:.3f} (95% CI {d[1]:.3f} to {d[2]:.3f}); CIO mean {off.mean():.2f} dB, "
            f"{int((off != 0).sum())} edges changed, range {off.min():.0f} to {off.max():.0f} dB")
    test = pd.DataFrame(rows)
    test.to_csv(OUT / "test_runs.csv", index=False)
    pd.DataFrame(traces).to_csv(OUT / "trace.csv", index=False)
    np.savez(OUT / "final_cio.npz", **finals)
    result = {"gate_rule": "GO if the network-level 95% CI of (per-edge - common) is below 0 and the pooled "
                           "relative reduction is at least 10%",
              "main": gate(test)}
    result["go"] = bool(result["main"]["ci_high"] < 0 and result["main"]["relative_reduction"] >= 0.10)
    for col in ("problem_rate_pp0.1", "problem_rate_pp2"):
        result[col] = gate(test, col)
    # The too-early window changes only the type of a failure (too-early, wrong-cell or too-late, each one
    # problem), never the problem count, so the score is the same with any window; the window check is the
    # rule run on relabelled counts (--window-s). The type split under 2 s and 5 s is in test_runs.csv.
    result["layout_wide_vs_network_tuned"] = gate(test, "problem_rate", "common", "layout_wide")
    if args.start_hys is not None:
        result["per_edge_vs_start_common"] = gate(test, "problem_rate", "start_common", "per_edge")
        result["start_common_vs_network_tuned"] = gate(test, "problem_rate", "common", "start_common")
    result["settings"] = {"rule_weights": args.rule_weights, "tau": args.tau, "n_min": args.n_min,
                          "window_s": args.window_s or 3.0, "start_hys": args.start_hys, "centre": args.centre}
    by_type = test.groupby("method")[TYPES].mean()
    by_type.to_csv(OUT / "by_type.csv")
    json.dump(result, open(OUT / "gate.json", "w"), indent=1)
    log(json.dumps({k: v for k, v in result.items() if k != "main"} | {"main": result["main"]}, indent=1))
    log(by_type.round(2).to_string())
    log("GO" if result["go"] else "NO-GO")


if __name__ == "__main__":
    main()
