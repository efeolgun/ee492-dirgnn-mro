"""Graph, features and labels of the Dir-GNN draft (mro/dirgnn/sample.py) and its simulation model."""
import dataclasses
import pathlib
import sys
from types import SimpleNamespace

import numpy as np
import pytest

from mro.cio_update import edge_counts
from mro.dirgnn.sample import (EDGE_FEATURES, LABELS, NODE_FEATURES, assemble, attempts, crossing_sinr, crossings,
                               edge_features,
                               label_matrix, make_sample, neighbour_edges, node_features)
from mro.simulator import simulate

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments"))
from failure_model import MODELS  # noqa: E402

LARGE = "mobile-large-central-v0"
CH, RLF, EX, PP = MODELS["dirgnn"]


def run(cio=None, steps=150, channel=CH, seed=10050, net=100):
    return simulate(LARGE, seed, steps, cio_db=cio, hys_db=2.0, ttt_steps=0, channel=channel, rlf=RLF,
                    execution=EX, network_seed=net)


def step(ue, best, speed=1.0, serving=0, vehicle=False):
    return {"ue_id": ue, "measured_best_bs": best, "speed_mps": speed, "serving_bs": serving, "vehicle": vehicle}


def test_dirgnn_model_values():
    assert not CH.fast_fading and CH.metric == "power" and CH.filter_k == 4 and CH.step_s == 0.2
    assert RLF.window_steps == 15 and RLF.rlf_steps == 5  # T_early 3 s, longer than T310 1 s (R79)
    assert PP == 4  # ping-pong: back within less than 1 s
    assert CH.vehicle_share == 0.0  # pedestrians only
    assert CH == dataclasses.replace(MODELS["phase3"][0], fast_fading=False, vehicle_share=0.0)


def test_crossings_do_not_depend_on_the_cios():
    rng = np.random.default_rng(0)
    cio = rng.choice([-6.0, -3.0, 0.0, 3.0, 6.0], size=(13, 13))
    a, b = run(), run(cio)
    assert [e["to_bs"] for e in a.events] != [e["to_bs"] for e in b.events]  # the CIOs do change the handovers
    def key(r):
        return [(u["step"], u["ue_id"], u["measured_best_bs"], u["speed_mps"]) for u in r.user_steps]

    assert key(a) == key(b)


def test_measured_best_is_the_raw_best_without_filter():
    r = run(channel=dataclasses.replace(CH, filter_k=0), steps=60)
    assert all(u["measured_best_bs"] == u["best_bs"] for u in r.user_steps)


def test_speeds_are_the_two_groups():
    r = run(steps=5, channel=dataclasses.replace(CH, vehicle_share=0.2))
    assert {round(u["speed_mps"], 9) for u in r.user_steps} == {round(CH.pedestrian_speed_mps, 9),
                                                               round(CH.vehicle_speed_mps, 9)}
    assert all((u["speed_mps"] == CH.vehicle_speed_mps) == u["vehicle"] for u in r.user_steps)
    assert not any(u["vehicle"] for u in run(steps=5).user_steps)


def test_attempts_count_handovers_and_state2_only():
    res = SimpleNamespace(events=[{"from_bs": 0, "to_bs": 1}, {"from_bs": 0, "to_bs": 1}],
                          handover_failures=[{"from_bs": 1, "to_bs": 2, "state": 2},
                                             {"from_bs": 2, "to_bs": 0, "state": 3}])
    a = attempts(3, res)
    assert a[0, 1] == 2 and a[1, 2] == 1 and a.sum() == 3


def test_neighbour_edges():
    a = np.array([[5, 1, 0], [0, 0, 2], [3, 0, 0]])
    assert neighbour_edges(a).tolist() == [[0, 1, 2], [1, 2, 0]]


def test_crossings_and_features_by_hand():
    # user 1: cells 0 0 1 1 0 at 2 m/s; user 2 (vehicle): cells 2 2 2 0 0 at 8 m/s
    steps = []
    for t, (a, b) in enumerate(zip([0, 0, 1, 1, 0], [2, 2, 2, 0, 0])):
        steps.append(step(1, a, 2.0, serving=0))
        steps.append(step(2, b, 8.0, serving=2 if t < 4 else 0, vehicle=True))
    count, speed = crossings(3, steps)
    assert count.tolist() == [[0, 1, 0], [1, 0, 0], [1, 0, 0]]
    assert speed[0, 1] == 2.0 and speed[2, 0] == 8.0
    x = node_features(3, steps, count, step_s=0.2)
    assert x.shape == (3, len(NODE_FEATURES))
    # load: cell 0 serves 5 + 1 of 10 user-steps, cell 2 serves 4
    assert x[:, 0].tolist() == pytest.approx([0.6, 0.0, 0.4])
    assert x[0, 1] == pytest.approx((5 * 2 + 8) / 6) and x[2, 1] == 8.0
    assert x[0, 2] == pytest.approx(1 / 6) and x[2, 2] == 1.0
    # dwell: cell 0 strongest 5 user-steps (1 s), 1 exit; cell 2: 3 steps, 1 exit; cell 1: 2 steps, 1 exit
    assert x[:, 3].tolist() == pytest.approx([1.0, 0.4, 0.6])
    assert x[:, 4].tolist() == pytest.approx([0.0, 0.0, 0.0])  # one next cell each


def test_crossing_sinr_is_the_source_cells_sinr_before_the_change():
    # user 1: strongest 0 0 1 1 0 with SINR 5 6 7 8 9 dB; user 2: 2 2 0 with 1 2 3 dB
    steps = [dict(step(1, b), measured_best_sinr_db=s) for b, s in zip([0, 0, 1, 1, 0], [5.0, 6, 7, 8, 9])]
    steps += [dict(step(2, b), measured_best_sinr_db=s) for b, s in zip([2, 2, 0], [1.0, 2, 3])]
    total = crossing_sinr(3, steps)
    assert total[0, 1] == 6.0 and total[1, 0] == 8.0 and total[2, 0] == 2.0 and total.sum() == 16.0


def test_rsrq_feature_set_appends_the_mean_crossing_sinr():
    sys.path.insert(0, str(ROOT / "experiments" / "dirgnn"))
    import data as D
    try:
        D.setup("dirgnn", "attempts", "rsrq")
        assert D.EXTRA_EDGE == 1 and D.RESULTS.name == "features_rsrq"
        r = run(steps=100)
        rec = {"x": None, "cio": np.zeros((13, 13)), "counts": edge_counts(13, r.events, r.failures, PP),
               **D.dirgnn_inputs(r)}
        g = neighbour_edges(rec["crossings"] + rec["crossings"].T)
        s = D.sample(rec, g)
        i, j = g
        assert s.edge_attr.shape == (g.shape[1], len(EDGE_FEATURES) + 1)
        f = rec["crossings"][i, j]
        assert np.allclose(s.edge_attr[f > 0, -1], rec["crossing_sinr"][i, j][f > 0] / f[f > 0])
        assert np.all(s.edge_attr[f == 0, -1] == 0.0)
    finally:
        D.setup()


def test_entropy_of_the_next_cell():
    count = np.array([[0, 1, 1], [0, 0, 0], [0, 0, 0]])
    x = node_features(3, [step(1, 0)], count, step_s=0.2)
    assert x[0, 4] == pytest.approx(np.log(2)) and x[1, 4] == 0.0


def test_edge_features():
    ei = np.array([[0, 1], [1, 0]])
    cio = np.array([[0.0, 3.0], [-2.0, 0.0]])
    count = np.array([[0, 4], [2, 0]])
    speed = np.array([[0.0, 12.0], [0.0, 0.0]])
    e = edge_features(ei, cio, count, speed)
    assert e.shape == (2, len(EDGE_FEATURES))
    assert e[0].tolist() == [3.0, -2.0, 4.0, 1.0, 3.0]
    assert e[1].tolist() == [-2.0, 3.0, 2.0, 1.0, 0.0]


def test_edge_labels_by_hand():
    events = [{"ue_id": 1, "step": 10, "from_bs": 0, "to_bs": 1},
              {"ue_id": 1, "step": 12, "from_bs": 1, "to_bs": 0}]   # ping-pong on (0, 1)
    failures = [{"type": "too_late", "edge_from": 1, "edge_to": 2, "reestablished_bs": 2},
                {"type": "too_early", "edge_from": 0, "edge_to": 1, "reestablished_bs": 0},
                {"type": "wrong_cell", "edge_from": 0, "edge_to": 1, "reestablished_bs": 2},
                {"type": "too_late", "edge_from": 2, "edge_to": 1, "reestablished_bs": 1},  # not an edge
                {"type": "coverage", "edge_from": None, "edge_to": None, "reestablished_bs": 0}]
    labels = label_matrix(edge_counts(3, events, failures, ping_pong_steps=4))
    s = assemble(np.array([[0, 1], [1, 2]]), np.zeros((3, len(NODE_FEATURES))), np.zeros((3, 3)),
                 np.zeros((3, 3)), np.zeros((3, 3)), labels)
    assert s.y.tolist() == [[0, 2, 1], [1, 0, 0]]
    assert s.off_graph == 1


def test_sample_of_a_run():
    r = run(steps=400)
    edges = neighbour_edges(attempts(13, r))
    s = make_sample(r, edges, PP, CH.step_s)
    m = edges.shape[1]
    assert s.x.shape == (13, len(NODE_FEATURES)) and s.edge_attr.shape == (m, len(EDGE_FEATURES))
    c = edge_counts(13, r.events, r.failures, PP)
    assert s.y.shape == (m, len(LABELS))
    assert s.y.sum() + s.off_graph == sum(c[k].sum() for k in ("too_late", "too_early", "wrong_cell", "ping_pong"))
    assert s.x[:, 0].sum() == pytest.approx(1.0)
    assert np.all(s.edge_attr[:, :2] == 0.0)


def test_crossing_sinr_does_not_depend_on_the_offsets_at_full_load():
    """Leakage check of the RSRQ-like feature: at full load the SINR of each cell and the offset-free strongest cell do
    not depend on W, so the feature cannot carry the handover or failure outcome of the offsets."""
    from mro.dirgnn.sample import crossing_sinr
    from mro.simulator import ChannelConfig, simulate
    ch = ChannelConfig(step_s=0.2, pathloss="hata-km", shadowing_std_db=6.0)
    runs = [simulate("mobile-large-central-v0", 11, 150, cio_db=np.full((13, 13), w), hys_db=3.0, channel=ch,
                     network_seed=100) for w in (0.0, 3.0)]
    assert len(runs[0].events) != len(runs[1].events)
    a, b = (crossing_sinr(13, r.user_steps) for r in runs)
    assert np.array_equal(a, b)


def test_per_cell_setting_rows_and_columns():
    sys.path.insert(0, str(ROOT / "experiments" / "dirgnn"))
    import data as D
    from per_cell import front_distance, per_cell_setting
    from screen import H_EFF
    per = {h: np.zeros((10, D.N, D.N)) for h in H_EFF}
    per[1][:5, 0, 2] = 3.0  # problems on edge 0 -> 2 at h = 1 on the selection runs: cell 0 (row) and 2 (column)
    per[2][:5, 0, 2] = 1.0
    rows, cols = per_cell_setting(per, 1, "row"), per_cell_setting(per, 1, "column")
    assert rows[0] != 1 and cols[2] != 1 and rows[2] == 1 and cols[0] == 1
    assert np.all(np.delete(rows, 0) == 1) and np.all(np.delete(cols, 2) == 1)
    assert front_distance(4.0, 15.0, [(10.0, 6.0), (20.0, 2.0)]) == 0.0
    assert front_distance(4.0, 25.0, [(10.0, 6.0), (20.0, 2.0)]) is None
