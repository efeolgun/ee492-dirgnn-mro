"""Learned Dir-GNN loop against the per-network oracle search on the same networks (run register R99).

Run from the repository root, after loop.py and direct_search.py on the same networks:
    uv run python experiments/dirgnn/learned_vs_search.py --model dirgnn_pc --graph full --features rsrq \
        --run nets110-129_directed_iid_greedy_delta1_pair_lam1 --search-tag _nets110-129
Primary (prereg amendment W2): per network, the loop's distance to the flat front on the scoring runs 5-9 only
(per_cell.flat_front, the front the oracle is scored against) minus the oracle's distance (direct_search_<arm>.json);
mean, 95 % t interval and TOST with margin 1.0 problem/run; R103 (nets 150-169) adds the one-sided
non-inferiority test against +1.0 (H1: loop - oracle < 1.0) as its primary. Secondary: the same with the loop scored on all 10 test
runs (front_dirgnn.json, as A118). A network where either side lies outside the flat front has no distance: it is
dropped from the pairs and counted (outside_front). Cost per network (prereg amendment W4): the oracle's distinct
selection runs (direct_search selection_runs: the 40-run common sweep plus "search"); the loop's runs from its summary
trace by loop_runs below. The loop's cost also needs the 800 training runs (640 + 160) on 40 other networks, reported
beside it, not divided per network. Writes learned_vs_search<tag>.json in the loop folder.
"""
import argparse
import json

import numpy as np
import pandas as pd
from scipy.stats import ttest_1samp

import data as D
from data import C
from per_cell import flat_front, front_distance
from loop import MAX_ITERATIONS
from screen import SCORE

MARGIN = 1.0  # R99 prereg: problems per run


def tost(d, margin):
    d = np.asarray(d)
    return float(max(ttest_1samp(d, -margin, alternative="greater").pvalue,
                     ttest_1samp(d, margin, alternative="less").pvalue))


def loop_runs(trace):
    """Runs one loop used on its network (loop.dirgnn_loop): 5 first gate runs, 1 observation run per iteration that
    proposed a move, 5 gate runs per attempt, and 1 more observation run when the loop stopped because nothing moved
    (an accepted last step before MAX_ITERATIONS)."""
    steps = [t for t in trace if t["iteration"] > 0]
    iterations = {t["iteration"] for t in steps}
    stopped_on_nothing = trace[-1]["accepted"] and len(iterations) < MAX_ITERATIONS
    return 5 + len(iterations) + 5 * len(steps) + int(stopped_on_nothing)


def summary(d):
    d = np.asarray(d, dtype=float)
    return {"mean_ci": C.mean_ci(d), "sd": float(d.std(ddof=1)), "tost_p_margin_1": tost(d, MARGIN),
            "noninferiority_p_margin_1": float(ttest_1samp(d, MARGIN, alternative="less").pvalue),
            "per_net": [float(x) for x in d]}


def main():
    p = argparse.ArgumentParser()
    D.add_arguments(p)
    p.add_argument("--run", required=True)
    p.add_argument("--search-tag", default="")
    args = p.parse_args()
    D.setup(args.model, args.graph, args.features)
    folder = D.RESULTS / "closed_loop" / args.run
    test = pd.read_csv(folder / "test_runs.csv")
    loop10 = json.load(open(folder / "front_dirgnn.json"))
    traces = json.load(open(folder / "summary.json"))["traces"]
    out = {"model": args.model, "run": args.run, "margin": MARGIN, "training_runs": 800, "arms": {}}
    for arm in ("none", "cre"):
        path = D.ROOT / "experiments" / "results" / args.model / f"direct_search_{arm}{args.search_tag}.json"
        if not path.exists():
            continue
        search = {r["net"]: r for r in json.load(open(path))["per_network"]}
        nets = sorted(search)
        primary, secondary, cost, loop_cost, outside = [], [], [], [], {"primary": [], "secondary": []}
        for net in nets:
            scoring = set(C.test_traffic(net)[SCORE])
            rows = test[(test.method == "dirgnn") & (test.net == net) & test.traffic.isin(scoring)]
            loop5 = front_distance(rows.problems.mean(), rows.handovers.mean(), flat_front(net))
            oracle = search[net]["minus_own_front"]
            loop10_net = loop10["minus_own_front_per_net"][loop10["nets"].index(net)]
            for key, side, store in (("primary", loop5, primary), ("secondary", loop10_net, secondary)):
                if side is None or oracle is None:
                    outside[key].append(net)
                else:
                    store.append(side - oracle)
            sel = search[net]["selection_runs"]
            cost.append(sel["common_sweep"] + sel["search"])
            loop_cost.append(loop_runs(traces[str(net)]))
        out["arms"][arm] = {"nets": nets, "outside_front": outside,
                            "primary_loop5_minus_search": summary(primary),
                            "secondary_loop10_minus_search": summary(secondary),
                            "search_selection_runs_per_net": C.mean_ci(cost),
                            "loop_runs_per_net": C.mean_ci(loop_cost)}
    with open(folder / f"learned_vs_search{args.search_tag}.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
