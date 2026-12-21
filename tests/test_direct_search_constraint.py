"""direct_search.py --constraint (run register R87): moves keep the pair's border (symmetric) or its window
(antisymmetric), the range check covers both edges, and the visit order of "none" is the R47 one."""
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
for sub in ("experiments", "experiments/dirgnn"):
    sys.path.insert(0, str(ROOT / sub))

import direct_search as S  # noqa: E402


def test_symmetric_move_keeps_the_border():
    w = np.zeros((3, 3))
    t = S.moved(w, 0, 1, 1.0, "symmetric")
    assert t[0, 1] == t[1, 0] == 1.0 and t[0, 1] - t[1, 0] == 0


def test_antisymmetric_move_keeps_the_window():
    w = np.zeros((3, 3))
    t = S.moved(w, 0, 1, 1.0, "antisymmetric")
    assert t[0, 1] == 1.0 and t[1, 0] == -1.0 and t[0, 1] + t[1, 0] == 0


def test_unconstrained_move_is_one_edge():
    w = np.zeros((3, 3))
    t = S.moved(w, 0, 1, -1.0, None)
    assert t[0, 1] == -1.0 and t[1, 0] == 0.0


def test_range_is_checked_on_both_edges():
    w = np.zeros((3, 3))
    w[1, 0] = S.W_RANGE[0]
    assert S.moved(w, 0, 1, 1.0, "antisymmetric") is None
    assert S.moved(w, 0, 1, 1.0, None) is not None


def test_visit_order():
    edges = np.zeros((3, 3))
    edges[2, 0], edges[0, 1] = 5, 3
    assert S.visit_order(edges, None) == [(2, 0), (0, 2), (0, 1), (1, 0)]
    assert S.visit_order(edges, "symmetric") == [(0, 2), (0, 1)]
