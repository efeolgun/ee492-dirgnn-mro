"""Handovers and failures of walkers and vehicles apart, with and without fast fading.

TR 36.839 models (experiments/failure_model.py), same zero CIO on all pairs, Hys 3 dB,
A3 on RSRP, TTT 0 and 400 ms, seeds 42-51. Prints means per run for each group.

Run from the repository root:  uv run python analysis/fading_by_group.py   # about 2 minutes on 4 cores
"""
import collections
import dataclasses
import pathlib
import sys
from multiprocessing import Pool

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments"))

from failure_model import MODELS  # noqa: E402
from mro.simulator import simulate  # noqa: E402
from phase2_sweep import ENV, N, SEEDS, STEPS  # noqa: E402


def run(job):
    model, ttt, seed = job
    channel, rlf, execution, _ = MODELS[model]
    channel = dataclasses.replace(channel, metric="power")
    res = simulate(ENV, seed, STEPS, cio_db=np.zeros((N, N)), hys_db=3.0, ttt_steps=ttt, channel=channel, rlf=rlf,
                   execution=execution)
    vehicle = {u["ue_id"]: u["vehicle"] for u in res.user_steps}
    counts = collections.Counter()
    for ev in res.events:
        counts[("handovers", vehicle[ev["ue_id"]])] += 1
    for h in res.handover_failures:
        counts[(f"hof_state{h['state']}", vehicle[h["ue_id"]])] += 1
    for f in res.failures:
        counts[(f["type"], vehicle[f["ue_id"]])] += 1
    return model, ttt, counts


def main():
    jobs = [(m, t, s) for m in ("tr36839", "tr36839_ff") for t in (0, 2) for s in SEEDS]
    with Pool() as pool:
        rows = pool.map(run, jobs)
    total = collections.defaultdict(collections.Counter)
    for model, ttt, counts in rows:
        total[(model, ttt)].update(counts)
    for (model, ttt), counts in total.items():
        print(f"{model}, TTT {ttt * 200} ms (per run)")
        for group in (False, True):
            values = {k: v / len(SEEDS) for (k, g), v in sorted(counts.items()) if g == group}
            print(f"  {'vehicles' if group else 'walkers ':<9}", "  ".join(f"{k} {v:.1f}" for k, v in values.items()))


if __name__ == "__main__":
    main()
