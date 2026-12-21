"""The 7-cell layout option of the Dir-GNN scripts (run register R53: 13 -> 7 cell transfer, proposal criterion 4)."""
import pathlib
import sys

import numpy as np
import pytest
import torch

ROOT = pathlib.Path(__file__).resolve().parents[1]
for sub in ("experiments", "experiments/phase3", "experiments/dirgnn"):
    sys.path.insert(0, str(ROOT / sub))

import data as D  # noqa: E402
import layout_features as LF  # noqa: E402
import loop as L  # noqa: E402
from mro.dirgnn.model import DirGNN  # noqa: E402
from mro.dirgnn.sample import EDGE_FEATURES, NODE_FEATURES  # noqa: E402


@pytest.fixture(autouse=True)
def default_setup():
    yield
    D.setup()  # other tests read the module's default state


def test_default_setup_is_unchanged():
    D.setup("dirgnn_pc", "full", "rsrq")
    assert (D.LAYOUT, D.ENV, D.N, D.TEST_NETS) == ("large", D.C.LARGE, 13, list(range(100, 110)))
    assert D.RESULTS == ROOT / "experiments" / "results" / "dirgnn_pc" / "graph_full" / "features_rsrq"


def test_medium_setup():
    D.setup("dirgnn_pc", "full", "rsrq", layout="medium")
    assert (D.ENV, D.N, D.TEST_NETS) == (D.C.MEDIUM, 7, list(range(300, 310)))
    assert D.RESULTS.name == "layout_medium" and D.RESULTS.parent.name == "features_rsrq"
    assert D.TRAIN_NETS == list(range(200, 232)) and D.VAL_NETS == list(range(232, 240))
    assert D.graph(300).shape == (2, 7 * 6)  # full graph: every ordered pair of the 7 cells


def test_trained_layout_folder_is_the_13_cell_models():
    D.setup("dirgnn_pc", "full", "rsrq", layout="medium")
    medium = D.RESULTS / "models" / "iid"
    large = ROOT / "experiments" / "results" / "dirgnn_pc" / "graph_full" / "features_rsrq" / "models" / "iid"
    assert L.trained_layout_dir(medium, "medium", "large") == large
    assert L.trained_layout_dir(large, "large", "medium") == medium


def test_ratio_rule():
    assert LF.ratio_row(np.array([2.0, 2.0]), np.array([3.0]))["pass"]  # 1.5
    assert not LF.ratio_row(np.array([2.0]), np.array([5.0]))["pass"]  # 2.5
    assert not LF.ratio_row(np.array([-2.0]), np.array([2.0]))["pass"]  # other sign
    assert not LF.ratio_row(np.array([0.0]), np.array([1.0]))["pass"]
    assert LF.ratio_row(np.array([0.0]), np.array([0.0]))["pass"]


def test_a_13_cell_model_runs_on_7_cells():
    torch.manual_seed(0)
    model = DirGNN(extra_edge=1)
    for n in (13, 7):
        i, j = np.where(~np.eye(n, dtype=bool))
        edge = torch.tensor(np.stack([i, j]))
        out = model(torch.rand(n, len(NODE_FEATURES)), edge, torch.rand(edge.shape[1], len(EDGE_FEATURES) + 1))
        assert out.shape == (n * (n - 1), 3)


def test_cache_keys_differ_between_layouts():
    """The same (net, traffic, cio) on the 13- and the 7-cell layout are different runs (review P4)."""
    cio = np.zeros((7, 7))
    assert D.C._key(D.C.LARGE, 300, 30080, 3.0, 0, cio) != D.C._key(D.C.MEDIUM, 300, 30080, 3.0, 0, cio)


def test_boosted_edge_share():
    D.setup("dirgnn_pc", "full", "rsrq", layout="medium")
    g = np.asarray(D.graph(300))
    share = LF.boosted_edge_share(g, 300)
    # 3 of 7 cells boosted: the edges between two unboosted cells (4 * 3 of 42) are the only ones without
    assert share == pytest.approx(1 - 12 / 42)
