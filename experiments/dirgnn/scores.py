"""Score sensitivity of the front distance (run register R54): is a closed loop's verdict the same under other scores?

Run from the repository root after kpi.py --flat-front on the run:
    uv run python experiments/dirgnn/scores.py --model dirgnn_pc --graph full --features rsrq \\
        --run directed_iid_greedy_delta1_pair_lam1
Scores per run, from kpi.py's per-network counts:
  problems  too-late + too-early + wrong-cell + ping-pong + HOF re-establishing on the target (the project's score);
  failures  link failures outside a handover + handover failures (TR 36.839 states 2 and 3);
  balan     2 x link failures + 1 x handover failures + 0.5 x ping-pongs (weights of Balan et al., EURASIP JWCN
            2011:98, section 2.2.4; they weight ratios, we weight counts per run [our adaptation]).
Per score: per network, the Dir-GNN's score minus the flat front's at the same handovers per run (sparse_edges.py
front_distance), over the networks with a 95 % t interval and sign test, and the verdict: ahead (interval below 0),
behind (above 0) or on the front. Writes scores.json next to kpi.json.
"""
import argparse
import json

import data as D
from front import FRONT_HYS
from sparse_edges import front_distance, paired, per_network

SCORES = {
    "problems": lambda v: v["problems_per_run"],
    "failures": lambda v: v["rlf_outside_ho_per_run"] + v["hof_per_run"],
    "balan": lambda v: 2 * v["rlf_outside_ho_per_run"] + v["hof_per_run"] + 0.5 * v["ping_pong_per_run"],
}


def verdict(ci):
    _, lo, hi = ci
    return "ahead" if hi < 0 else "behind" if lo > 0 else "on the front"


def main():
    p = argparse.ArgumentParser()
    D.add_arguments(p)
    p.add_argument("--run", required=True, help="folder name under closed_loop/")
    args = p.parse_args()
    D.setup(args.model, args.graph, args.features)
    folder = D.RESULTS / "closed_loop" / args.run
    kpi = json.loads((folder / "kpi.json").read_text())
    run = per_network(kpi, "dirgnn")
    flat = {h: per_network(kpi, f"flat_{h}") for h in FRONT_HYS}
    out = {"run": args.run}
    for name, score in SCORES.items():
        d = paired(front_distance(run, flat, score), dict.fromkeys(run, 0.0))
        out[name] = {**d, "verdict": verdict(d["mean_ci"])}
    out["verdict_changes"] = len({out[k]["verdict"] for k in SCORES}) > 1
    (folder / "scores.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
