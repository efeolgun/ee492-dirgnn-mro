"""Sparse and worst edges, network-paired, between two closed loops' kpi.json (run register R52, proposal criterion 3).

Run from the repository root after kpi.py on both runs (same model, graph, features and networks; --flat-front on
the run):
    uv run python experiments/dirgnn/kpi.py --model dirgnn_pc --graph full --features rsrq --flat-front \\
        --run nets110-129_directed_iid_greedy_delta1_pair_lam1
    uv run python experiments/dirgnn/sparse_edges.py --model dirgnn_pc --graph full --features rsrq \\
        --run nets110-129_directed_iid_greedy_delta1_pair_lam1 --rival nets110-129_no_mp_iid_greedy_delta1_pair_lam1
Per network: problems per run on its fixed set of sparse edges (kpi.py), and on the worst edge, for the run's
Dir-GNN, the rival run's Dir-GNN (e.g. the MLP) and the common setting. Reports run minus rival and run minus common:
mean, 95 % t interval and exact sign test over the networks. Primary measure (R52 amendment, equal handovers): per
network, a Dir-GNN's sparse-edge problems minus the flat front's at the same handovers per run (linear interpolation
between the two flat points around it, nearest end outside the front, as front.py), then run minus rival of that
distance. Writes sparse_vs_<rival>.json in the run's folder.
"""
import argparse
import json

import numpy as np
from scipy import stats

import data as D
from data import C
from front import FRONT_HYS

MEASURES = ("sparse_edge_per_run", "worst_edge_per_run")


def per_network(kpi, method):
    return {int(n): v for n, v in kpi["per_method"][method]["per_network"].items()}


def paired(a, b):
    nets = sorted(set(a) & set(b))
    d = [a[n] - b[n] for n in nets]
    nonzero = [x for x in d if x != 0]
    sign = stats.binomtest(sum(x < 0 for x in nonzero), len(nonzero)).pvalue if nonzero else 1.0
    return {"networks": len(nets), "mean_ci": list(C.mean_ci(d)), "sign_p": float(sign),
            "negative_zero_positive": [sum(x < 0 for x in d), sum(x == 0 for x in d), sum(x > 0 for x in d)]}


def front_distance(dirgnn, flat, score=lambda v: v["sparse_edge_per_run"]):
    """Network -> the score (default sparse-edge problems) minus the flat front's at the same handovers per run."""
    out = {}
    for net, v in dirgnn.items():
        ho = np.array([flat[h][net]["handovers_per_run"] for h in FRONT_HYS])
        sp = np.array([score(flat[h][net]) for h in FRONT_HYS])
        order = np.argsort(ho)
        out[net] = score(v) - float(np.interp(v["handovers_per_run"], ho[order], sp[order]))
    return out


def main():
    p = argparse.ArgumentParser()
    D.add_arguments(p)
    p.add_argument("--run", required=True, help="folder name under closed_loop/ (the Dir-GNN to test)")
    p.add_argument("--rival", required=True, help="folder name under closed_loop/ (its Dir-GNN is the rival)")
    args = p.parse_args()
    D.setup(args.model, args.graph, args.features)
    run, rival = D.RESULTS / "closed_loop" / args.run, D.RESULTS / "closed_loop" / args.rival
    kpi_run, kpi_rival = (json.loads((f / "kpi.json").read_text()) for f in (run, rival))
    mine, theirs = per_network(kpi_run, "dirgnn"), per_network(kpi_rival, "dirgnn")
    common = per_network(kpi_run, "common")
    zero_run, zero_rival = per_network(kpi_run, "zero"), per_network(kpi_rival, "zero")
    same = zero_run == zero_rival  # same networks and test traffic: the zero setting must match exactly
    out = {"run": args.run, "rival": args.rival, "zero_setting_identical": same}
    for m in MEASURES:
        a, b, c = ({n: v[m] for n, v in x.items()} for x in (mine, theirs, common))
        out[m] = {"run": sum(a.values()) / len(a),
                  "rival": sum(b.values()) / len(b),
                  "common": sum(c.values()) / len(c),
                  "run_minus_rival": paired(a, b),
                  "run_minus_common": paired(a, c)}
    flat = {h: per_network(kpi_run, f"flat_{h}") for h in FRONT_HYS}
    d_run, d_rival = front_distance(mine, flat), front_distance(theirs, flat)
    out["equal_handovers"] = {"run_minus_front": paired(d_run, dict.fromkeys(d_run, 0.0)),
                              "rival_minus_front": paired(d_rival, dict.fromkeys(d_rival, 0.0)),
                              "run_minus_rival": paired(d_run, d_rival)}
    (run / f"sparse_vs_{args.rival}.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
