"""R105: the noisy crossing-SINR feature (experiments/dirgnn/data.py --sinr-noise)."""
import sys
import pathlib

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "experiments"), str(ROOT / "experiments" / "dirgnn"), str(ROOT / "experiments" / "phase3")]

import data as D  # noqa: E402


def record():
    n = D.N
    crossings = np.zeros((n, n), dtype=int)
    crossings[0, 1], crossings[1, 0] = 4, 0
    return {"net": 110, "traffic": 11085, "x": np.zeros((n, 5)), "cio": np.zeros((n, n)), "crossings": crossings,
            "crossing_speed": np.zeros((n, n)), "crossing_sinr": crossings * -2.0,
            "counts": {k: np.zeros((n, n), dtype=int) for k in ("too_late", "too_early", "wrong_cell", "ping_pong")}}


def test_noise_only_where_crossings_and_reproducible():
    edges = np.array([[0, 1], [1, 0]])
    D.setup("dirgnn_pc", "full", "rsrq")
    clean = D.sample(record(), edges).edge_attr[:, -1]
    D.setup("dirgnn_pc", "full", "rsrq", sinr_noise_db=3.0)
    noisy = D.sample(record(), edges).edge_attr[:, -1]
    again = D.sample(record(), edges).edge_attr[:, -1]
    assert D.RESULTS.name == "sinr_noise_3dB"
    D.setup("dirgnn_pc", "full", "rsrq")
    assert clean[0] == -2.0 and clean[1] == 0.0
    assert noisy[0] != clean[0] and noisy[1] == 0.0  # no crossing, no report, no error
    assert np.array_equal(noisy, again)
