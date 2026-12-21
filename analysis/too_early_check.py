"""Why are there no too-early failures in the Phase 2 runs?

A too-early failure (TS 36.300) needs a radio link failure shortly after a
handover, with the user then re-establishing on the source cell. In the
simulator a radio link failure needs the serving SINR below Qout (-8 dB) for
5 steps (1 s). This script measures two things:

1. How low the new cell's SINR gets in the window after a handover: the
   minimum serving SINR over the 5 steps that follow each handover, and how
   often the user has already left that cell again by then (a ping-pong or a
   handover onward).
2. Whether too-early failures appear once the time-to-trigger is as long as or
   longer than the failure timer, so that the return handover can no longer
   come first: TTT 600 ms, 1 s, 1.2 s and 2.6 s (3, 5, 6 and 13 steps; 5, 6 and
   13 steps are the 200 ms steps closest to the standard values 1024, 1280 and
   2560 ms), CIO 0, +3 and +6 dB on all pairs, Hys 3 dB.

Run from the repository root:  uv run python analysis/too_early_check.py
"""
import itertools
import pathlib
import sys
from multiprocessing import Pool

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments"))

from mro.simulator import simulate  # noqa: E402
from phase2_sweep import CHANNEL, ENV, N, RLF, SEEDS, STEPS  # noqa: E402

WINDOW = RLF.window_steps


def after_handover(job):
    offset, hys, ttt, seed = job
    res = simulate(ENV, seed, STEPS, cio_db=np.full((N, N), float(offset)), hys_db=hys, ttt_steps=ttt,
                   channel=CHANNEL, rlf=RLF)
    serving = {(u["step"], u["ue_id"]): (u["serving_bs"], u["serving_sinr_db"]) for u in res.user_steps}
    rows = []
    for ev in res.events:
        sinrs, left = [], False
        for k in range(1, WINDOW + 1):
            s = serving.get((ev["step"] + k, ev["ue_id"]))
            if s is None:
                break
            if s[0] != ev["to_bs"]:
                left = True
                break
            sinrs.append(s[1])
        rows.append({"offset_db": offset, "ttt_steps": ttt, "seed": seed,
                     "min_sinr_after_db": min(sinrs) if sinrs else np.nan, "left_within_window": left})
    return rows


def failures(job):
    offset, hys, ttt, seed = job
    res = simulate(ENV, seed, STEPS, cio_db=np.full((N, N), float(offset)), hys_db=hys, ttt_steps=ttt,
                   channel=CHANNEL, rlf=RLF)
    types = [f["type"] for f in res.failures]
    return {"offset_db": offset, "ttt_steps": ttt, "seed": seed, "handovers": len(res.events),
            **{t: types.count(t) for t in ("too_late", "too_early", "wrong_cell", "coverage")}}


def main():
    with Pool() as pool:
        ho = pd.DataFrame([r for rows in pool.map(after_handover, itertools.product([0, 6], [3.0], [0], SEEDS))
                           for r in rows])
        fl = pd.DataFrame(pool.map(failures, itertools.product([0, 3, 6], [3.0], [3, 5, 6, 13], SEEDS)))
    print(f"1. After each handover (Hys 3 dB, TTT 0, seeds {SEEDS[0]}-{SEEDS[-1]}), next {WINDOW} steps on the new cell:")
    for offset, g in ho.groupby("offset_db"):
        stayed = g[~g.left_within_window].min_sinr_after_db.dropna()
        print(f"   CIO {offset:+d} dB: {len(g)} handovers; left the new cell within the window: "
              f"{g.left_within_window.mean():.1%}; minimum SINR of those that stayed: median {stayed.median():.1f} dB, "
              f"1st percentile {stayed.quantile(0.01):.1f} dB, lowest {stayed.min():.1f} dB; "
              f"below Qout ({RLF.q_out_db:g} dB) at some step: {(g.min_sinr_after_db < RLF.q_out_db).mean():.2%}")
    print("2. Failures per run (Hys 3 dB, means over the seeds):")
    print(fl.groupby(["offset_db", "ttt_steps"])[["handovers", "too_late", "too_early", "wrong_cell"]].mean()
          .round(2).to_string())


if __name__ == "__main__":
    main()
