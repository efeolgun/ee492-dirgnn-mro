"""The positive control with A3 on SINR as a flat rival of the RSRP Dir-GNN loop (run register R102).

Run from the repository root:  uv run python experiments/dirgnn/sinr_rival.py
TS 38.331 lets A3 trigger on the SINR, which sees the planted interference that RSRP does not. On the confirmation
networks 110-129 and the loop's 10 test runs per network:
  P1  the stored RSRP Dir-GNN pair loop minus the SINR model's flat front at the loop's handovers (front.py's front:
      one hysteresis, CIO 0, Hys_eff 0..6 dB in 0.5 dB steps; linear interpolation, nearest end outside its range);
  S1  the loop minus the SINR model's common_fine (tuned on the training networks as in loop.py), problems and
      handovers, paired per network;
  S2  the SINR flat front minus the RSRP flat front at the loop's handovers, per network (= the loop's distance
      to the RSRP front minus P1); the mean over the RSRP flat points inside the SINR front's range is descriptive.
The recomputed RSRP front must reproduce the stored front_dirgnn.json of the loop on every network and point.
Writes experiments/results/dirgnn_pc_sinr/sinr_rival.json.
"""
import json

import numpy as np
import pandas as pd
from scipy.stats import ttest_1samp

import data as D
from data import C
from front import FRONT_HYS, flat_front, own_front_distance

NETS = list(range(110, 130))
RUN = (D.ROOT / "experiments" / "results" / "dirgnn_pc" / "graph_full" / "features_rsrq" / "closed_loop"
       / "nets110-129_directed_iid_greedy_delta1_pair_lam1")
LOOP = RUN / "test_runs.csv"


def check_rsrp_front(rsrp, rsrp_dist, outside):
    """Stop unless the recomputed RSRP front equals the loop's stored front (per-network distance and every point)."""
    with open(RUN / "front_dirgnn.json") as fh:
        stored = json.load(fh)
    assert stored["nets"] == NETS and stored["outside_front"] == outside
    assert np.allclose(stored["minus_own_front_per_net"], rsrp_dist, rtol=0, atol=1e-9), "RSRP front distance differs"
    for point in stored["front"]:
        h = point["hys_eff_db"]
        assert abs(point["problems_per_run"] - float(np.mean(rsrp[h, "problems"]))) < 1e-9, f"problems differ at {h}"
        assert abs(point["handovers_per_run"] - float(np.mean(rsrp[h, "handovers"]))) < 1e-9, f"handovers differ at {h}"



def front_points(flat_by_h, k):
    return (np.array([flat_by_h[h, "handovers"][k] for h in FRONT_HYS]),
            np.array([flat_by_h[h, "problems"][k] for h in FRONT_HYS]))


def main():
    test = pd.read_csv(LOOP)
    loop = test[test.method == "dirgnn"].groupby("net")[["problems", "handovers"]].mean().loc[NETS]

    D.setup("dirgnn_pc")
    rsrp = flat_front(NETS)

    import loop as L  # after setup: loop.py reads the configured model
    D.setup("dirgnn_pc_sinr")
    sinr = flat_front(NETS)
    f_star, fine_rates = L.tuned_fine()
    fine = []
    for net in NETS:
        recs = C.runs(C.jobs_for(D.ENV, net, C.test_traffic(net), f_star, D.TTT, np.zeros((D.N, D.N))))
        fine.append([np.mean([C.totals(r)[k] for r in recs]) for k in ("problems", "handovers")])
    fine = np.array(fine)

    p1, outside = own_front_distance(sinr, loop.problems.to_numpy(), loop.handovers.to_numpy())
    rsrp_dist, rsrp_outside = own_front_distance(rsrp, loop.problems.to_numpy(), loop.handovers.to_numpy())
    check_rsrp_front(rsrp, rsrp_dist, rsrp_outside)
    s2_at_loop = np.asarray(rsrp_dist) - np.asarray(p1)  # (loop - rsrp front) - (loop - sinr front)
    s2, s2_outside = [], 0
    for k in range(len(NETS)):
        ho_r, pr_r = front_points(rsrp, k)
        ho_s, pr_s = front_points(sinr, k)
        order = np.argsort(ho_s)
        inside = (ho_r >= ho_s.min()) & (ho_r <= ho_s.max())
        s2_outside += int((~inside).sum())
        s2.append(float(np.mean(np.interp(ho_r[inside], ho_s[order], pr_s[order]) - pr_r[inside]))
                  if inside.any() else None)
    s2_valid = [x for x in s2 if x is not None]
    out = {
        "nets": NETS,
        "P1_loop_minus_sinr_front": C.mean_ci(p1), "P1_per_net": [float(x) for x in p1], "P1_outside_front": outside,
        "P1_one_sided_p": float(ttest_1samp(p1, 0, alternative="less").pvalue),
        "P1_sd": float(np.std(p1, ddof=1)),
        "sinr_common_fine_hys": f_star, "sinr_fine_rates": {str(h): r for h, r in fine_rates.items()},
        "S1_loop_minus_sinr_fine_problems": C.mean_ci(loop.problems.to_numpy() - fine[:, 0]),
        "S1_loop_minus_sinr_fine_handovers": C.mean_ci(loop.handovers.to_numpy() - fine[:, 1]),
        "S1_loop_mean": loop[["problems", "handovers"]].mean().to_dict(),
        "S1_sinr_fine_mean": {"problems": float(fine[:, 0].mean()), "handovers": float(fine[:, 1].mean())},
        "S2_sinr_minus_rsrp_front_at_loop_handovers": C.mean_ci(s2_at_loop),
        "S2_at_loop_per_net": [float(x) for x in s2_at_loop],
        "S2_descriptive_mean_over_rsrp_points": C.mean_ci(s2_valid), "S2_descriptive_per_net": s2,
        "S2_descriptive_points_outside": s2_outside,
        "sinr_front_handover_range": [float(min(sinr[h, "handovers"].min() for h in FRONT_HYS)),
                                      float(max(sinr[h, "handovers"].max() for h in FRONT_HYS))],
        "sinr_common_fine_on_grid_end": bool(f_star in (min(L.FINE_HYS), max(L.FINE_HYS))),
        "front_hys": FRONT_HYS,
        "rsrp_front": {str(h): {k: [float(v) for v in rsrp[h, k]] for k in ("problems", "handovers")} for h in FRONT_HYS},
        "sinr_front": {str(h): {k: [float(v) for v in sinr[h, k]] for k in ("problems", "handovers")} for h in FRONT_HYS},
    }
    folder = D.ROOT / "experiments" / "results" / "dirgnn_pc_sinr"
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / "sinr_rival.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps({k: v for k, v in out.items() if not k.endswith(("_front", "per_net", "rates"))}, indent=1))


if __name__ == "__main__":
    main()
