"""direct_search.py cell arms (run register R97): "cre" keeps W - W_common = c_j - c_i for one bias per cell, "target"
moves only the column into the cell, the range check covers every moved edge, the diagonal stays, and cells are
visited by the problems on the edges touching them."""
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
for sub in ("experiments", "experiments/dirgnn"):
    sys.path.insert(0, str(ROOT / sub))

import direct_search as S  # noqa: E402


def test_cre_moves_build_a_bias_difference():
    w0 = np.full((4, 4), 1.0)
    np.fill_diagonal(w0, 0.0)
    w = w0
    for k, step in ((1, 1.0), (3, -1.0), (1, 1.0), (0, -1.0)):
        w = S.moved_cell(w, k, step, "cre")
    c = np.array([-1.0, 2.0, 0.0, -1.0])
    expected = w0 + c[None, :] - c[:, None]
    np.fill_diagonal(expected, 0.0)
    assert np.array_equal(w, expected)


def test_target_moves_only_the_column():
    w = np.zeros((3, 3))
    t = S.moved_cell(w, 2, 1.0, "target")
    assert t[0, 2] == t[1, 2] == 1.0 and t[2, 0] == t[2, 1] == 0.0 and np.all(np.diag(t) == 0.0)


def test_cell_range_is_checked_on_row_and_column():
    w = np.zeros((3, 3))
    w[1, 0] = S.W_RANGE[0]
    assert S.moved_cell(w, 1, 1.0, "cre") is None       # W_10 would go below the range
    assert S.moved_cell(w, 1, 1.0, "target") is not None  # the row of cell 1 does not move


def test_cell_visit_order():
    edges = np.zeros((3, 3))
    edges[2, 0], edges[0, 1] = 5, 3
    assert S.visit_order(edges, "cre") == [0, 2, 1]
    assert S.visit_order(np.zeros((3, 3)), "target") == []
