"""Frozen learned offsets on traffic seeds that no defs-v2 run has drawn and that never chose or tuned anything (run
register R93, backlog B26; the 7 Dec defs-v1 re-analysis used the same seeds as test traffic only, ledger L52).

Run from the repository root after loop.py and front.py:
    uv run python experiments/dirgnn/fresh_traffic.py --model dirgnn_pc --graph full --features rsrq \
        --run directed_iid_greedy_delta1_pair_lam1 [--nets 110 ... 129]
Reads the loop's final offsets (summary.json "finals", no update and no re-tuning) and its tuned common_fine
hysteresis (chosen on the training networks), and runs on traffic net*100 + 60..79 of each test network:
the learned offsets (Hys 3 dB, CIO = offsets, as loop.py tests them), the flat front (front.FRONT_HYS, CIO 0) and so
common_fine (a point of that grid). Same networks, new traffic: not new networks.
Per network (mean over its 20 runs): problems minus the network's own flat front at the same handovers
(front.own_front_distance) and problems minus common_fine; over the networks a 95 % t interval (stats.paired_test).
Writes fresh_traffic_dirgnn.json next to the loop's test_runs.csv.
"""
import argparse
import hashlib
import json

import numpy as np

import data as D
from data import C
from front import FRONT_HYS, own_front_distance, per_network
from loop import MAX_ITERATIONS, gate_traffic
from stats import paired_test

FRESH = range(60, 80)


def fresh_traffic(net):
    return [net * 100 + k for k in FRESH]


def check_unused(net):
    """The fresh seeds are none of the seeds the loop, the screen or the training scripts draw for this network."""
    used = (set(C.train_traffic(net)) | set(C.test_traffic(net)) | set(C.obs_traffic(net)) | set(gate_traffic(net))
            | {net * 100 + 85 + t for t in range(MAX_ITERATIONS)})
    assert not used & set(fresh_traffic(net)), "fresh traffic overlaps a used seed"


def offsets_matrix(final, n):
    w = np.zeros((n, n))
    src, dst = final["edges"]
    w[src, dst] = final["dirgnn_offsets"]
    return w


def main():
    p = argparse.ArgumentParser()
    D.add_arguments(p)
    p.add_argument("--run", required=True, help="folder name under closed_loop/")
    p.add_argument("--nets", type=int, nargs="*", help="the run's networks (default: the loop's own)")
    args = p.parse_args()
    D.setup(args.model, args.graph, args.features, early_window_s=args.early_window)
    folder = D.RESULTS / "closed_loop" / args.run
    stored = json.loads((folder / "summary.json").read_text())
    nets = args.nets or stored["summary"]["args"]["nets"]
    f_star = stored["summary"]["tuned_fine_hys_db"]
    assert f_star in FRONT_HYS, "common_fine must be a point of the flat front"
    for net in nets:
        check_unused(net)
    finals = {net: offsets_matrix(stored["finals"][str(net)], D.N) for net in nets}
    learned = [C.runs(C.jobs_for(D.ENV, net, fresh_traffic(net), D.HYS_DB, D.TTT, finals[net])) for net in nets]
    flat = {h: [C.runs(C.jobs_for(D.ENV, net, fresh_traffic(net), h, D.TTT, np.zeros((D.N, D.N)))) for net in nets]
            for h in FRONT_HYS}
    flat_by_h = {(h, key): per_network(flat[h], key) for h in FRONT_HYS for key in ("problems", "handovers")}
    problems, handovers = per_network(learned, "problems"), per_network(learned, "handovers")
    distance, outside = own_front_distance(flat_by_h, problems, handovers)
    fine = flat_by_h[f_star, "problems"]
    out = {"run": args.run, "model": args.model, "nets": nets, "fresh_traffic": f"net*100 + {FRESH.start}..{FRESH.stop - 1}",
           "finals_sha256": hashlib.sha256(json.dumps(stored["finals"], sort_keys=True).encode()).hexdigest(),
           "tuned_fine_hys_db": f_star, "dirgnn_problems_per_run": float(problems.mean()),
           "dirgnn_handovers_per_run": float(handovers.mean()), "common_fine_problems_per_run": float(fine.mean()),
           "common_fine_handovers_per_run": float(flat_by_h[f_star, "handovers"].mean()),
           "minus_own_front": paired_test(distance), "minus_own_front_per_net": [float(v) for v in distance],
           "outside_front": outside, "minus_common_fine": paired_test(problems - fine),
           "minus_common_fine_per_net": [float(v) for v in problems - fine],
           "flat_front": {str(h): [float(flat_by_h[h, "problems"].mean()), float(flat_by_h[h, "handovers"].mean())]
                          for h in FRONT_HYS}}
    with open(folder / "fresh_traffic_dirgnn.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps({k: out[k] for k in ("run", "minus_own_front", "outside_front", "minus_common_fine")}, indent=1))


if __name__ == "__main__":
    main()
