"""Step 3 of the revised plan: the tuned common baseline (a').

With one CIO on every pair, only Hys - CIO matters in A3 (Eq. 1), so the common
setting has two knobs: the effective hysteresis Hys_eff = Hys - CIO and the
time-to-trigger. This script checks that equivalence once with the full Phase 3
model, then searches Hys_eff 1 to 4 dB in 0.5 dB steps (TS 36.331 sets the
hysteresis in 0.5 dB steps) x TTT 0, 200, 400 ms, extending the grid by 0.5 dB
or one TTT step when the best value lies on its edge.

Two baselines come out of it:
- network-tuned common setting: the best (Hys_eff, TTT) of each test network,
  chosen on its 20 training traffic runs. This is the strongest common rival and
  the starting point of the per-edge methods (an operator can tune its own
  network-wide Hys and TTT).
- layout-wide common setting: one (Hys_eff, TTT) chosen on training networks
  200-209 (10 training traffic runs each), for reference.

Run from the repository root:  uv run python experiments/phase3/baseline.py
(`--part test` or `--part layout` runs only one of the two searches, to share
the runs between machines; the full run then reads them from the cache.)
"""
import argparse
import itertools
import json
import pathlib
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as C  # noqa: E402

OUT = None  # C.RESULTS / "baseline", set in main after --model
HYS = [1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0]
TTT = [0, 1, 2]
LAYOUT_NETS = C.TRAIN_NETS[:10]


def grid_rows(env, net, traffic, settings):
    n = C.CELLS[env]
    jobs = [(env, net, t, h, tt, np.zeros((n, n))) for h, tt in settings for t in traffic]
    recs = C.runs(jobs)
    rows = []
    for i, (h, tt) in enumerate(settings):
        part = recs[i * len(traffic):(i + 1) * len(traffic)]
        tot = pd.DataFrame([C.totals(r) for r in part]).sum()
        row = {"net": net, "hys_eff_db": h, "ttt_ms": tt * 200, "ttt_steps": tt, "runs": len(part),
               "problem_rate": C.problem_rate(part)}
        for k in ("too_late", "too_early", "wrong_cell", "ping_pong", "hof_on_target", "handovers",
                  "useful_handovers", "hof_state2", "hof_state3", "coverage_rlf"):
            row[k] = tot[k] / len(part)
        rows.append(row)
    return rows


def search(env, net, traffic):
    """Grid search with edge extension; returns all rows and the best (hys, ttt)."""
    settings = list(itertools.product(HYS, TTT))
    done = {}
    while True:
        new = [s for s in settings if s not in done]
        for r in grid_rows(env, net, traffic, new):
            done[(r["hys_eff_db"], r["ttt_steps"])] = r
        best = min(done, key=lambda s: done[s]["problem_rate"])
        h, tt = best
        hs = sorted({s[0] for s in done if s[1] == tt})
        extra = []
        if h == hs[0] and h - 0.5 >= 0:
            extra += [(h - 0.5, t) for t in sorted({s[1] for s in done})]
        if h == hs[-1]:
            extra += [(h + 0.5, t) for t in sorted({s[1] for s in done})]
        if tt == max(s[1] for s in done):
            extra += [(x, tt + 1) for x in sorted({s[0] for s in done})]
        extra = [s for s in extra if s not in done]
        if not extra:
            return list(done.values()), best
        settings = list(done) + extra


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--part", choices=["all", "test", "layout"], default="all")
    parser.add_argument("--nets", type=int, nargs="+", default=None, help="only these networks (with --part)")
    C.add_model_argument(parser)
    args = parser.parse_args()
    global OUT
    C.use_model(args.model)
    OUT = C.RESULTS / "baseline"
    part = args.part
    if part == "test" and args.nets:
        for net in args.nets:
            print(net, search(C.LARGE, net, C.train_traffic(net))[1], flush=True)
        return
    if part == "layout":
        for net in (args.nets or LAYOUT_NETS):
            print(net, search(C.LARGE, net, C.train_traffic(net, 10))[1], flush=True)
        return
    OUT.mkdir(parents=True, exist_ok=True)
    # Equivalence check: common CIO c at Hys h + c gives the same runs as CIO 0 at Hys h.
    n = 13
    a = C.runs(C.jobs_for(C.LARGE, 100, C.train_traffic(100, 4), 3.0, 0, np.zeros((n, n))))
    b = C.runs(C.jobs_for(C.LARGE, 100, C.train_traffic(100, 4), 5.0, 0, np.full((n, n), 2.0)))
    c = C.runs(C.jobs_for(C.LARGE, 100, C.train_traffic(100, 4), 2.0, 1, np.full((n, n), -1.0)))
    d = C.runs(C.jobs_for(C.LARGE, 100, C.train_traffic(100, 4), 3.0, 1, np.zeros((n, n))))
    same = all(all(np.array_equal(x["counts"][k], y["counts"][k]) for k in x["counts"]) and
               np.array_equal(x["failures"], y["failures"]) for x, y in list(zip(a, b)) + list(zip(c, d)))
    print("Hys 3/CIO 0 = Hys 5/CIO +2 and Hys 2/CIO -1 = Hys 3/CIO 0 (TTT 200 ms), all counts and failures:", same,
          flush=True)
    rows, best = [], {}
    for net in C.TEST_NETS:
        r, b_ = search(C.LARGE, net, C.train_traffic(net))
        rows += r
        best[net] = b_
        print(f"test network {net}: best Hys_eff {b_[0]} dB, TTT {b_[1] * 200} ms, "
              f"{min(x['problem_rate'] for x in r):.3f} problems per user-minute", flush=True)
    if part == "test":
        return
    layout, layout_best = [], {}
    for net in LAYOUT_NETS:
        r, b_ = search(C.LARGE, net, C.train_traffic(net, 10))
        layout += r
        layout_best[net] = b_
        print(f"training network {net}: best Hys_eff {b_[0]} dB, TTT {b_[1] * 200} ms", flush=True)
    grid = pd.DataFrame(rows)
    grid.to_csv(OUT / "grid_test_networks.csv", index=False)
    lay = pd.DataFrame(layout)
    lay.to_csv(OUT / "grid_training_networks.csv", index=False)
    # layout-wide setting: the best mean problem rate over the training networks, on settings run for all of them
    common_settings = lay.groupby(["hys_eff_db", "ttt_steps"]).filter(lambda g: len(g) == len(LAYOUT_NETS))
    mean = common_settings.groupby(["hys_eff_db", "ttt_steps"]).problem_rate.mean()
    lh, lt = mean.idxmin()
    out = {"equivalence_check": bool(same),
           "network_tuned": {str(k): {"hys_eff_db": v[0], "ttt_steps": v[1]} for k, v in best.items()},
           "layout_wide": {"hys_eff_db": float(lh), "ttt_steps": int(lt), "chosen_on": LAYOUT_NETS},
           "training_networks_best": {str(k): {"hys_eff_db": v[0], "ttt_steps": v[1]} for k, v in layout_best.items()}}
    json.dump(out, open(OUT / "best.json", "w"), indent=1)
    print("layout-wide common setting (training networks 200-209):", out["layout_wide"])
    print(mean.unstack().round(3).to_string())


if __name__ == "__main__":
    main()
