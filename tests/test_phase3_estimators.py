"""Phase 3 estimators: line graph links, decisions on predicted counts, empirical Bayes shrinkage."""
import pathlib
import sys

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "phase3"))
import estimators as E  # noqa: E402


def test_line_graph_link_types():
    # relations: a = 0->1, b = 1->0, c = 0->2, d = 2->1, e = 1->2
    src = np.array([0, 1, 0, 2, 1])
    dst = np.array([1, 0, 2, 1, 2])
    ei, et = E.line_graph(src, dst)
    links = {(int(b), int(a)): int(t) for (b, a), t in zip(ei.t().tolist(), et.tolist())}  # (from, to): type
    assert links[(1, 0)] == 0            # 1->0 is the reverse of 0->1
    assert links[(2, 0)] == 1            # 0->2 leaves the same cell as 0->1
    assert links[(3, 0)] == 2            # 2->1 enters the same cell as 0->1
    assert links[(4, 0)] == 3            # 1->2 continues 0->1
    assert links[(1, 2)] == 4            # 1->0 leads into 0->2
    assert (0, 0) not in links
    _, et_untyped = E.line_graph(src, dst, typed=False)
    assert set(et_untyped.tolist()) == {0} and len(et_untyped) == len(et)


def test_decisions_apply_the_rule_to_predicted_long_run_counts():
    # rates per user-minute: L, E, A, events; exposure 100 user-minutes
    rates = np.array([[0.2, 0.0, 1.0, 0.2],     # d = 0.2 > 1%, 20 events -> +1
                      [0.0, 0.2, 1.0, 0.2],     # -> -1
                      [0.005, 0.0, 1.0, 0.2],   # d = 0.5%: dead band -> 0
                      [0.2, 0.0, 1.0, 0.04]])   # 4 events < 5 -> 0
    assert E.decisions(rates, 100.0, 5).tolist() == [1, -1, 0, 0]


def test_empirical_bayes_shrinks_toward_the_network_ratio():
    n = 3
    counts = {k: np.zeros((n, n), dtype=int) for k in E.COUNTS}
    counts["handovers"][0, 1] = 1
    counts["too_late"][0, 1] = 1     # 1 late in 2 attempts
    counts["handovers"][1, 2] = 98   # a busy edge with no problems
    obs = {"counts": counts, "user_minutes": 10.0}
    s = {"obs": obs, "src": np.array([0, 1]), "dst": np.array([1, 2])}
    out = E.eb_rates(s, {"late": 10.0, "early": 10.0})
    p = 1 / 100   # network-wide late ratio: 1 late in 100 attempts
    ratio_late = out[:, 0] / out[:, 2]
    assert ratio_late[0] == pytest.approx((1 + 10 * p) / (2 + 10))
    assert ratio_late[1] == pytest.approx((0 + 10 * p) / (98 + 10))
    raw = E.raw_rates(s)
    assert raw[0, 0] / raw[0, 2] == pytest.approx(0.5)


def test_score_counts_agreement_and_wrong_direction():
    out = E.score([np.array([1, 0, -1, 1])], [np.array([1, 0, 1, 0])])
    assert out["agreement"] == 0.5 and out["wrong_direction"] == 0.25
    assert out["recall_moves"] == 0.5 and out["moves_where_truth_stays"] == 0.5
