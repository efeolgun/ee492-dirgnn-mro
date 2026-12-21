"""--obs-steps (run register R112): short observation and training runs, every other run unchanged."""
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
for sub in ("experiments", "experiments/phase3", "experiments/dirgnn"):
    sys.path.insert(0, str(ROOT / sub))

import data as D  # noqa: E402


def test_obs_steps_gives_its_own_results_folder_and_job_tail():
    try:
        D.setup("dirgnn_zone_cycle", "full", "rsrq")
        plain = D.RESULTS
        assert D.OBS_STEPS is None and D.obs_length() == ()
        D.setup("dirgnn_zone_cycle", "full", "rsrq", obs_steps=100)
        assert D.RESULTS == plain / "obs_steps_100" and D.obs_length() == (100,)
        with pytest.raises(ValueError):
            D.setup("dirgnn_zone_cycle", "full", "rsrq", obs_steps=0)
    finally:
        D.setup()
    assert D.OBS_STEPS is None


def test_eb_count_loop_moves_only_crossed_edges_by_the_sign_of_the_shrunk_balance():
    import types

    import numpy as np

    import cheap_rivals as R
    from mro.dirgnn.sample import EDGE_FEATURES

    edge_index = np.array([[0, 1, 2], [1, 2, 0]])
    edge_attr = np.zeros((3, len(EDGE_FEATURES) + 1))
    edge_attr[:, EDGE_FEATURES.index("crossings")] = [20, 5, 0]
    y = np.array([[5, 0, 0], [0, 2, 0], [3, 0, 0]])  # late on (0, 1), early on (1, 2), late on the uncrossed (2, 0)
    sample = types.SimpleNamespace(edge_index=edge_index, edge_attr=edge_attr, y=y)
    new, _ = R.obs_edge_eb_proposer(types.SimpleNamespace(delta=1.0))(sample, np.zeros((3, 3)))
    assert (new[0, 1], new[1, 2], new[2, 0]) == (1.0, -1.0, 0.0)
