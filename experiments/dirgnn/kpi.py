"""Side KPIs of a finished closed loop (loop.py): serving SINR, handovers and the direction of the final offsets.

Run from the repository root, after loop.py with the same arguments:
    uv run python experiments/dirgnn/kpi.py --model dirgnn --graph attempts --run directed_iid_greedy_delta1_lam1
Re-simulates the zero, common, common_graph and dirgnn settings on the test traffic (the runs loop.py scored) and
reports per method: the mean serving SINR over user-steps, its 5th percentile, the share of user-steps below Qout
(-8 dB, time in outage), the mean spectral efficiency as the Shannon bound log2(1 + SINR) in bit/s/Hz, with no MCS cap
or overhead, over all user-steps including outage (proposal objective 5,
run register R101; also per network as radio_per_network), handovers per run, and [added 05.12.2026, the author: more measures than problems and handovers]
  not_best_share       share of user-steps not served by the strongest cell (filtered RSRP, no offsets);
  sinr_gap_db          mean of (best cell's SINR - serving SINR) over user-steps;
  sinr_before_ho_db    mean and 5th percentile of the serving SINR on the step before each handover;
  load_jain            Jain's index of the cells' served user-steps per run (1 = even), averaged over runs;
  rejections_per_run   handovers refused by admission control (and rejection_rlf_per_run, the RLFs they cause);
TR 36.839 (section 5.4.2) measures [added 05.12.2026, outside review]:
  hof_per_attempt      handover failures (state 2 and 3) per attempt (handovers + state-2 failures);
  rlf_per_ue_s         radio link failures per user and second (all types; rejection RLFs apart);
  ping_pong_per_ho     ping-pongs per successful handover;
  time_of_stay_s       mean time in the target cell after a handover (until the next handover, RLF or departure);
per edge, pooled over a network's test runs:
  worst_edge_per_run   problems of the network's worst directed edge, per run;
  sparse_edge_per_run  problems on the network's sparse edges, per run: the edges with fewer than SPARSE attempts
                       over its test runs under the zero setting, one fixed set for every method [run register R52
                       amendment, 07.12.2026: before, each method's own attempts, so a method changed the set];
(both also per network, with handovers per run, for network-paired comparisons: sparse_edges.py), and per network
per run [run register R54]: problems, rlf_outside_ho (link failures outside a handover, rejection RLFs apart), hof
(state 2 and 3) and ping_pong, for scores.py.
--flat-front adds the flat front of front.py (one hysteresis for every pair, CIO 0, Hys_eff 0..6 dB) as methods
flat_<h>, for the equal-handover comparison of sparse_edges.py.
Direction of the final Dir-GNN offsets: per pair of the graph with both directions, how often W_ij != W_ji and the
mean |W_ij - W_ji|. Writes kpi.json next to the loop's summary.json.
"""
import argparse
import json
from multiprocessing import Pool

import numpy as np

import data as D
from data import C
from front import FRONT_HYS
from mro.cio_update import edge_counts
from mro.simulator import simulate

SPARSE = 10  # attempts over a network's 10 test runs [my choice: one per run]


def spectral_efficiency(sinr_db):
    """Shannon spectral efficiency log2(1 + SINR) in bit/s/Hz of each SINR value (proposal Phase 4)."""
    return np.log2(1.0 + 10.0 ** (np.asarray(sinr_db) / 10.0))


def settings(summary, finals, flat_front):
    """Method -> (CIO matrix, hysteresis in dB)."""
    g = np.array(finals["edges"])
    out = {"zero": np.zeros((D.N, D.N)), "common": np.full((D.N, D.N), float(summary["tuned_common_db"])),
           "common_graph": D.on_graph(g, float(summary["tuned_common_graph_db"])),
           "dirgnn": D.on_graph(g, np.array(finals["dirgnn_offsets"]))}
    out = {label: (cio, D.HYS_DB) for label, cio in out.items()}
    if flat_front:
        out |= {f"flat_{h}": (np.zeros((D.N, D.N)), h) for h in FRONT_HYS}
    return out


def radio_kpis(job):
    """Per-user-step and per-run measures of one test run; job = (method, net, traffic, cio, hysteresis)."""
    label, net, t, cio, hys = job
    res = simulate(C.LARGE, t, C.STEPS, cio_db=cio, hys_db=hys, ttt_steps=D.TTT, channel=C.CHANNEL, rlf=C.RLF,
                   execution=C.EXECUTION, network_seed=net)
    steps = res.user_steps
    sinr = {(u["ue_id"], u["step"]): u["serving_sinr_db"] for u in steps}
    before = [sinr[e["ue_id"], e["step"] - 1] for e in res.events if (e["ue_id"], e["step"] - 1) in sinr]
    served = np.bincount([u["serving_bs"] for u in steps], minlength=res.num_stations).astype(float)
    rec = C.record(C.LARGE, net, t, hys, D.TTT, cio, res)
    counts = edge_counts(res.num_stations, res.events, res.failures, C.PING_PONG_STEPS)
    problems = sum(counts[k] for k in ("too_late", "too_early", "wrong_cell", "ping_pong"))
    return {"label": label, "net": net, "sinr": np.array([u["serving_sinr_db"] for u in steps]),
            "hof": rec["hof_state2"] + rec["hof_state3"], "attempts": len(res.events) + rec["hof_state2"],
            "rlf": sum(f["type"] != "rejection" for f in res.failures), "rejection_rlf": rec["rejection_rlf"],
            "rlf_outside_ho": sum(f["type"] != "rejection" and not f.get("during_handover", False)
                                  for f in res.failures), "problems": C.totals(rec)["problems"],
            "user_s": len(steps) * C.STEP_S, "ping_pong": int(counts["ping_pong"].sum()),
            "stay_steps": float(rec["stay_steps"].sum()), "edge_problems": problems,
            "edge_attempts": counts["handovers"] + counts["too_late"],
            "not_best": np.array([u["serving_bs"] != u["measured_best_bs"] for u in steps]),
            "gap": np.array([u["best_sinr_db"] - u["serving_sinr_db"] for u in steps]),
            "before_ho": np.array(before), "handovers": len(res.events), "rejections": len(res.rejections),
            "jain": served.sum() ** 2 / (len(served) * (served ** 2).sum())}


def sparse_sets(results):
    """Network -> boolean matrix of its sparse edges, from the zero setting's attempts over its test runs."""
    zero = [r for r in results if r["label"] == "zero"]
    return {net: sum(r["edge_attempts"] for r in zero if r["net"] == net) < SPARSE
            for net in dict.fromkeys(r["net"] for r in zero)}


def tr36839_measures(rs, sparse):
    ho = sum(r["handovers"] for r in rs)
    out = {"hof_per_attempt": sum(r["hof"] for r in rs) / max(sum(r["attempts"] for r in rs), 1),
           "rlf_per_ue_s": sum(r["rlf"] for r in rs) / sum(r["user_s"] for r in rs),
           "ping_pong_per_ho": sum(r["ping_pong"] for r in rs) / max(ho, 1),
           "time_of_stay_s": sum(r["stay_steps"] for r in rs) * C.STEP_S / max(ho, 1)}
    per_network = {}
    for net in dict.fromkeys(r["net"] for r in rs):
        mine = [r for r in rs if r["net"] == net]
        problems = sum(r["edge_problems"] for r in mine)
        per_network[str(net)] = {"worst_edge_per_run": float(problems.max() / len(mine)),
                                 "sparse_edge_per_run": float(problems[sparse[net]].sum() / len(mine)),
                                 "handovers_per_run": float(np.mean([r["handovers"] for r in mine])),
                                 **{f"{k}_per_run": float(np.mean([r[k] for r in mine]))
                                    for k in ("problems", "rlf_outside_ho", "hof", "ping_pong")}}
    return {**out, **{k: float(np.mean([v[k] for v in per_network.values()]))
                      for k in ("worst_edge_per_run", "sparse_edge_per_run")}, "per_network": per_network}


def direction(finals):
    w = {tuple(e): v for e, v in zip(np.array(finals["edges"]).T.tolist(), finals["dirgnn_offsets"])}
    pairs = [(w[(i, j)], w[(j, i)]) for (i, j) in w if i < j and (j, i) in w]
    d = np.array([abs(a - b) for a, b in pairs])
    return {"pairs_both_ways": len(pairs), "pairs_different": int((d > 0).sum()),
            "mean_abs_difference_db": float(d.mean()) if len(d) else None}


def main():
    p = argparse.ArgumentParser()
    D.add_arguments(p)
    p.add_argument("--run", required=True, help="folder name under closed_loop/")
    p.add_argument("--flat-front", action="store_true", help="add the flat front (methods flat_<h>)")
    args = p.parse_args()
    D.setup(args.model, args.graph, args.features, early_window_s=args.early_window)
    folder = D.RESULTS / "closed_loop" / args.run
    saved = json.load(open(folder / "summary.json"))
    summary, finals = saved["summary"], saved["finals"]
    jobs = [(label, int(net), t, cio, hys) for net, fin in finals.items()
            for label, (cio, hys) in settings(summary, fin, args.flat_front).items() for t in C.test_traffic(int(net))]
    with Pool() as pool:
        results = pool.map(radio_kpis, jobs)
    sparse = sparse_sets(results)
    out = {"per_method": {}, "direction": {net: direction(fin) for net, fin in finals.items()}}
    for label in dict.fromkeys(j[0] for j in jobs):
        rs = [r for r in results if r["label"] == label]
        s, before = np.concatenate([r["sinr"] for r in rs]), np.concatenate([r["before_ho"] for r in rs])
        radio = {}
        for net in dict.fromkeys(r["net"] for r in rs):
            sn = np.concatenate([r["sinr"] for r in rs if r["net"] == net])
            radio[str(net)] = {"mean_sinr_db": float(sn.mean()), "below_qout_share": float((sn < C.RLF.q_out_db).mean()),
                               "spectral_efficiency_bps_hz": float(spectral_efficiency(sn).mean())}
        out["per_method"][label] = {
            "mean_sinr_db": float(s.mean()), "p5_sinr_db": float(np.percentile(s, 5)),
            "spectral_efficiency_bps_hz": float(spectral_efficiency(s).mean()), "radio_per_network": radio,
            "below_qout_share": float((s < C.RLF.q_out_db).mean()),
            "handovers_per_run": float(np.mean([r["handovers"] for r in rs])),
            "not_best_share": float(np.concatenate([r["not_best"] for r in rs]).mean()),
            "sinr_gap_db": float(np.concatenate([r["gap"] for r in rs]).mean()),
            "sinr_before_ho_db": [float(before.mean()), float(np.percentile(before, 5))] if len(before) else None,
            "load_jain": float(np.mean([r["jain"] for r in rs])),
            "rejections_per_run": float(np.mean([r["rejections"] for r in rs])),
            "rejection_rlf_per_run": float(np.mean([r["rejection_rlf"] for r in rs])),
            **tr36839_measures(rs, sparse)}
    d = out["direction"].values()
    out["direction_total"] = {"pairs_both_ways": sum(x["pairs_both_ways"] for x in d),
                              "pairs_different": sum(x["pairs_different"] for x in d)}
    with open(folder / "kpi.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "direction"}, indent=1))


if __name__ == "__main__":
    main()
