"""Did mobile-env's distance-0 path loss change any Milestone 1 result?

mobile-env truncates user and site positions to whole metres before computing
the distance (`BaseStation.point`, `UserEquipment.point`). A user in the same
1 m square as a site gets distance 0 and a path loss of about -405 dB from
`OkumuraHata.power_loss`. This script finds those user-steps in the Milestone 1
runs (large layout, 80 steps, seeds 42-51, default movement; positions do not
depend on the CIO) and checks, for every one of the 1,560 sweep settings, that
the singular value cannot have changed a decision:

1. with a 1 m minimum distance the site is more than 12 dB above every other
   cell (the most any sweep setting can bridge: CIO 6 dB plus Hys 6 dB), so no
   A3 condition comes out differently than with the singular value; and
2. the user is already on that site at that step and at the step before, so
   the step has no handover in either case and the serving cell, the strongest
   cell and the lateness measures are the same.

Run from the repository root:  uv run python analysis/dist0_check.py
"""
import itertools
import pathlib
import sys
from multiprocessing import Pool

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from mro.radio import received_power_dbm  # noqa: E402
from mro.simulator import make_env, simulate  # noqa: E402

ENV = "mobile-large-central-v0"
SEEDS = range(42, 52)
STEPS = 80
PAIR = (0, 2)  # the single pair of the Milestone 1 sweep


def singular_steps(seed):
    env = make_env(ENV, seed)
    core = env.unwrapped
    stations = sorted(core.stations.values(), key=lambda b: b.bs_id)
    found = []
    for step in range(STEPS):
        for ue in core.active:
            for bs in stations:
                if bs.point.distance(ue.point) == 0:
                    rx = received_power_dbm(core, stations, ue, "hata-km")
                    gap = rx[bs.bs_id] - np.delete(rx, bs.bs_id).max()
                    found.append((seed, step, ue.ue_id, bs.bs_id, float(gap)))
        env.step(np.zeros(core.NUM_USERS, dtype=int))
    env.close()
    return found


def check(job):
    (mode, offset, hys, ttt, seed), cases = job
    cio = np.zeros((13, 13))
    if mode == "all":
        cio[:] = offset
    else:
        cio[PAIR] = offset
    res = simulate(ENV, seed, STEPS, cio_db=cio, hys_db=hys, ttt_steps=ttt)
    serving = {(r["step"], r["ue_id"]): r["serving_bs"] for r in res.user_steps}
    bad = []
    for _, step, ue_id, bs_id, _ in cases:
        before = serving.get((step - 1, ue_id), bs_id)
        if serving[(step, ue_id)] != bs_id or before != bs_id:
            bad.append((mode, offset, hys, ttt, seed, step, ue_id))
    return bad


def main():
    with Pool() as pool:
        cases = [c for found in pool.map(singular_steps, SEEDS) for c in found]
        for c in cases:
            print("seed %d step %d user %d site %d: site above every other cell by %.1f dB (1 m minimum)" % c)
        by_seed = {s: [c for c in cases if c[0] == s] for s in {c[0] for c in cases}}
        jobs = [((m, o, h, t, s), by_seed[s])
                for m, o, h, t, s in itertools.product(["all", "pair"], range(-6, 7), [0.0, 3.0, 6.0], [0, 2], sorted(by_seed))]
        bad = [b for out in pool.map(check, jobs, chunksize=4) for b in out]
    gap_ok = all(c[4] > 12.0 for c in cases)
    print(f"{len(cases)} user-steps with distance 0; all more than 12 dB above the other cells: {gap_ok}")
    print(f"settings checked: {len(jobs)} (all settings of the seeds concerned); user not already on the site: {len(bad)}")
    for b in bad:
        print("  ", b)


if __name__ == "__main__":
    main()
