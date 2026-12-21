"""Weight-free check of a closed-loop run against the flat Pareto front (problems and handovers per run).

Run from the repository root after loop.py:
    uv run python experiments/dirgnn/front.py --model dirgnn_umi_meas --graph full \
        --run directed_iid_greedy_delta1_pair_lam1
The flat front: one hysteresis for every pair (CIO 0) on the standard 0.5 dB Hysteresis grid (TS 36.331), Hys_eff
0..6 dB, on the run's test traffic. For each front point, the run's method minus the point, per network (mean over
its test runs), over the 10 networks with a 95 % t interval, on both axes. A side dominates when it is significantly
better on one axis (interval excluding 0) and not significantly worse on the other. [Added 05.12.2026: on UMi +
measurement error, a pair-greedy Dir-GNN beat the 1 dB-grid common rival on handovers.]
"Dominates" counts a non-significant difference as equal, so it is lenient both ways. The single measure of the
independent audit (06.12.2026) is reported too: per network, the run's problems per run minus the network's own flat
front at the run's handovers per run (linear interpolation between the two flat points around it; outside the front's
range the nearest end, counted in `outside_front`), over the networks with a 95 % t interval. Below 0: beyond the front.
Writes front_<method>.json next to the run's test_runs.csv.
"""
import argparse
import json

import numpy as np
import pandas as pd

import data as D
from data import C

FRONT_HYS = [x / 2 for x in range(13)]  # Hys_eff 0, 0.5, ..., 6 dB


def per_network(recs_by_net, key):
    return np.array([np.mean([C.totals(r)[key] for r in recs]) for recs in recs_by_net])


def flat_front(nets):
    """Per network, the flat front's problems and handovers per run at each Hys_eff of FRONT_HYS (CIO 0)."""
    flat_by_h = {}
    for h in FRONT_HYS:
        recs = [C.runs(C.jobs_for(D.ENV, net, C.test_traffic(net), h, D.TTT, np.zeros((D.N, D.N)))) for net in nets]
        for key in ("problems", "handovers"):
            flat_by_h[h, key] = per_network(recs, key)
    return flat_by_h


def own_front_distance(flat_by_h, problems, handovers):
    """Per network, problems minus the network's own flat front at the same handovers (linear interpolation; outside
    the front's range the nearest end), and how many networks fall outside that range."""
    distance, outside = [], 0
    for k in range(len(problems)):
        ho = np.array([flat_by_h[h, "handovers"][k] for h in FRONT_HYS])
        pr = np.array([flat_by_h[h, "problems"][k] for h in FRONT_HYS])
        order = np.argsort(ho)
        x = handovers[k]
        outside += int(x < ho.min() or x > ho.max())
        distance.append(problems[k] - np.interp(x, ho[order], pr[order]))
    return distance, outside


def main():
    p = argparse.ArgumentParser()
    D.add_arguments(p)
    p.add_argument("--run", required=True, help="folder name under closed_loop/")
    p.add_argument("--method", default="dirgnn", help="method of test_runs.csv to check")
    p.add_argument("--nets", type=int, nargs="*", help="the run's networks (default: the layout's test networks)")
    p.add_argument("--layout", choices=D.LAYOUTS, default="large", help="cell layout (data.setup)")
    args = p.parse_args()
    D.setup(args.model, args.graph, args.features, early_window_s=args.early_window, layout=args.layout,
            sinr_noise_db=args.sinr_noise, obs_steps=args.obs_steps)
    args.nets = D.TEST_NETS if args.nets is None else args.nets
    folder = D.RESULTS / "closed_loop" / args.run
    test = pd.read_csv(folder / "test_runs.csv")
    run = test[test.method == args.method].groupby("net")[["problems", "handovers"]].mean().loc[args.nets]
    points, flat_by_h = [], flat_front(args.nets)
    for h in FRONT_HYS:
        point = {"hys_eff_db": h}
        for key in ("problems", "handovers"):
            flat = flat_by_h[h, key]
            point[f"{key}_per_run"] = float(flat.mean())
            point[f"{args.method}_minus_flat_{key}"] = C.mean_ci(run[key].to_numpy() - flat)
        diffs = [point[f"{args.method}_minus_flat_{key}"] for key in ("problems", "handovers")]
        worse = [lo > 0 for _, lo, _ in diffs]  # the run has significantly more (both axes: lower is better)
        better = [hi < 0 for _, _, hi in diffs]
        point["flat_dominates"] = any(worse) and not any(better)
        point["run_dominates"] = any(better) and not any(worse)
        points.append(point)
    distance, outside = own_front_distance(flat_by_h, run.problems.to_numpy(), run.handovers.to_numpy())
    out = {"run": args.run, "method": args.method, "nets": args.nets,
           "run_problems_per_run": float(run.problems.mean()), "run_handovers_per_run": float(run.handovers.mean()),
           "minus_own_front_at_same_handovers": C.mean_ci(distance),
           "minus_own_front_per_net": [float(v) for v in distance], "outside_front": outside, "front": points}
    with open(folder / f"front_{args.method}.json", "w") as fh:
        json.dump(out, fh, indent=1)
    for pt in points:
        print(pt)
    print("minus own flat front at the same handovers:", out["minus_own_front_at_same_handovers"], "outside:", outside)


if __name__ == "__main__":
    main()
