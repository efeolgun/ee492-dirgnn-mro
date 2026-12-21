"""Analysis of the frozen-offset runs on new traffic (run register R93, pre-registration
the development records section 4). Fixed before any fresh_traffic json was read.

Run from the repository root after fresh_traffic.py has written the 7 arms:
    uv run python experiments/dirgnn/r93_analysis.py
Primary (A2 = directed pair, nets 110-129): C1 front distance and C2 minus common_fine, Holm over these 2.
A1 (directed pair, nets 100-109, discovery): the same two measures, no Holm, sign only.
Secondary (nets 110-129): directed minus undirected / MLP front distance per net (the R89 measure), pair and backoff3
rules, Holm over these 4. The relative size of C2 (mean / common_fine mean) is descriptive: its scaled interval
ignores the noise of the denominator. No equivalence test. Writes experiments/results/dirgnn_pc/r93_analysis.json.
"""
import json
import pathlib

import numpy as np

from arm_contrasts import contrast
from stats import holm, paired_test

LOOPS = pathlib.Path(__file__).resolve().parents[1] / "results" / "dirgnn_pc" / "graph_full" / "features_rsrq" / "closed_loop"
PAIR, BACKOFF = "greedy_delta1_pair_lam1", "greedy_delta1_backoff3_lam1"
A1 = f"directed_iid_{PAIR}"
A2 = f"nets110-129_directed_iid_{PAIR}"
SECONDARY = [  # (label, directed folder, other folder)
    ("L12 pair", A2, f"nets110-129_undirected_iid_{PAIR}"),
    ("L13 pair", A2, f"nets110-129_no_mp_iid_{PAIR}"),
    ("L12 backoff3", f"nets110-129_directed_iid_{BACKOFF}", f"nets110-129_undirected_iid_{BACKOFF}"),
    ("L13 backoff3", f"nets110-129_directed_iid_{BACKOFF}", f"nets110-129_no_mp_iid_{BACKOFF}"),
]


def read(folder, loops=LOOPS):
    return json.loads((loops / folder / "fresh_traffic_dirgnn.json").read_text())


def verdict(ci):
    return "holds" if ci[1] < 0 else ("reversed" if ci[0] > 0 else "not shown")


def measures(arm):
    front = paired_test(arm["minus_own_front_per_net"])
    fine = paired_test(arm["minus_common_fine_per_net"])
    base = arm["common_fine_problems_per_run"]
    relative = {"mean": fine["mean"] / base, "scaled_ci95": [c / base for c in fine["ci95"]], "descriptive": True}
    return {"nets": arm["nets"], "outside_front": arm["outside_front"], "C1_front": front, "C2_common_fine": fine,
            "C2_relative": relative}


def analyse(loops=LOOPS):
    a2 = measures(read(A2, loops))
    for key, adj in zip(("C1_front", "C2_common_fine"), holm([a2["C1_front"]["p"], a2["C2_common_fine"]["p"]])):
        a2[key]["p_holm"] = float(adj)
        a2[key]["verdict"] = verdict(a2[key]["ci95"])
    a1 = measures(read(A1, loops))
    for key in ("C1_front", "C2_common_fine"):
        a1[key]["sign"] = "negative" if a1[key]["mean"] < 0 else "not negative"
    rows = []
    for label, own, other in SECONDARY:
        x, y = read(own, loops), read(other, loops)
        assert x["nets"] == y["nets"], f"{label}: networks differ"
        rows.append({"test": label, "directed": own, "other": other,
                     **contrast(np.array(x["minus_own_front_per_net"]), np.array(y["minus_own_front_per_net"]))})
    for r, adj in zip(rows, holm([r["p"] for r in rows])):
        r["p_holm"] = float(adj)
        r["reading"] = ("directed better" if r["mean"] < 0 else "directed worse") if adj < 0.05 else "undecided"
        for k in ("tost_p", "margin"):  # no equivalence test in R93 (pre-registration section 4)
            r.pop(k, None)
    return {"A2_primary": a2, "A1_discovery": a1, "secondary": rows,
            "finals_sha256": {f: read(f, loops)["finals_sha256"] for f in {A1, A2} | {s[1] for s in SECONDARY}
                              | {s[2] for s in SECONDARY}}}


def main():
    out = analyse()
    (LOOPS.parents[2] / "r93_analysis.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
