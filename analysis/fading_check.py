"""How strong is the EPA/EVA fast fading of `mro.fading`, next to the other parts of the channel?

Prints, for pedestrians (EPA, 3 km/h) and vehicles (EVA, 30 km/h):
- the wideband gain of one 10 ms sample in dB (what the state-3 handover check sees);
- the mean in dB over a 200 ms step (what Qout, the SINR metric and the L3 filter see);
- the RSRP of a step in dB (linear mean over 200 ms, what A3 on RSRP sees);
and, from a simulated run, the step-to-step change of the serving SINR without
fading (movement and shadowing) and the spread of the shadowing, to compare.

Run from the repository root:  uv run python analysis/fading_check.py
"""
import dataclasses
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments"))

from mro.fading import UserFading, window_times  # noqa: E402
from mro.simulator import simulate  # noqa: E402
from failure_model import MODELS  # noqa: E402
from phase2_sweep import ENV, STEPS  # noqa: E402


def gain_stats(vehicle, speed_mps, users=60, steps=400):
    sample, step_db, step_rsrp = [], [], []
    for u in range(users):
        f = UserFading(1, u, 13, speed_mps, vehicle)
        times = np.concatenate([window_times(s, 0.2) for s in range(steps)])
        g = f.gains(times).reshape(steps, 20, 13)
        sample.append(10 * np.log10(g[:, 0, :]).ravel())
        step_db.append((10 * np.log10(g)).mean(axis=1).ravel())
        step_rsrp.append(10 * np.log10(g.mean(axis=1)).ravel())
    return [np.concatenate(x) for x in (sample, step_db, step_rsrp)]


def describe(name, x):
    print(f"  {name:<34} mean {x.mean():6.2f} dB   std {x.std():5.2f} dB   1st percentile {np.percentile(x, 1):7.2f} dB")


def main():
    for label, vehicle, speed in (("pedestrian, EPA, 3 km/h", False, 3 / 3.6), ("vehicle, EVA, 30 km/h", True, 30 / 3.6)):
        sample, step_db, step_rsrp = gain_stats(vehicle, speed)
        print(label)
        describe("one 10 ms sample", sample)
        describe("200 ms step, mean in dB", step_db)
        describe("200 ms step, RSRP (linear mean)", step_rsrp)

    channel, rlf, execution, _ = MODELS["tr36839"]
    res = simulate(ENV, 42, STEPS, hys_db=3.0, channel=channel, rlf=rlf, execution=execution)
    by_user = {}
    for u in res.user_steps:
        by_user.setdefault(u["ue_id"], []).append((u["step"], u["serving_bs"], u["serving_sinr_db"]))
    diffs = [b[2] - a[2] for steps in by_user.values() for a, b in zip(steps, steps[1:])
             if b[0] == a[0] + 1 and b[1] == a[1]]
    print("without fading (tr36839 model, seed 42, CIO 0, Hys 3 dB, TTT 0)")
    describe("serving SINR change, one step", np.array(diffs))
    print(f"  shadowing std {channel.shadowing_std_db} dB, decorrelation {channel.shadowing_dcorr_m} m")

    for name in ("tr36839", "tr36839_ff"):
        channel, rlf, execution, _ = MODELS[name]
        t0 = time.perf_counter()
        simulate(ENV, 42, STEPS, hys_db=3.0, channel=channel, rlf=rlf, execution=execution)
        print(f"run time {name}: {time.perf_counter() - t0:.1f} s")


if __name__ == "__main__":
    main()
