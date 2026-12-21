"""Observability of a HetNet-like power-imbalance model (run register R98, review W7 and W10).

Run from the repository root, after screen.py of the same model:
    uv run python experiments/dirgnn/het_observability.py --model dirgnn_umi_meas_het16
At zero offsets (Hys 3 dB, TTT 0, test networks 100-109, test traffic: the screen's cached runs) it splits the per-edge
counts into the edges that touch a weak cell (power_boost_db < 0 in mro.simulator.power_plan_db) and the rest:
handovers, each problem type, and their shares. It also gives the share of user-steps served by weak cells and, with
load coupling, the mean load rho of weak and other cells (mro/simulator.py: a cell's demand is the sum over its users of
load_demand / log2(1 + SINR), rho = min(1, demand)). Writes experiments/results/<model>/het_observability.json.
"""
import argparse
import json

import numpy as np

import data as D
from data import C
from mro.simulator import power_plan_db

TYPES = ("handovers", "too_late", "too_early", "wrong_cell", "ping_pong")


def main():
    p = argparse.ArgumentParser()
    D.add_arguments(p)
    args = p.parse_args()
    D.setup(args.model)
    nets, weak_share, steps_share, load_weak, load_other = {}, {k: [] for k in TYPES}, [], [], []
    for net in D.TEST_NETS:
        weak = power_plan_db(C.CHANNEL, D.N, net) < 0
        recs = C.runs(C.jobs_for(C.LARGE, net, C.test_traffic(net), D.HYS_DB, D.TTT, np.zeros((D.N, D.N))))
        touch = weak[:, None] | weak[None, :]
        row = {"weak_cells": np.flatnonzero(weak).tolist()}
        for k in TYPES:
            total = sum(int(r["counts"][k].sum()) for r in recs)
            on_weak = sum(int(r["counts"][k][touch].sum()) for r in recs)
            row[k] = {"weak_edges_per_run": on_weak / len(recs), "other_edges_per_run": (total - on_weak) / len(recs),
                      "weak_share": on_weak / total if total else None}
            if total:
                weak_share[k].append(on_weak / total)
        served = np.sum([r["load_user_steps"] for r in recs], axis=0)
        row["user_steps_served_by_weak_share"] = float(served[weak].sum() / served.sum())
        steps_share.append(row["user_steps_served_by_weak_share"])
        if recs[0]["cell_load"] is not None:
            rho = np.mean([r["cell_load"] for r in recs], axis=0)
            row["mean_load_weak"], row["mean_load_other"] = float(rho[weak].mean()), float(rho[~weak].mean())
            load_weak.append(row["mean_load_weak"])
            load_other.append(row["mean_load_other"])
        nets[str(net)] = row
    out = {"model": args.model, "setting": "zero offsets, Hys 3 dB, TTT 0, test traffic",
           "weak_share_mean_over_nets": {k: float(np.mean(v)) if v else None for k, v in weak_share.items()},
           "user_steps_served_by_weak_share_mean": float(np.mean(steps_share)),
           "mean_load_weak": float(np.mean(load_weak)) if load_weak else None,
           "mean_load_other": float(np.mean(load_other)) if load_other else None, "per_network": nets}
    with open(D.RESULTS / "het_observability.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "per_network"}, indent=1))


if __name__ == "__main__":
    main()
