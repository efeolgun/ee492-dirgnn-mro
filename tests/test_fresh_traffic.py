"""fresh_traffic.py (run register R93): the fresh seeds are unused, and the stored finals rebuild the loop's matrix."""
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
for sub in ("experiments/dirgnn", "experiments/phase3", "experiments", ""):
    sys.path.insert(0, str(ROOT / sub))

import fresh_traffic as F  # noqa: E402


def test_fresh_seeds_are_unused_on_every_test_network():
    for net in list(range(100, 130)) + list(range(300, 310)):
        F.check_unused(net)
        assert F.fresh_traffic(net) == [net * 100 + k for k in range(60, 80)]


def test_offsets_matrix_puts_each_offset_on_its_edge():
    final = {"edges": [[0, 1, 2], [1, 2, 0]], "dirgnn_offsets": [1.0, -2.0, 3.0]}
    w = F.offsets_matrix(final, 3)
    assert w[0, 1] == 1.0 and w[1, 2] == -2.0 and w[2, 0] == 3.0
    assert np.count_nonzero(w) == 3 and np.all(np.diag(w) == 0)
