"""Pins for result-producing code that the suite did not guard (check_audit_0912: mutations R3, R5, R6, R10 of
tools/check_all.sh passed all 294 tests). Each test pins one definition with hand-computed values."""
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
for sub in ("experiments/dirgnn", "experiments/phase3", "experiments", ""):
    sys.path.insert(0, str(ROOT / sub))

import common as C  # noqa: E402


def test_problems_are_the_five_counted_types():
    """R3: problems = too-late + too-early + wrong-cell + ping-pong + HOF on target (score composition); state-2/3 HOFs
    and coverage RLFs are reported but not added."""
    counts = {k: np.array([0]) for k in C.COUNTS}
    counts.update(too_late=np.array([1]), too_early=np.array([2]), wrong_cell=np.array([4]), ping_pong=np.array([8]),
                  handovers=np.array([40]))
    rec = {"counts": counts, "hof_state2": 32, "hof_state3": 64, "hof_on_target": 16, "coverage_rlf": 128,
           "user_minutes": 31.0}
    t = C.totals(rec)
    assert t["problems"] == 1 + 2 + 4 + 8 + 16
    assert t["problem_rate"] == 31 / 31.0


def test_holm_adjusted_p_values():
    """R5: Holm step-down with monotone adjusted values (hand-computed)."""
    import stats
    adj = stats.holm(np.array([0.01, 0.04, 0.03]))
    assert np.allclose(adj, [0.03, 0.06, 0.06])


def test_front_distance_is_problems_minus_front():
    """R6: a run above its network's flat front has a positive distance, below it a negative one."""
    import front
    flat = {}
    for i, h in enumerate(front.FRONT_HYS):
        flat[h, "handovers"] = [10.0 * (i + 1)]
        flat[h, "problems"] = [5.0]
    d, outside = front.own_front_distance(flat, problems=[7.0], handovers=[15.0])
    assert d == [2.0] and outside == 0
    d, _ = front.own_front_distance(flat, problems=[4.0], handovers=[15.0])
    assert d == [-1.0]


def test_backtest_classes():
    """R10: an interval under 0 is 'below', over 0 'above', across 0 'n.s.'."""
    import backtest_table as B
    assert B.cls([-1.0, -2.0, -0.1]) == "below"
    assert B.cls([1.0, 0.1, 2.0]) == "above"
    assert B.cls([0.5, -0.2, 1.2]) == "n.s."
    assert B.cls([-0.5, -1.2, 0.2]) == "n.s."
    assert B.cls([0.0, 0.0, 0.0]) == "zero (no information)"
