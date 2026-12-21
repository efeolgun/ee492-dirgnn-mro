"""train.py / loop.py --train-nets (run register E2: the proposal's limited-data from-scratch baseline)."""
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
for sub in ("experiments", "experiments/phase3", "experiments/dirgnn"):
    sys.path.insert(0, str(ROOT / sub))

import data as D  # noqa: E402
import loop as L  # noqa: E402
import train as T  # noqa: E402


@pytest.fixture(autouse=True)
def default_setup():
    yield
    D.setup()


def test_limited_training_uses_the_first_networks_and_keeps_validation_and_test(monkeypatch):
    calls = []
    monkeypatch.setattr(D, "varied_w_samples", lambda nets, traffic, seed, sampler: calls.append((list(nets), seed)))
    D.datasets("iid", 4)
    D.datasets("iid")
    limited, full = calls[:3], calls[3:]
    assert limited[0] == ([200, 201, 202, 203], 1) and full[0] == (list(range(200, 232)), 1)
    assert limited[1:] == full[1:]  # validation and test sets unchanged
    # the same seed per network: the limited set is a subset of the full one (data.varied_w_samples, rng [seed, net])


def test_limited_models_have_their_own_folder():
    D.setup("dirgnn_pc", "full", "rsrq", layout="medium")
    assert T.model_dir("iid") == D.RESULTS / "models" / "iid"
    assert T.model_dir("iid", 4) == D.RESULTS / "models" / "iid_train4"
    large = ROOT / "experiments" / "results" / "dirgnn_pc" / "graph_full" / "features_rsrq" / "models" / "iid_train4"
    assert L.trained_layout_dir(T.model_dir("iid", 4), "medium", "large") == large
