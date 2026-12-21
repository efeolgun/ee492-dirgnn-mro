"""loop.py --message-scale (run register R96, transfer probe T1): S = 1 changes nothing; S = 2 = every edge twice."""
import pathlib
import sys

import numpy as np
import torch

ROOT = pathlib.Path(__file__).resolve().parents[1]
for sub in ("experiments", "experiments/phase3", "experiments/dirgnn"):
    sys.path.insert(0, str(ROOT / sub))

import loop as L  # noqa: E402
from mro.dirgnn.model import DirGNN  # noqa: E402
from mro.dirgnn.sample import EDGE_FEATURES, NODE_FEATURES  # noqa: E402


def graph(n=7, seed=0):
    rng = np.random.default_rng(seed)
    i, j = np.where(~np.eye(n, dtype=bool))
    x = torch.tensor(rng.random((n, len(NODE_FEATURES))), dtype=torch.float32)
    e = torch.tensor(rng.random((len(i), len(EDGE_FEATURES) + 1)), dtype=torch.float32)
    return x, torch.tensor(np.stack([i, j])), e


def model(seed=0):
    torch.manual_seed(seed)
    return DirGNN(extra_edge=1).eval()


def test_scale_one_is_identical():
    x, ei, e = graph()
    with torch.no_grad():
        assert torch.equal(model()(x, ei, e), L.scale_messages(model(), 1.0)(x, ei, e))


def test_scale_two_equals_every_edge_twice():
    x, ei, e = graph()
    with torch.no_grad():
        scaled = L.scale_messages(model(), 2.0)(x, ei, e)
        doubled = model()(x, torch.cat([ei, ei], dim=1), torch.cat([e, e]))[: ei.shape[1]]
        plain = model()(x, ei, e)
    assert torch.allclose(scaled, doubled, atol=1e-5)
    assert not torch.allclose(scaled, plain, atol=1e-3)


def test_no_message_passing_model_is_untouched():
    x, ei, e = graph()
    torch.manual_seed(1)
    a = DirGNN(layers=0, extra_edge=1).eval()
    torch.manual_seed(1)
    b = L.scale_messages(DirGNN(layers=0, extra_edge=1).eval(), 2.0)
    with torch.no_grad():
        assert torch.equal(a(x, ei, e), b(x, ei, e))
