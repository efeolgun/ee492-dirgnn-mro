"""Direct per-edge search (run register R47): is there per-edge room that the screen's gates miss?

Run from the repository root:  .venv/bin/python experiments/dirgnn/direct_search.py --model dirgnn_umi_meas
Writes experiments/results/<model>/direct_search.json. Networks 100-107 by default, test traffic + 50..59.

No learner: per network, a coordinate search over the directed CIO matrix with real simulations. It starts at the
common setting chosen on runs 0-4 (as in screen.py). Each pass visits the edges with problems on runs 0-4 at the
current matrix, most problems first, and their reverse edges; each edge tries its CIO one dB up and one dB down
(the other edges fixed, within the common sweep's range) and keeps the move with the fewest problems on runs 0-4 if
it removes at least one. Up to 3 passes, or until a pass moves nothing. The final matrix and the common setting are
scored on runs 5-9: problems, ping-pongs and handovers per run, and the distance to the network's own flat front
(per_cell.py: front.py's 0.5 dB hysteresis grid).
[A Bayesian optimisation over all directed edges (about 145 active per network) is not practical with this budget;
the search is greedy, so its result is a lower bound on the per-edge room, scored on held-out runs.]
--constraint (run register R87, pre-registration in the development records):
"symmetric" moves W_ij and W_ji by the same step (the pair's window changes, its border stays), "antisymmetric" by
opposite steps (the border moves, the window stays); visits the unordered pairs, ranked by the larger problem count
of their two edges. Without --constraint the output is the R47 one; with it (also "none") the output is
direct_search_<constraint>.json and adds per network the final W, mean |s - s_common| and mean |a| over the pairs
(s = (W_ij + W_ji) / 2, a = (W_ij - W_ji) / 2), attempts (handovers + state-2 failures) and too-late per run.
--tag (run register R99) adds a suffix to the output file, so a search on other networks keeps the R47/R87/R97 files.
--start ARM (run register R109, review Z1) starts each network's search from the final W of direct_search_<ARM><tag>.json
instead of the best common setting (a per-edge refinement of a CRE result); the output is
direct_search_<constraint>_from_<ARM><tag>.json and its search runs count the settings beyond that start.
Run register R97 (pre-registration in the development records) adds per-cell arms that
visit cells, ranked by the problems on the edges entering or leaving them: "cre" moves one bias c_k per cell, so
W_ij = W_common + c_j - c_i (W_ik + step for every i, W_kj - step for every j: Ocn = c_j and Ocp = c_i in the A3
condition of mro/a3.py); "target" moves only the column, W_ik + step for every i (the per-target-cell form of
per_cell.py --axis column, with this search).
"""
import argparse
import json

import numpy as np
from scipy import stats

import data as D
from data import C
from per_cell import flat_front, front_distance, scored
from screen import H_EFF, SCORE, SELECT, common

W_RANGE = (D.HYS_DB - max(H_EFF), D.HYS_DB - min(H_EFF))
PASSES = 3


def records(net, w):
    return C.runs(C.jobs_for(C.LARGE, net, C.test_traffic(net), D.HYS_DB, D.TTT, w))


def selection_problems(net, w):
    """Total problems on runs 0-4 and the (n, n) problems per directed edge there."""
    jobs = C.jobs_for(C.LARGE, net, C.test_traffic(net), D.HYS_DB, D.TTT, w)[SELECT]
    recs = C.runs(jobs)
    edges = sum(sum(r["counts"][k] for k in ("too_late", "too_early", "wrong_cell", "ping_pong")) for r in recs)
    return sum(C.totals(r)["problems"] for r in recs), edges


REVERSE_STEP = {"symmetric": 1.0, "antisymmetric": -1.0}  # the reverse edge's step per unit step (R87)
CELL_STEP = {"cre": (1.0, -1.0), "target": (1.0, 0.0)}  # (column, row) step of cell k per unit step (R97)


def visit_order(edges, constraint):
    """Directed edges with problems, most first, each followed by its reverse; with a constraint, unordered pairs
    ranked by the larger problem count of their two edges."""
    if constraint in CELL_STEP:
        touching = edges.sum(axis=0) + edges.sum(axis=1)
        return [int(k) for k in sorted(np.nonzero(touching)[0], key=lambda k: -touching[k])]
    order = sorted(zip(*np.nonzero(edges)), key=lambda e: -edges[e])
    if constraint in REVERSE_STEP:
        return list(dict.fromkeys([(int(min(i, j)), int(max(i, j))) for i, j in order]))
    return list(dict.fromkeys([e for i, j in order for e in ((int(i), int(j)), (int(j), int(i)))]))


def moved_cell(w, k, step, constraint):
    """w with cell k's column (edges into k) and row (edges out of k) moved by CELL_STEP[constraint] * step; None if a
    moved value leaves the common sweep's range."""
    trial = w.copy()
    into, out = CELL_STEP[constraint]
    others = np.arange(len(w)) != k
    trial[others, k] += into * step
    trial[k, others] += out * step
    touched = np.concatenate([trial[others, k], trial[k, others]])
    if not np.all((W_RANGE[0] <= touched) & (touched <= W_RANGE[1])):
        return None
    return trial


def moved(w, i, j, step, constraint):
    """w with edge (i, j) moved by step and, under a constraint, its reverse edge by the matching step; None if a
    moved value leaves the common sweep's range."""
    trial = w.copy()
    trial[i, j] += step
    if constraint in REVERSE_STEP:
        trial[j, i] += REVERSE_STEP[constraint] * step
    if any(not W_RANGE[0] <= trial[e] <= W_RANGE[1] for e in ((i, j), (j, i))):
        return None
    return trial


def search(net, w, constraint=None):
    """Greedy search from w; returns the final offsets, the kept moves and the selection runs (R99 cost, review C1):
    "search" = 5 runs per distinct setting simulated beyond the start (a setting met again is read from the cache),
    "search_evaluations" = 5 runs per evaluation, the start and each pass's re-evaluation included."""
    best, edges = selection_problems(net, w)
    moves, evaluated = 0, 1
    seen = {w.tobytes()}  # the start setting is one of the common sweep's settings: its runs are counted there
    for _ in range(PASSES):
        moved_now = 0
        for unit in visit_order(edges, constraint):
            trials = []
            for step in (1.0, -1.0):
                trial = (moved_cell(w, unit, step, constraint) if constraint in CELL_STEP
                         else moved(w, *unit, step, constraint))
                if trial is not None:
                    trials.append((selection_problems(net, trial)[0], trial))
                    evaluated += 1
                    seen.add(trial.tobytes())
            if trials:
                value, trial = min(trials, key=lambda t: t[0])
                if value <= best - 1:
                    best, w, moved_now = value, trial, moved_now + 1
        moves += moved_now
        if not moved_now:
            break
        best, edges = selection_problems(net, w)
        evaluated += 1
    runs = SELECT.stop - SELECT.start
    return w, moves, {"search": runs * (len(seen) - 1), "search_evaluations": runs * evaluated}


def extra(recs):
    """Attempts (handovers + state-2 failures) and too-late per run on the scoring runs (R87)."""
    tt = [C.totals(r) for r in recs[SCORE]]
    return {"attempts": float(np.mean([t["handovers"] + t["hof_state2"] for t in tt])),
            "too_late": float(np.mean([t["too_late"] for t in tt]))}


def split(w, w0):
    """Mean |s - s_common| and mean |a| over the unordered pairs (R86 / R87)."""
    iu = np.triu_indices(D.N, 1)
    s, a = (w + w.T) / 2, (w - w.T) / 2
    return {"mean_abs_s_minus_common_db": float(np.abs(s - (w0 + w0.T) / 2)[iu].mean()),
            "mean_abs_a_db": float(np.abs(a)[iu].mean())}


def contrast(load, arm, ref):
    """Front distance and raw contrasts of one arm against a reference arm, paired by net (R87 section 4)."""
    base = {r["net"]: r for r in load[ref]["per_network"]}
    rows = load[arm]["per_network"]
    both = [r for r in rows if r["minus_own_front"] is not None and base[r["net"]]["minus_own_front"] is not None]
    d = np.array([r["minus_own_front"] - base[r["net"]]["minus_own_front"] for r in both])
    p = (float(stats.ttest_1samp(d, 0.0, alternative="greater").pvalue)
         if len(d) > 1 and not np.allclose(d, d[0]) else None)
    raw = {k: C.mean_ci([(r["search"] | r["extra"])[k] - (base[r["net"]]["search"] | base[r["net"]]["extra"])[k]
                         for r in rows]) for k in ("problems", "handovers", "attempts", "too_late")}
    return {f"front_minus_{ref}": C.mean_ci(d) if len(d) > 1 else None, "p_greater": p,
            "nets_in_front_contrast": [r["net"] for r in both],
            "outside_front": sorted(set(base) - {r["net"] for r in both}),
            "reading_from_raw": len(rows) - len(both) >= 2, f"raw_minus_{ref}": raw,
            "split": {k: float(np.mean([r["split"][k] for r in rows])) for k in rows[0]["split"]}}


def mean_split(load, arm):
    return {k: float(np.mean([r["split"][k] for r in load[arm]["per_network"]]))
            for k in load[arm]["per_network"][0]["split"]}


def compare(results):
    """R87 primary and secondary contrasts against the "none" arm (pre-registration sections 4 and 8)."""
    load = {c: json.load(open(results / f"direct_search_{c}.json")) for c in ("none", "symmetric", "antisymmetric")}
    out = {c: contrast(load, c, "none") for c in ("symmetric", "antisymmetric")}
    out["none_split"] = mean_split(load, "none")
    return out


def compare_r97(results):
    """R97 primary (cre - none) and secondary contrasts (pre-registration section 3)."""
    arms = ("none", "antisymmetric", "cre", "target")
    load = {c: json.load(open(results / f"direct_search_{c}.json")) for c in arms}
    out = {f"{a}_vs_{r}": contrast(load, a, r)
           for a, r in (("cre", "none"), ("cre", "antisymmetric"), ("target", "none"), ("target", "cre"))}
    out["split"] = {c: mean_split(load, c) for c in arms}
    out["none_front_recheck"] = [  # review V5: the stored none distances against a freshly simulated front
        {"net": r["net"], "stored": r["minus_own_front"],
         "fresh": front_distance(r["search"]["problems"], r["search"]["handovers"], flat_front(r["net"]))}
        for r in load["none"]["per_network"]]
    return out


def main():
    p = argparse.ArgumentParser()
    D.add_arguments(p)
    p.add_argument("--nets", type=int, nargs="+", default=D.TEST_NETS[:8])
    p.add_argument("--constraint", choices=("none", *REVERSE_STEP, *CELL_STEP), help="R87 / R97 arm (module text)")
    p.add_argument("--compare", action="store_true", help="R87: the three arms' contrasts against none")
    p.add_argument("--compare-r97", action="store_true", help="R97: the cell arms' contrasts")
    p.add_argument("--tag", default="", help="suffix of the output file (R99: other networks than R87's)")
    p.add_argument("--start", choices=("none", *REVERSE_STEP, *CELL_STEP), help="R109: start from that arm's final W")
    args = p.parse_args()
    D.setup(args.model)
    if args.compare or args.compare_r97:
        out = compare_r97(D.RESULTS) if args.compare_r97 else compare(D.RESULTS)
        name = "direct_search_r97_compare.json" if args.compare_r97 else "direct_search_r87_compare.json"
        with open(D.RESULTS / name, "w") as fh:
            json.dump(out, fh, indent=1)
        print(json.dumps(out, indent=1))
        return
    if args.start and not args.constraint:
        p.error("--start needs --constraint")
    starts = {}
    if args.start:
        stored = json.load(open(D.RESULTS / f"direct_search_{args.start}{args.tag}.json"))["per_network"]
        starts = {r["net"]: np.array(r["final_w"]) for r in stored}
    rows = []
    for net in args.nets:
        sweep = {h: records(net, common(h)) for h in H_EFF}
        hc = min(H_EFF, key=lambda h: sum(C.totals(r)["problems"] for r in sweep[h][SELECT]))
        start = starts[net] if args.start else common(hc)
        w, moves, search_runs = search(net, start, args.constraint)  # review C1: distinct settings simulated
        recs = records(net, w)
        found, flat = scored(recs), scored(sweep[hc])
        front = flat_front(net)
        off = ~np.eye(D.N, dtype=bool)
        rows.append({"net": net, "common_h_eff": hc, "moves": moves,
                     "selection_runs": {"common_sweep": len(H_EFF) * (SELECT.stop - SELECT.start), **search_runs},
                     "edges_off_common": int((np.abs(w - common(hc)) > 0)[off].sum()),
                     "mean_abs_direction_db": float(np.abs(w - w.T)[off].mean()),
                     "search": found, "common": flat,
                     "minus_own_front": front_distance(found["problems"], found["handovers"], front)})
        if args.constraint:
            rows[-1] |= {"extra": extra(recs), "split": split(w, common(hc)), "final_w": w.tolist()}
        print(json.dumps({k: v for k, v in rows[-1].items() if k != "final_w"}), flush=True)
    dist = [r["minus_own_front"] for r in rows if r["minus_own_front"] is not None]
    report = {"model": args.model, "nets": args.nets,
              "search_minus_common": {k: C.mean_ci([r["search"][k] - r["common"][k] for r in rows])
                                      for k in ("problems", "ping_pong", "handovers")},
              "minus_own_front": C.mean_ci(dist) if len(dist) > 1 else None,
              "outside_front": len(rows) - len(dist), "per_network": rows}
    arm = f"{args.constraint}_from_{args.start}" if args.start else args.constraint
    name = f"direct_search_{arm}{args.tag}.json" if args.constraint else f"direct_search{args.tag}.json"
    with open(D.RESULTS / name, "w") as fh:
        json.dump(report, fh, indent=1)
    print(json.dumps({k: v for k, v in report.items() if k != "per_network"}, indent=1))


if __name__ == "__main__":
    main()
