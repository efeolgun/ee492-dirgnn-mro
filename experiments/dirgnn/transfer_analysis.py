"""The proposal's transfer test in both directions (run register R95 = E2; proposal: trained on 13 cells and tested on 7
"and vice versa"; success = the transferred model better than a model trained from scratch with limited data on the new
layout). Fixed before any R95 run.

Run from the repository root after the loops and their front checks (front.py):
    uv run python experiments/dirgnn/transfer_analysis.py
Model dirgnn_pc, graph full, rsrq features, greedy delta 1 pair rule. Per network, the loop's distance to the network's
own flat front at the run's handovers (front_dirgnn.json). Arms per layout: transferred (from_<other layout>_...) and
limited-scratch (train4_..., train.py --train-nets 4).
PRIMARY (4 tests, Holm): transferred minus limited-scratch, per network, one-sided t test (H1: transferred lower),
for 13 -> 7 and 7 -> 13, directed and no_mp. The limited arm's own front distance is reported beside it.
SECONDARY (7 -> 13, directed, R53's criteria): transferred minus common (problems per run, CI upper < 0 = "transfer
holds") and transferred minus the own 13-cell directed loop (problems per run; equivalence margin 0.48 = 10 % of that
loop's front gain 4.81, R82 stage 1). Writes experiments/results/dirgnn_pc/transfer_analysis.json.
"""
import json
import pathlib

import numpy as np
import pandas as pd
from scipy import stats as sps

from stats import holm, paired_test

BASE = pathlib.Path(__file__).resolve().parents[1] / "results" / "dirgnn_pc" / "graph_full" / "features_rsrq"
RULE = "iid_greedy_delta1_pair_lam1"
LAYOUT_DIR = {"large": BASE / "closed_loop", "medium": BASE / "layout_medium" / "closed_loop"}
TESTS = [  # (label, layout the loop runs on, source layout)
    ("13 -> 7", "medium", "large"),
    ("7 -> 13", "large", "medium"),
]
LEARNERS = ("directed", "no_mp")
MARGIN_7_TO_13 = 0.48


def front(layout, run, base=None):
    d = json.loads(((base or LAYOUT_DIR)[layout] / run / "front_dirgnn.json").read_text())
    return d["nets"], np.array(d["minus_own_front_per_net"])


def per_net(layout, run, method="dirgnn", base=None):
    t = pd.read_csv((base or LAYOUT_DIR)[layout] / run / "test_runs.csv")
    return t[t.method == method].groupby("net")["problems"].mean()


def one_sided_less(d):
    d = np.asarray(d, dtype=float)
    if np.allclose(d, d[0]):
        return 0.0 if d[0] < 0 else 1.0
    return float(sps.ttest_1samp(d, 0.0, alternative="less").pvalue)


def verdict_equivalence(t, margin):
    lo, hi = t["ci95"]
    if lo > 0:
        return "loss shown (CI above 0)"
    if hi < 0:
        return "transferred better (CI below 0)"
    return "equivalent (TOST)" if t["tost_margin"] < margin else "no loss shown, not equivalent"


def analyse(base=None):
    rows = []
    for label, layout, source in TESTS:
        for learner in LEARNERS:
            nets_t, transferred = front(layout, f"from_{source}_{learner}_{RULE}", base)
            nets_l, limited = front(layout, f"train4_{learner}_{RULE}", base)
            assert nets_t == nets_l, f"{label} {learner}: networks differ"
            d = transferred - limited
            rows.append({"test": f"{label} {learner}", "nets": nets_t, "difference": paired_test(d),
                         "p_one_sided": one_sided_less(d), "transferred_front": paired_test(transferred),
                         "limited_front": paired_test(limited)})
    for r, adj in zip(rows, holm([r["p_one_sided"] for r in rows])):
        r["p_holm"] = float(adj)
        r["reading"] = "transfer beats limited-data training" if adj < 0.05 else "not shown"
    run = f"from_medium_directed_{RULE}"
    vs_common = paired_test(per_net("large", run, base=base) - per_net("large", run, "common", base))
    vs_own = paired_test(per_net("large", run, base=base) - per_net("large", f"directed_{RULE}", base=base))
    holds = vs_common["ci95"][1] < 0
    secondary = {"transferred_minus_common": vs_common,
                 "transferred_minus_common_verdict": "transfer holds" if holds else "transfer not shown",
                 "transferred_minus_own": vs_own, "margin": MARGIN_7_TO_13,
                 "transferred_minus_own_verdict": verdict_equivalence(vs_own, MARGIN_7_TO_13)}
    return {"primary": rows, "secondary_7_to_13_directed": secondary}


def main():
    out = analyse()
    (BASE.parents[1] / "transfer_analysis.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
