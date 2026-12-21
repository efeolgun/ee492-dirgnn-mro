"""Screen of one failure model without a learner: calibration, common sweep, per-edge headroom and direction asymmetry.

Run from the repository root:  uv run python experiments/dirgnn/screen.py --model dirgnn_fading
Writes experiments/results/<model>/screen.json. Test networks 100-109, test traffic + 50..59 (10 runs each).

1. Calibration, TR 36.839 Set 2 (A3 offset 3 dB, TTT 160 ms -> 1 step, walkers 3 km/h) at W = 0: handover failures
   in state 2 and 3 per attempt (handovers + state-2 failures). TR 36.839 Table 5.5.1.2.1: 3.705 % and 0.113 %.
2. Common sweep at Hys 3 dB, TTT 0: the same offset W on every pair, given as Hys_eff = Hys - W from -2 to 6 dB.
   Per run: each problem type, handovers and handover failures; where each problem type starts.
3. Per-edge headroom (screen): per network, the common Hys_eff and each directed edge's own Hys_eff (the one with
   the fewest problems on that edge, ties to the common value) chosen on runs 0-4 and scored on runs 5-9.
   [Screen only: the sweep moves both directions of a pair together, so a per-edge optimum ignores the coupling
   of a pair; an edge's problems are those `mro.cio_update.edge_counts` puts on it.]
4. Direction asymmetry at W = 0: per unordered pair with traffic, crossings of the strongest cell and handover
   attempts each way; one-way pairs (all, and those with 5 or more events); and the pairs whose split differs from
   50/50 at p < 0.05 (exact binomial test), about 5 % of the pairs by chance when there is no asymmetry.
5. Directed screen (the gate before a Dir-GNN run; after the outside review of 05.12.2026): per pair, the two
   directions get different offsets with the same sum, W_ij = Hys - h + d s_ij and W_ji = Hys - h - d s_ij, so the
   pair's ping-pong window stays that of Hys_eff h and only the boundary moves; s_ij = +1 on the edge into the
   cell with more served user-steps on the observation runs + 80..84 at W = 0 (d > 0 widens the loaded cell, the
   direction the load-scaled interference makes hard); with --sign flow, s_ij = +1 on the edge crossed more often
   (strongest-cell changes on the same runs; d > 0 hands over earlier along the flow, later against it); with
   --sign pa, an oracle of the model's P_A plan, s_ij = +1 into the cell with the higher P_A (run register R78;
   written to screen_pa.json, so the load screen stays). Per
   network, (h, d) and the common h (d = 0) chosen on runs 0-4 (ties to d = 0) and scored on runs 5-9. Every (h, d) is
   also reported with its handovers per run: the problems-versus-handovers points of a weight-free (Pareto)
   comparison.
   Floor [added 05.12.2026, outside review]: where the chosen common setting already has (almost) no problems, no
   setting can beat it, so "no gain" there means "untestable"; `floor_networks` counts the networks whose common
   setting has 0 problems on the scoring runs. Off the floor, the same selection per fixed h (the best d against
   d = 0 at that h) asks whether a direction helps at a handover rate where problems remain.
6. With --ttt [added 05.12.2026, simulator audit]: the common sweep also at TTT 1 and 2 steps (200, 400 ms), so the
   flat rival may tune TTT as well; per network, (Hys_eff, TTT) chosen on runs 0-4 (ties to the shorter TTT) against
   the TTT-0 choice, scored on runs 5-9, and every (Hys_eff, TTT) with its problems and handovers per run.
"""
import argparse
import json

import numpy as np
from scipy.stats import binomtest

import data as D
from data import C
from mro.simulator import simulate

H_EFF = [-2, 0, 1, 2, 3, 4, 5, 6]
TYPES = ("too_late", "too_early", "wrong_cell", "ping_pong")
SELECT, SCORE = slice(0, 5), slice(5, 10)
W0 = int(D.HYS_DB)  # the Hys_eff of W = 0
H_DIR, D_DIR = [1, 2, 3, 4], [-2, -1, 0, 1, 2]
TTT_STEPS = [1, 2]
CALIBRATION_TTT = 1  # TR 36.839 Set 2's TTT of 160 ms as one 200 ms step (our mapping)
TR_SET2_PCT = [3.705, 0.113]  # TR 36.839 Table 5.5.1.2.1, Set 2: state-2 and state-3 handover failures, %
PARETO_KEYS = ("problems_per_run", "handovers_per_run", "rejections_per_run", "rejection_rlf_per_run")


def common(h):
    return np.full((D.N, D.N), D.HYS_DB - h)


def calibration():
    recs = C.runs([j for net in D.TEST_NETS for j in C.jobs_for(C.LARGE, net, C.test_traffic(net), D.HYS_DB,
                                                                CALIBRATION_TTT, np.zeros((D.N, D.N)))])
    ho = sum(C.totals(r)["handovers"] for r in recs)
    hof2, hof3 = sum(r["hof_state2"] for r in recs), sum(r["hof_state3"] for r in recs)
    return {"hof_state2_pct": 100 * hof2 / (ho + hof2), "hof_state3_pct": 100 * hof3 / (ho + hof2),
            "tr36839_set2_pct": TR_SET2_PCT}


def sweep_runs(hs=H_EFF):
    """{net: {h: records}} of the common sweep."""
    return {net: {h: C.runs(C.jobs_for(C.LARGE, net, C.test_traffic(net), D.HYS_DB, D.TTT, common(h)))
                  for h in hs} for net in D.TEST_NETS}


def sweep_table(runs, hs=H_EFF):
    out = {}
    for h in hs:
        tt = [C.totals(r) for net in D.TEST_NETS for r in runs[net][h]]
        row = {k: float(np.mean([t[k] for t in tt])) for k in TYPES + ("problems", "handovers", "hof_state2",
                                                                         "hof_state3", "hof_on_target")}
        row["problem_rate"] = float(C.problem_rate([r for net in D.TEST_NETS for r in runs[net][h]]))
        for key in ("rejections", "rejection_rlf"):
            row[key] = float(np.mean([r.get(key, 0) for net in D.TEST_NETS for r in runs[net][h]]))
        out[h] = row
    return out


def edge_problems(recs):
    """(runs, n, n) problems per directed edge."""
    return np.array([sum(r["counts"][k] for k in TYPES) for r in recs], dtype=float)


def headroom(runs):
    rows, diffs = [], []
    for net in D.TEST_NETS:
        per = {h: edge_problems(runs[net][h]) for h in H_EFF}
        hc = min(H_EFF, key=lambda h: per[h][SELECT].sum())
        own = np.full((D.N, D.N), hc)
        for i in range(D.N):
            for j in range(D.N):
                if i != j:
                    own[i, j] = min(H_EFF, key=lambda h: (per[h][SELECT][:, i, j].sum(), abs(h - hc)))
        edge_score = sum(per[own[i, j]][SCORE][:, i, j].sum() for i in range(D.N) for j in range(D.N) if i != j) / 5
        common_score = per[hc][SCORE].sum() / 5
        active = [(i, j) for i in range(D.N) for j in range(D.N) if i != j
                  and any(per[h][:, i, j].sum() > 0 for h in H_EFF)]
        off_common = sum(per[hc][:, i, j].sum() > 0 for i, j in active)
        rows.append({"net": net, "common_h_eff": hc, "common": common_score, "per_edge": edge_score,
                     "edges_moved": int(sum(own[e] != hc for e in active)), "active_edges": len(active),
                     "active_edges_with_problems_at_common": int(off_common)})
        diffs.append(edge_score - common_score)
    return {"per_network": rows, "per_edge_minus_common_per_run": C.mean_ci(diffs)}


def asymmetry(recs_by_net):
    out = {"pairs": 0, "too_late_each_way": []}
    for name in ("crossings", "attempts"):
        out.update({f"one_way_{name}": 0, f"one_way_{name}_5plus": 0, f"significant_{name}": 0})
    for recs in recs_by_net.values():
        cross = sum(r["crossings"] for r in recs)
        att = sum(r["attempts"] for r in recs)
        late = sum(r["counts"]["too_late"] for r in recs)
        for i in range(D.N):
            for j in range(i + 1, D.N):
                if cross[i, j] + cross[j, i] + att[i, j] + att[j, i] == 0:
                    continue
                out["pairs"] += 1
                for name, m in (("crossings", cross), ("attempts", att)):
                    a, b = int(m[i, j]), int(m[j, i])
                    out[f"one_way_{name}"] += int(a + b > 0 and min(a, b) == 0)
                    out[f"one_way_{name}_5plus"] += int(a + b >= 5 and min(a, b) == 0)
                    out[f"significant_{name}"] += int(a + b > 0 and binomtest(a, a + b).pvalue < 0.05)
                if late[i, j] + late[j, i] > 0:
                    out["too_late_each_way"].append([int(late[i, j]), int(late[j, i])])
    return out


def direction(net, sign):
    """s_ij at W = 0 (observation runs): "load" +1 on the edges into the cell with more served user-steps, "flow" +1
    on the edge with more crossings than its reverse; -1 on the reverse edge, 0 on a tie. "pa" is an oracle of the
    model's P_A plan (run register R78): +1 on the edges into a cell whose P_A is above that of the source cell."""
    if sign == "pa":
        w = simulate(C.LARGE, C.obs_traffic(net, 1)[0], 0, channel=C.CHANNEL, network_seed=net).interference_weight
        return np.sign(w[None, :] - w[:, None])
    recs = C.runs(C.jobs_for(C.LARGE, net, C.obs_traffic(net, 5), D.HYS_DB, D.TTT, np.zeros((D.N, D.N))))
    if sign == "flow":
        m = sum(r["crossings"] for r in recs).astype(float)
        return np.sign(m - m.T)
    load = sum(r["load_user_steps"] for r in recs).astype(float)
    return np.sign(load[None, :] - load[:, None])


def directed(runs, sign="load"):
    points = {(h, d): [] for h in H_DIR for d in D_DIR}
    diffs, rows, fixed = [], [], {h: [] for h in H_DIR}
    for net in D.TEST_NETS:
        s = direction(net, sign)
        per = {}
        for h in H_DIR:
            for d in D_DIR:
                recs = runs[net][h] if d == 0 else C.runs(C.jobs_for(C.LARGE, net, C.test_traffic(net), D.HYS_DB,
                                                                     D.TTT, common(h) + d * s))
                tt = [C.totals(r) for r in recs]
                per[h, d] = np.array([t["problems"] for t in tt], dtype=float)
                points[h, d].append((per[h, d].mean(), np.mean([t["handovers"] for t in tt]),
                                     np.mean([r.get("rejections", 0) for r in recs]),
                                     np.mean([r.get("rejection_rlf", 0) for r in recs])))
        best = min(per, key=lambda k: (per[k][SELECT].sum(), abs(k[1])))
        hc = min(H_DIR, key=lambda h: per[h, 0][SELECT].sum())
        diffs.append(per[best][SCORE].mean() - per[hc, 0][SCORE].mean())
        rows.append({"net": net, "chosen_h": best[0], "chosen_d": best[1], "common_h": hc,
                     "directed": float(per[best][SCORE].mean()), "common": float(per[hc, 0][SCORE].mean())})
        for h in H_DIR:
            dh = min(D_DIR, key=lambda d: (per[h, d][SELECT].sum(), abs(d)))
            fixed[h].append((dh, per[h, dh][SCORE].mean() - per[h, 0][SCORE].mean(), per[h, 0][SCORE].mean()))
    return {"per_network": rows, "directed_minus_common_per_run": C.mean_ci(diffs),
            "floor_networks": sum(r["common"] == 0 for r in rows),
            "fixed_h": [{"h_eff": h, "common_problems_per_run": float(np.mean([f[2] for f in fixed[h]])),
                         "chosen_d": [f[0] for f in fixed[h]],
                         "directed_minus_common_per_run": C.mean_ci([f[1] for f in fixed[h]])} for h in H_DIR],
            "pareto": [{"h_eff": h, "d": dd, **{k: float(np.mean([p[i] for p in points[h, dd]]))
                                                for i, k in enumerate(PARETO_KEYS)}} for h, dd in points]}


def ttt_sweep(runs):
    """Common sweep over (Hys_eff, TTT): the TTT-tuned flat rival against the TTT-0 one."""
    points = {(h, t): [] for t in [D.TTT] + TTT_STEPS for h in H_EFF}
    diffs, rows = [], []
    for net in D.TEST_NETS:
        per = {}
        for h, t in points:
            recs = runs[net][h] if t == D.TTT else C.runs(C.jobs_for(C.LARGE, net, C.test_traffic(net), D.HYS_DB, t,
                                                                     common(h)))
            tt = [C.totals(r) for r in recs]
            per[h, t] = np.array([x["problems"] for x in tt], dtype=float)
            points[h, t].append((per[h, t].mean(), np.mean([x["handovers"] for x in tt])))
        best = min(per, key=lambda k: (per[k][SELECT].sum(), k[1]))
        h0 = min(H_EFF, key=lambda h: per[h, D.TTT][SELECT].sum())
        diffs.append(per[best][SCORE].mean() - per[h0, D.TTT][SCORE].mean())
        rows.append({"net": net, "chosen_h": best[0], "chosen_ttt": best[1], "ttt0_h": h0,
                     "tuned": float(per[best][SCORE].mean()), "ttt0": float(per[h0, D.TTT][SCORE].mean())})
    return {"per_network": rows, "tuned_minus_ttt0_per_run": C.mean_ci(diffs),
            "points": [{"h_eff": h, "ttt_steps": t, "problems_per_run": float(np.mean([p[0] for p in v])),
                        "handovers_per_run": float(np.mean([p[1] for p in v]))} for (h, t), v in points.items()]}


def main():
    p = argparse.ArgumentParser()
    D.add_arguments(p)
    p.add_argument("--sign", choices=["load", "flow", "pa"], default="load",
                   help="direction s_ij of the directed screen")
    p.add_argument("--ttt", action="store_true", help="also sweep the common setting over TTT 1 and 2 steps")
    args = p.parse_args()
    D.setup(args.model, early_window_s=args.early_window)
    runs = sweep_runs()
    report = {"model": args.model, "calibration": calibration(), "sweep": sweep_table(runs),
              "headroom": headroom(runs), "directed": {"sign": args.sign, **directed(runs, args.sign)},
              "asymmetry_w0": asymmetry({net: runs[net][W0] for net in D.TEST_NETS})}
    if args.ttt:
        report["ttt"] = ttt_sweep(runs)
    with open(D.RESULTS / ("screen_pa.json" if args.sign == "pa" else "screen.json"), "w") as fh:
        json.dump(report, fh, indent=1, default=float)
    print(json.dumps({k: v for k, v in report.items() if k != "asymmetry_w0"}, indent=1, default=float))
    a = report["asymmetry_w0"]
    print({k: v for k, v in a.items() if k != "too_late_each_way"}, "too-late pairs:", len(a["too_late_each_way"]))


if __name__ == "__main__":
    main()
