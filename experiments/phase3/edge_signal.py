"""Why the headroom test says no-go: how many edges carry a per-edge signal at the tuned common setting?

For each test network at its network-tuned common setting, the 30 runs of the
headroom test (20 training + 10 test traffic runs, CIO = 0) are pooled. For
every directed edge with at least N_MIN late or early events, the lateness
balance d = (L - E) / A is computed with a 95% bootstrap interval over the runs
(2000 resamples of whole runs). An edge has a per-edge signal if the interval
excludes the dead band [-tau, tau].

The same test against the balance of the edge's row (the serving cell's edges
pooled) says whether the edge differs from its neighbours, which is what a
per-edge CIO can use; a common offset already handles the shared part.

It also reports the network-wide balance (all edges pooled): a common setting
that is well tuned should have it near 0, and a per-edge rule can only gain
where edges differ from that network-wide balance.

Run from the repository root:  uv run python experiments/phase3/edge_signal.py
"""
import argparse
import json
import pathlib
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as C  # noqa: E402
from headroom import N_MIN  # noqa: E402
from mro.cio_update import TAU, late_early_counts  # noqa: E402

OUT = None  # C.RESULTS / "edge_signal", set in main after --model
BOOT = 2000


def main():
    global OUT
    parser = argparse.ArgumentParser()
    C.add_model_argument(parser)
    C.use_model(parser.parse_args().model)
    OUT = C.RESULTS / "edge_signal"
    OUT.mkdir(parents=True, exist_ok=True)
    best = json.load(open(C.RESULTS / "baseline" / "best.json"))
    rows, nets = [], []
    for net in C.TEST_NETS:
        b = best["network_tuned"][str(net)]
        recs = C.runs(C.jobs_for(C.LARGE, net, C.train_traffic(net) + C.test_traffic(net), b["hys_eff_db"],
                                 b["ttt_steps"], np.zeros((13, 13))))
        per = [late_early_counts(r["counts"]) for r in recs]
        L = np.stack([p[0] for p in per]); E = np.stack([p[1] for p in per])
        A = np.stack([p[2] for p in per]); V = np.stack([p[3] for p in per])
        tot_ev = V.sum(0)
        d = (L.sum(0) - E.sum(0)) / np.maximum(A.sum(0), 1)
        rng = np.random.default_rng(net)
        idx = rng.integers(0, len(recs), size=(BOOT, len(recs)))
        bl, be, ba = L[idx].sum(1), E[idx].sum(1), A[idx].sum(1)
        boot = (bl - be) / np.maximum(ba, 1)
        lo, hi = np.percentile(boot, 2.5, axis=0), np.percentile(boot, 97.5, axis=0)
        enough = tot_ev >= N_MIN
        np.fill_diagonal(enough, False)
        sig_up = enough & (lo > TAU)
        sig_down = enough & (hi < -TAU)
        net_d = (L.sum() - E.sum()) / A.sum()
        # the same against the row's balance (the centred rule): does the edge differ from its serving cell's mean?
        brow = (bl - be).sum(axis=2) / np.maximum(ba.sum(axis=2), 1)
        rel = boot - brow[:, :, None]
        rlo, rhi = np.percentile(rel, 2.5, axis=0), np.percentile(rel, 97.5, axis=0)
        rel_up = enough & (rlo > TAU)
        rel_down = enough & (rhi < -TAU)
        nets.append({"net": net, "edges_with_attempts": int(((A.sum(0) > 0) & ~np.eye(13, dtype=bool)).sum()),
                     "edges_with_enough_events": int(enough.sum()),
                     "rule_would_move": int((enough & (np.abs(d) > TAU)).sum()),
                     "signal_up": int(sig_up.sum()), "signal_down": int(sig_down.sum()),
                     "differs_from_row_up": int(rel_up.sum()), "differs_from_row_down": int(rel_down.sum()),
                     "network_balance": float(net_d), "late_share_of_events":
                     float(L.sum() / (L.sum() + E.sum()))})
        for i, j in zip(*np.nonzero(enough)):
            rows.append({"net": net, "i": int(i), "j": int(j), "events": int(tot_ev[i, j]),
                         "attempts": int(A.sum(0)[i, j]), "d": float(d[i, j]), "ci_low": float(lo[i, j]),
                         "ci_high": float(hi[i, j])})
    edges = pd.DataFrame(rows)
    edges.to_csv(OUT / "edges.csv", index=False)
    summary = pd.DataFrame(nets)
    summary.to_csv(OUT / "networks.csv", index=False)
    pd.set_option("display.width", 200)
    print(summary.round(3).to_string(index=False))
    print("totals:", summary[["edges_with_enough_events", "rule_would_move", "signal_up", "signal_down",
                             "differs_from_row_up", "differs_from_row_down"]].sum().to_dict())


if __name__ == "__main__":
    main()
