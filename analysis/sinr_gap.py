"""How much larger is the SINR gap between the two best cells than their power gap?

Records the received power and SINR of every user-step in the Phase 2 setting
(zero CIO, Hys 3 dB, TTT 0, seeds 42 and 43) and prints the median ratio of the
SINR gap to the power gap between the two strongest cells, by power gap and by
how far the third cell is below the best. Backs finding 4 of the Phase 2
section in `experiments/README.md`.

Run from the repository root:  uv run python analysis/sinr_gap.py
"""
import sys, numpy as np
import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments")); sys.path.insert(0, str(ROOT))
import mro.simulator as sim, phase2_sweep as p2
rec = []
orig = sim.sinr_db
def wrap(rx, noise):
    s = orig(rx, noise); rec.append((np.array(rx), np.array(s))); return s
sim.sinr_db = wrap
for seed in (42, 43):
    sim.simulate(p2.ENV, seed, p2.STEPS, hys_db=3.0, channel=p2.CHANNEL, rlf=p2.RLF)
pg, sg, third = [], [], []
for rx, s in rec:
    o = np.argsort(rx)[::-1]
    a, b, c = o[:3]
    pg.append(rx[a]-rx[b]); sg.append(s[a]-s[b]); third.append(rx[a]-rx[c])
pg, sg, third = map(np.array, (pg, sg, third))
for lo, hi in [(0,1),(1,3),(3,6)]:
    for tmin in (0, 10):
        m = (pg>=lo)&(pg<hi)&(third>=tmin)
        print(f"power gap {lo}-{hi} dB, third cell >= {tmin} dB below best: n={m.sum()}, median SINR gap / power gap = {np.median(sg[m]/np.maximum(pg[m],1e-9)):.2f}")
