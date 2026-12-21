"""Per-cell screen (run register R43): does one setting per cell beat the common one?

Run from the repository root:  .venv/bin/python experiments/dirgnn/per_cell.py --model dirgnn_umi_meas [--axis column]
Writes experiments/results/<model>/per_cell_<axis>.json. Test networks 100-109, test traffic + 50..59 (10 runs each).

The A3 offset and hysteresis belong to the serving cell's reportConfig (TS 38.331), so a per-cell setting is a
CIO matrix with one value per row: W_ij = Hys - h_i for every neighbour j of cell i. The edge from i uses i's
setting and the reverse edge uses j's, so the two directions of a pair can differ without any per-edge value.
Per network, on the common sweep of screen.py (Hys_eff from -2 to 6 dB, TTT 0): the common h on runs 0-4, then
each cell's own h_i (the fewest problems on runs 0-4 over the edges leaving that cell, ties to the common h); the
per-cell matrix is then simulated, and both settings are scored on runs 5-9. Problems, ping-pongs and handovers
per run are reported, and the per-cell point's distance to the network's own flat front on runs 5-9 (front.py's
front: one hysteresis on the 0.5 dB grid, Hys_eff 0..6 dB, CIO 0; its problems interpolated at the per-cell
handover rate). [The 1 dB sweep alone would favour the per-cell point: between its points the front is convex.]
[Literature: Benzaghta et al. 2025, arXiv 2504.02633, per-cell A3 offset/TTT at 3 km/h; TTT per cell is not in this
screen.]
With --axis column the value belongs to the target cell instead: W_ij = Hys - h_j for every i, the same cell
individual offset for cell j in every neighbour's measurement configuration. This is the "into a cell" structure
that load-coupled interference and the positive control create (hard direction into the busier cell).
"""
import argparse
import json

import numpy as np

import data as D
from data import C
from front import FRONT_HYS
from screen import H_EFF, SCORE, SELECT, edge_problems, sweep_runs


def per_cell_setting(per, hc, axis):
    """h per cell: the fewest selection-run problems on the edges leaving (row) or entering (column) the cell,
    ties to hc."""
    edges = (lambda m, i: m[:, i, :]) if axis == "row" else (lambda m, i: m[:, :, i])
    return np.array([min(H_EFF, key=lambda h: (edges(per[h][SELECT], i).sum(), abs(h - hc))) for i in range(D.N)])


def scored(recs):
    """Problems, ping-pongs and handovers per run on the scoring runs 5-9."""
    tt = [C.totals(r) for r in recs[SCORE]]
    return {k: float(np.mean([t[k] for t in tt])) for k in ("problems", "ping_pong", "handovers")}


def flat_front(net):
    """(handovers, problems) per run on runs 5-9 of front.py's flat settings."""
    points = [scored(C.runs(C.jobs_for(C.LARGE, net, C.test_traffic(net), h, D.TTT, np.zeros((D.N, D.N)))))
              for h in FRONT_HYS]
    return [(p["handovers"], p["problems"]) for p in points]


def front_distance(problems, handovers, sweep):
    """Problems minus the common front at the same handovers ((handovers, problems) points); None outside."""
    ho, pr = zip(*sorted(sweep))
    if not ho[0] <= handovers <= ho[-1]:
        return None
    return float(problems - np.interp(handovers, ho, pr))


def main():
    p = argparse.ArgumentParser()
    D.add_arguments(p)
    p.add_argument("--axis", choices=["row", "column"], default="row", help="serving cell (row) or target (column)")
    args = p.parse_args()
    D.setup(args.model)
    runs = sweep_runs()
    rows = []
    for net in D.TEST_NETS:
        per = {h: edge_problems(runs[net][h]) for h in H_EFF}
        hc = min(H_EFF, key=lambda h: per[h][SELECT].sum())
        h_cell = per_cell_setting(per, hc, args.axis)
        w = D.HYS_DB - np.repeat(h_cell[:, None], D.N, axis=1).astype(float)
        w = w if args.axis == "row" else w.T.copy()
        np.fill_diagonal(w, 0.0)
        recs = C.runs(C.jobs_for(C.LARGE, net, C.test_traffic(net), D.HYS_DB, D.TTT, w))
        cell, flat = scored(recs), scored(runs[net][hc])
        rows.append({"net": net, "common_h_eff": hc, "cell_h_eff": h_cell.tolist(),
                     "cells_moved": int((h_cell != hc).sum()), "per_cell": cell, "common": flat,
                     "minus_own_front": front_distance(cell["problems"], cell["handovers"], flat_front(net))})
    dist = [r["minus_own_front"] for r in rows if r["minus_own_front"] is not None]
    report = {"model": args.model, "axis": args.axis,
              "per_cell_minus_common": {k: C.mean_ci([r["per_cell"][k] - r["common"][k] for r in rows])
                                        for k in ("problems", "ping_pong", "handovers")},
              "minus_own_front": C.mean_ci(dist) if len(dist) > 1 else None,
              "outside_front": len(rows) - len(dist), "per_network": rows}
    with open(D.RESULTS / f"per_cell_{args.axis}.json", "w") as fh:
        json.dump(report, fh, indent=1)
    print(json.dumps({k: v for k, v in report.items() if k != "per_network"}, indent=1))


if __name__ == "__main__":
    main()
