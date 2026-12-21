"""Time Phase 2 simulation runs on this machine (one run alone, then a batch on every core).

Used to compare the cloud machine with the local Mac before deciding where to run
large sweeps. The runs are the Phase 2 sweep's zero-CIO setting (Hys 3 dB,
TTT 0, seeds 42-...), so the numbers can be checked against
`experiments/results/phase2/runs.csv`.

Run from the repository root:  uv run python experiments/time_runs.py
"""
import os
import pathlib
import platform
import sys
import time
from multiprocessing import Pool

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments"))

import phase2_sweep  # noqa: E402


def job(seed):
    return phase2_sweep.run_main(("all", None, 0, 3.0, 0, seed))["handovers"]


def main():
    cores = os.cpu_count()
    print(f"{platform.platform()}, {platform.processor() or platform.machine()}, {cores} cores, Python {platform.python_version()}")
    t = time.perf_counter()
    handovers = job(42)
    single = time.perf_counter() - t
    print(f"one run alone: {single:.1f} s (seed 42: {handovers} handovers; saved sweep: 241)")
    seeds = list(range(42, 42 + 2 * cores))
    t = time.perf_counter()
    with Pool(cores) as pool:
        pool.map(job, seeds)
    batch = time.perf_counter() - t
    print(f"{len(seeds)} runs on {cores} cores: {batch:.1f} s, {batch / len(seeds):.2f} s per run")
    print(f"estimated time for the 1,320 runs of experiments/phase2_sweep.py: {1320 * batch / len(seeds) / 60:.0f} min")


if __name__ == "__main__":
    main()
