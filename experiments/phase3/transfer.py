"""Step 7 of the revised plan: transfer from the 13-cell layout to the 7-cell layout.

The medium layout (mobile-medium-central-v0) has 7 cells, 15 users and sites
67 to 74 m apart, against 13 cells, 30 users and 27 to 70 m in the large one, so
the test mixes a new topology with a new density and cell size. Everything is
per user-minute, and the edge counts and speed mix of both layouts are printed
next to the result.

For the medium test networks 300-309 this script runs the same steps as for
the large layout, with nothing trained or tuned on the large layout reused
except the estimators:
  1. network-tuned common setting (experiments/phase3/baseline.py search);
  2. the ceiling (experiments/phase3/headroom.py direction loop) and its test;
  3. the offline scores of the estimators trained on the large layout
     (experiments/phase3/offline.py), on observation sets of the medium networks.
The closed loop on the medium layout is then
    uv run python experiments/phase3/closedloop.py --env medium --methods ...

Run from the repository root:  uv run python experiments/phase3/transfer.py
"""
import json
import pathlib
import sys

import numpy as np
import pandas as pd
import torch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import baseline as B  # noqa: E402
import closedloop as CL  # noqa: E402
import common as C  # noqa: E402
import headroom as H  # noqa: E402
import offline as O  # noqa: E402

OUT = C.ROOT / "experiments" / "results" / "phase3" / "transfer"


def layout_facts(env, nets, best):
    """Edges in scope, attempts per edge and speed mix of a layout at its tuned settings (training runs)."""
    rows = []
    for net in nets:
        hys, ttt = O.setting_for(net, best, env)
        n = C.CELLS[env]
        recs = C.runs(C.jobs_for(env, net, C.train_traffic(net), hys, ttt, np.zeros((n, n))))
        p = C.pooled(recs)
        att = p["handovers"] + p["too_late"]
        rows.append({"env": env, "net": net, "cells": n, "users": recs[0]["users"],
                     "vehicle_share": np.mean([r["vehicle_users"] / r["users"] for r in recs]),
                     "edges_with_attempts": int((att > 0).sum()),
                     "attempts_per_edge_per_run": float(att[att > 0].mean() / len(recs)),
                     "problem_rate_common": C.problem_rate(recs)})
    return pd.DataFrame(rows)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    logf = open(OUT / "log.txt", "w")

    def log(msg):
        print(msg, flush=True)
        logf.write(msg + "\n")
        logf.flush()

    best_path = C.ROOT / "experiments" / "results" / "phase3" / "baseline" / "best.json"
    best = json.load(open(best_path))
    grid, tuned = [], {}
    for net in C.MEDIUM_NETS:
        r, b = B.search(C.MEDIUM, net, C.train_traffic(net))
        grid += r
        tuned[str(net)] = {"hys_eff_db": b[0], "ttt_steps": b[1]}
        log(f"medium network {net}: best Hys_eff {b[0]} dB, TTT {b[1] * 200} ms")
    pd.DataFrame(grid).to_csv(OUT / "grid_medium_networks.csv", index=False)
    best["medium_network_tuned"] = tuned
    json.dump(best, open(best_path, "w"), indent=1)

    rows, finals = [], {}
    for net in C.MEDIUM_NETS:
        hys, ttt = tuned[str(net)]["hys_eff_db"], tuned[str(net)]["ttt_steps"]
        cio, _ = H.direction_loop(C.MEDIUM, net, hys, ttt, C.train_traffic(net), log=log)
        finals[str(net)] = cio
        n = C.CELLS[C.MEDIUM]
        common = C.runs(C.jobs_for(C.MEDIUM, net, C.test_traffic(net), hys, ttt, np.zeros((n, n))))
        edge = C.runs(C.jobs_for(C.MEDIUM, net, C.test_traffic(net), hys, ttt, cio))
        rows += H.test_rows(net, "common", common) + H.test_rows(net, "per_edge", edge)
    np.savez(OUT / "final_cio.npz", **finals)
    test = pd.DataFrame(rows)
    test.to_csv(OUT / "ceiling_test_runs.csv", index=False)
    g = H.gate(test)
    json.dump(g, open(OUT / "ceiling.json", "w"), indent=1)
    log(f"medium ceiling: {json.dumps(g)}")

    facts = pd.concat([layout_facts(C.LARGE, C.TEST_NETS, best), layout_facts(C.MEDIUM, C.MEDIUM_NETS, best)])
    facts.to_csv(OUT / "layout_facts.csv", index=False)
    log(facts.groupby("env").mean(numeric_only=True).round(3).to_string())

    strength = json.load(open(O.OUT / "meta.json"))["eb_strength"]
    models = {k: CL.load_models(k) for k in O.MODEL_KINDS}
    torch.set_num_threads(4)
    test_s, meta = O.build(C.MEDIUM, C.MEDIUM_NETS, best)
    overall, by_r = O.evaluate(test_s, meta, strength, models)
    overall.to_csv(OUT / "offline_scores.csv", index=False)
    by_r.to_csv(OUT / "offline_scores_by_radius.csv", index=False)
    log(overall.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
