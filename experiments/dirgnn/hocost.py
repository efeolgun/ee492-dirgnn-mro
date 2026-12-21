"""Does the comparison with the common offset change when handovers cost something? (sensitivity, after loop.py)

Run from the repository root:
    uv run python experiments/dirgnn/hocost.py --model dirgnn --run directed_iid_greedy_delta1_lam1
Score per run: problems + w x handovers, for w in WEIGHTS. The MRO cost of Viering et al. (ISWCS 2011, Eq. 9) weighs
radio link failures and rapid handovers and has no handover-count term; a handover's signalling cost is the
reason a plain count is added here [my choice: w is swept, not chosen]. Per w, the common offset (on
every pair, and on the graph only) is tuned again on the training networks (the runs of loop.py's tuning) and
scored with the final Dir-GNN matrix of the closed loop on the test traffic; the Dir-GNN was not retrained (its
decoder predicts only L, E and P).
Writes hocost.json next to the loop's summary.json.
"""
import argparse
import json

import numpy as np
import pandas as pd

import data as D
from data import C
from loop import COMMON_VALUES, common_cio

WEIGHTS = [0.0, 0.005, 0.01, 0.02, 0.05, 0.1]


def cost(recs, w):
    return np.array([C.totals(r)["problems"] + w * C.totals(r)["handovers"] for r in recs])


def main():
    p = argparse.ArgumentParser()
    D.add_arguments(p)
    p.add_argument("--run", required=True, help="folder name under closed_loop/")
    args = p.parse_args()
    D.setup(args.model, args.graph, args.features)
    folder = D.RESULTS / "closed_loop" / args.run
    test = pd.read_csv(folder / "test_runs.csv")
    out = []
    for rival, graph_only in (("common", False), ("common_graph", True)):
        graphs = {net: D.graph(net) if graph_only else None for net in D.TRAIN_NETS + D.TEST_NETS}

        def runs(nets, traffic, c):
            return {net: C.runs(C.jobs_for(C.LARGE, net, traffic(net), D.HYS_DB, D.TTT, common_cio(c, graphs[net])))
                    for net in nets}
        train = {c: sum(runs(D.TRAIN_NETS, lambda n: C.train_traffic(n, 3), c).values(), []) for c in COMMON_VALUES}
        for w in WEIGHTS:
            c = min(COMMON_VALUES, key=lambda v: cost(train[v], w).mean())
            rival_test = runs(D.TEST_NETS, C.test_traffic, c)
            diffs, means = [], []
            for net in D.TEST_NETS:
                g = test[(test.net == net) & (test.method == "dirgnn")].sort_values("traffic")
                dirgnn = (g.problems + w * g.handovers).to_numpy()
                other = cost(sorted(rival_test[net], key=lambda r: r["traffic"]), w)
                diffs.append(float((dirgnn - other).mean()))
                means.append((dirgnn.mean(), other.mean()))
            out.append({"rival": rival, "w": w, "tuned_offset_db": c,
                        "dirgnn_per_run": float(np.mean([m[0] for m in means])),
                        "rival_per_run": float(np.mean([m[1] for m in means])),
                        "dirgnn_minus_rival": list(C.mean_ci(diffs))})
            print(out[-1], flush=True)
    with open(folder / "hocost.json", "w") as fh:
        json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
