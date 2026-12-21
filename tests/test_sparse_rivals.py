"""sparse_rivals.py (run register R113): the fixed sparse set and the per-run sums on it."""
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
for sub in ("experiments", "experiments/phase3", "experiments/dirgnn"):
    sys.path.insert(0, str(ROOT / sub))

import sparse_rivals as S  # noqa: E402

KEYS = ("handovers", "too_late", "too_early", "wrong_cell", "ping_pong")


def run(**edges):
    """A record with the given per-edge count matrices (3 cells) and the totals fields C.totals reads."""
    counts = {k: np.zeros((3, 3)) for k in KEYS}
    for k, m in edges.items():
        counts[k] = np.array(m, dtype=float)
    return {"counts": counts, "hof_state2": 0, "hof_state3": 0, "hof_on_target": 0, "coverage_rlf": 0,
            "user_minutes": 1.0}


def test_sparse_set_counts_attempts_of_the_zero_runs_and_leaves_out_the_diagonal():
    busy = [[0, 6, 0], [0, 0, 0], [0, 0, 0]]
    late = [[0, 0, 0], [5, 0, 0], [0, 0, 0]]
    zero = [run(handovers=busy, too_late=late), run(handovers=busy)]
    s = S.sparse_set(zero)
    # (0, 1): 12 attempts -> not sparse; (1, 0): 5 too-late attempts -> sparse; diagonal never sparse
    assert not s[0, 1] and s[1, 0] and s[2, 1] and not s.diagonal().any()


def test_summarize_splits_edge_problems_between_the_sparse_and_the_other_edges():
    sparse = np.array([[False, False, True], [True, False, True], [True, True, False]])
    recs = [run(handovers=[[0, 4, 0], [0, 0, 0], [0, 0, 0]], too_late=[[0, 1, 2], [0, 0, 0], [0, 0, 0]],
                ping_pong=[[0, 1, 0], [0, 0, 0], [0, 0, 0]]),
            run(too_early=[[0, 0, 0], [1, 0, 0], [0, 0, 0]])]
    out = S.summarize(recs, sparse)
    assert out["sparse_edge_per_run"] == (2 + 1) / 2  # too late on (0, 2), too early on (1, 0)
    assert out["other_edge_per_run"] == (1 + 1) / 2  # too late and ping-pong on (0, 1)
    assert out["handovers_per_run"] == 2.0
