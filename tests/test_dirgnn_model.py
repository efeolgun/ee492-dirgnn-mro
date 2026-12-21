"""Directed GNN, Poisson loss and offset updates of the Dir-GNN draft (mro/dirgnn/model.py, update.py)."""
import numpy as np
import pytest
import torch

from mro.dirgnn.model import DirEdgeConv, DirGNN, UndirEdgeConv, poisson_nll
from mro.dirgnn.sample import EDGE_FEATURES, NODE_FEATURES
from mro.dirgnn.update import eq8_update, greedy_update, with_offsets

torch.manual_seed(0)
EDGE = torch.tensor([[0], [1]])  # one edge 0 -> 1


def conv_output(alpha, x, e):
    torch.manual_seed(1)
    return DirEdgeConv(4, 2, alpha)(x, EDGE, e)


@pytest.mark.parametrize("alpha, listener", [(0.0, 1), (1.0, 0)])
def test_direction_of_aggregation(alpha, listener):
    # alpha 0: in-neighbours only, so node 1 hears node 0; alpha 1: out-neighbours only, so node 0 hears node 1
    x = torch.randn(2, 4)
    e = torch.randn(1, 2)
    base = conv_output(alpha, x, e)
    other = 1 - listener
    x2 = x.clone()
    x2[other] += 1.0
    moved = conv_output(alpha, x2, e)
    assert not torch.allclose(base[listener], moved[listener])  # the listener hears the change
    x3 = x.clone()
    x3[listener] += 1.0
    assert torch.allclose(base[other], conv_output(alpha, x3, e)[other])  # the other node does not


def test_edge_attributes_reach_the_message():
    x, e = torch.randn(2, 4), torch.randn(1, 2)
    assert not torch.allclose(conv_output(0.0, x, e)[1], conv_output(0.0, x, e + 1.0)[1])


def test_undirected_layer_hears_both_ends():
    torch.manual_seed(1)
    conv = UndirEdgeConv(4, 2)
    x, e = torch.randn(2, 4), torch.randn(1, 2)
    base = conv(x, EDGE, e)
    for node in (0, 1):
        x2 = x.clone()
        x2[1 - node] += 1.0
        assert not torch.allclose(base[node], conv(x2, EDGE, e)[node])


@pytest.mark.parametrize("layers, directed", [(2, True), (2, False), (0, True)])
def test_model_variants_run(layers, directed):
    z = DirGNN(hidden=8, layers=layers, directed=directed)(torch.rand(3, len(NODE_FEATURES)),
                                                          torch.tensor([[0, 1], [1, 2]]),
                                                          torch.rand(2, len(EDGE_FEATURES)))
    assert z.shape == (2, 3)


def test_extra_edge_feature_is_used_and_scaled_like_the_cios():
    from mro.dirgnn.model import scale_inputs
    x, ei = torch.rand(3, len(NODE_FEATURES)), torch.tensor([[0, 1], [1, 2]])
    e = torch.rand(2, len(EDGE_FEATURES) + 1) * 10
    _, scaled = scale_inputs(x, e)
    assert torch.allclose(scaled[:, -1], e[:, -1] / 10.0)
    model = DirGNN(hidden=8, extra_edge=1)
    e2 = e.clone()
    e2[:, -1] += 5.0
    assert not torch.allclose(model(x, ei, e), model(x, ei, e2))


def test_model_shapes_and_reverse_edges_differ():
    model = DirGNN(hidden=8)
    x = torch.rand(3, len(NODE_FEATURES))
    ei = torch.tensor([[0, 1, 1, 2], [1, 0, 2, 1]])
    e = torch.rand(4, len(EDGE_FEATURES))
    z = model(x, ei, e)
    assert z.shape == (4, 3)
    assert not torch.allclose(z[0], z[1])  # 0->1 and 1->0 get their own predictions


def test_poisson_loss_is_eq7():
    z = torch.tensor([[0.5, -1.0, 2.0]])
    y = torch.tensor([[1.0, 0.0, 3.0]])
    assert poisson_nll(z, y).item() == pytest.approx((torch.exp(z) - y * z).sum().item())


def test_training_reduces_the_loss():
    torch.manual_seed(2)
    model = DirGNN(hidden=16)
    x = torch.rand(4, len(NODE_FEATURES))
    ei = torch.tensor([[0, 1, 2, 3], [1, 2, 3, 0]])
    data = []
    for _ in range(20):
        e = torch.rand(4, len(EDGE_FEATURES))
        e[:, 0] = torch.randint(-6, 7, (4,)).float()
        rate = torch.exp(0.3 * e[:, :1].repeat(1, 3))  # the counts grow with the edge's own CIO
        data.append((e, torch.poisson(rate)))
    opt = torch.optim.Adam(model.parameters(), lr=1e-2)
    def loss():
        return sum(poisson_nll(model(x, ei, e), y) for e, y in data)

    first = loss().item()
    for _ in range(200):
        opt.zero_grad()
        total = loss()
        total.backward()
        opt.step()
    assert loss().item() < 0.8 * first


def test_eq8_by_hand():
    ei = np.array([[0, 1, 0], [1, 0, 2]])
    rates = np.array([[4.0, 0.0, 1.0],   # (4 - 0 - 2 * 1) / 2 = +1
                      [0.0, 1.0, 0.0],   # (0 - 1 - 0) / max(0, 1) = -1
                      [0.2, 0.0, 0.0]])  # 0.2 / 1 -> rounds to 0
    f = np.array([2.0, 0.0, 1.0])
    new = eq8_update(np.zeros((3, 3)), ei, rates, f, eta=1.0, lam=2.0)
    assert new[0, 1] == 1.0 and new[1, 0] == -1.0 and new[0, 2] == 0.0
    assert eq8_update(np.zeros((3, 3)), ei[:, :1], np.array([[7.0, 0.0, 0.0]]), np.array([1.0]), 1.0, 0.0)[0, 1] == 6.0


def test_with_offsets_sets_both_cio_columns():
    ei = np.array([[0, 1], [1, 0]])
    cio = np.array([[0.0, 3.0], [-2.0, 0.0]])
    e = with_offsets(np.zeros((2, len(EDGE_FEATURES))), ei, cio)
    assert e[0, :2].tolist() == [3.0, -2.0] and e[1, :2].tolist() == [-2.0, 3.0]


def test_greedy_picks_the_best_value_within_delta():
    ei = np.array([[0, 1], [1, 0]])
    def predict(e):  # best CIO 3 dB
        return np.stack([(e[:, 0] - 3.0) ** 2, np.zeros(2), np.zeros(2)], axis=1)

    new = greedy_update(np.zeros((2, 2)), ei, np.zeros((2, len(EDGE_FEATURES))), predict, lam=1.0, delta_db=2.0)
    assert new[0, 1] == 2.0 and new[1, 0] == 2.0  # 3 dB is out of reach, 2 dB is the closest allowed
    def flat(e):
        return np.zeros((2, 3))

    assert np.all(greedy_update(np.zeros((2, 2)), ei, np.zeros((2, 5)), flat, 1.0, 2.0) == 0.0)  # tie: no change


def test_pair_greedy_counts_the_reverse_edge():
    ei = np.array([[0, 1], [1, 0]])

    def predict(e):  # raising 0 -> 1 lowers its own too-late but adds more ping-pong on the reverse edge
        own = max(0.0, 1.0 - 0.3 * e[0, 0])
        return np.array([[own, 0.0, 0.0], [0.0, 0.0, 0.5 * max(0.0, e[0, 0])]])
    alone = greedy_update(np.zeros((2, 2)), ei, np.zeros((2, len(EDGE_FEATURES))), predict, 1.0, 2.0)
    paired = greedy_update(np.zeros((2, 2)), ei, np.zeros((2, len(EDGE_FEATURES))), predict, 1.0, 2.0, pair=True)
    assert alone[0, 1] == 2.0 and paired[0, 1] == 0.0


def test_empirical_bayes_rates_shrink_sparse_edges():
    from mro.cio_update import eb_rates
    x = np.array([0.0, 1.0, 50.0, 10.0])
    a = np.array([0.0, 1.0, 500.0, 500.0])
    r = eb_rates(x, a)
    pooled = 61.0 / 1001.0
    assert r[0] == pytest.approx(pooled)  # no attempts: the pooled rate
    assert abs(r[1] - pooled) < abs(1.0 - pooled)  # 1 of 1 is pulled hard towards the pool
    assert r[2] == pytest.approx(0.1, rel=0.05) and r[3] == pytest.approx(0.02, rel=0.2)  # well observed: near raw
    assert np.allclose(eb_rates(np.array([1.0, 1.0]), np.array([10.0, 10.0])), 0.1)  # no spread: all pooled


def test_greedy_reports_each_edges_predicted_gain():
    ei = np.array([[0, 1], [1, 0]])
    def predict(e):  # edge 0 -> 1 is best at 3 dB, edge 1 -> 0 at 0 dB
        return np.stack([(e[:, 0] - np.array([3.0, 0.0])) ** 2, np.zeros(2), np.zeros(2)], axis=1)

    new, gain = greedy_update(np.zeros((2, 2)), ei, np.zeros((2, len(EDGE_FEATURES))), predict, 1.0, 1.0,
                              return_gain=True)
    assert new[0, 1] == 1.0 and new[1, 0] == 0.0
    assert gain.tolist() == [9.0 - 4.0, 0.0]


def test_backoff_cut_keeps_the_moves_with_the_largest_gain():
    import sys
    sys.path.insert(0, "experiments/dirgnn")
    from loop import cut
    ei = np.array([[0, 0, 1, 2], [1, 2, 0, 0]])
    cio, cand = np.zeros((3, 3)), np.zeros((3, 3))
    cand[0, 1] = cand[0, 2] = cand[1, 0] = 1.0  # three moves; edge 2 -> 0 stays
    out = cut(cio, cand, ei, np.array([0.1, 0.5, 0.3, 0.0]))
    assert out[0, 2] == 1.0 and out[1, 0] == 1.0 and out[0, 1] == 0.0  # the top two (half of three, rounded up)


def test_sparse_set_comes_from_the_zero_setting_and_front_distance_interpolates_at_equal_handovers():
    import sys
    sys.path.insert(0, "experiments/dirgnn")
    from front import FRONT_HYS
    from kpi import SPARSE, sparse_sets
    from sparse_edges import front_distance
    attempts = np.array([[0, SPARSE - 1], [SPARSE, 0]])
    results = [{"label": "zero", "net": 7, "edge_attempts": attempts / 2} for _ in range(2)]
    results.append({"label": "dirgnn", "net": 7, "edge_attempts": attempts * 0})  # another method: ignored
    assert sparse_sets(results)[7].tolist() == [[True, True], [False, True]]
    # flat front: handovers fall from 60 to 0 as Hys_eff rises, sparse-edge problems rise from 0 to 6
    flat = {h: {7: {"handovers_per_run": 60 - 10 * h, "sparse_edge_per_run": h}} for h in FRONT_HYS}
    dirgnn = {7: {"handovers_per_run": 45.0, "sparse_edge_per_run": 1.0}}  # the front has 1.5 at 45 handovers
    assert front_distance(dirgnn, flat)[7] == pytest.approx(-0.5)
