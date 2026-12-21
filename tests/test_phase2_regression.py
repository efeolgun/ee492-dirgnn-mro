"""The simulator still reproduces the saved Phase 2 sweep runs (experiments/results/phase2/runs.csv)."""
import sys

import pandas as pd
import pytest

sys.path.insert(0, "experiments")
import phase2_sweep  # noqa: E402

RUNS = pd.read_csv("experiments/results/phase2/runs.csv")
COLUMNS = ["handovers", "ping_pongs", "rlfs", "too_late", "too_early", "wrong_cell", "coverage",
           "mean_serving_sinr_db", "outage_share"]


@pytest.mark.parametrize("mode, offset, hys, ttt, seed", [("all", -6, 3.0, 0, 42), ("all", 2, 6.0, 3, 47),
                                                          ("pair", 6, 3.0, 0, 50)])
def test_saved_runs_are_reproduced(mode, offset, hys, ttt, seed):
    row = RUNS[(RUNS["mode"] == mode) & (RUNS.offset_db == offset) & (RUNS.hys_db == hys)
               & (RUNS.ttt_steps == ttt) & (RUNS.seed == seed)].iloc[0]
    pair = tuple(int(x) for x in row.pair.split("->")) if mode == "pair" else None
    new = phase2_sweep.run_main((mode, pair, offset, hys, ttt, seed))
    for c in COLUMNS:
        assert new[c] == pytest.approx(row[c], rel=1e-12, abs=1e-12), c
