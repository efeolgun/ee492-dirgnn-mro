"""L3 filter (Eq. 3) on made-up measurement traces."""
import numpy as np
import pytest

from mro.l3filter import FILTER_COEFFICIENTS, L3Filter, filter_weight


def test_weight_follows_eq_3():
    assert filter_weight(0) == 1.0
    assert filter_weight(4) == 0.5
    assert filter_weight(8) == 0.25
    for k in FILTER_COEFFICIENTS:
        assert filter_weight(k) == pytest.approx(1.0 / 2.0 ** (k / 4.0))


def test_only_filter_coefficient_values_are_allowed():
    for k in (-1, 10, 12, 20, 2.5):
        with pytest.raises(ValueError):
            filter_weight(k)


def test_first_measurement_is_passed_through():
    f = L3Filter(8)
    assert np.array_equal(f.step([-80.0, -95.0]), [-80.0, -95.0])


def test_k_0_is_no_filtering():
    f = L3Filter(0)
    trace = [[-80.0, -90.0], [-70.0, -100.0], [-85.0, -60.0]]
    for m in trace:
        assert np.array_equal(f.step(m), m)


def test_recursion_by_hand_for_k_4():
    # a = 0.5: F1 = -80, F2 = 0.5(-80) + 0.5(-70) = -75, F3 = 0.5(-75) + 0.5(-90) = -82.5
    f = L3Filter(4)
    out = [float(f.step([m])[0]) for m in (-80.0, -70.0, -90.0)]
    assert out == [-80.0, -75.0, -82.5]


def test_step_response_closes_the_gap_by_1_minus_a_each_step():
    # After a 10 dB jump, the remaining gap is 10 (1 - a)^n after n steps.
    k = 8
    a = filter_weight(k)
    f = L3Filter(k)
    f.step([0.0])
    for n in range(1, 10):
        assert f.step([10.0])[0] == pytest.approx(10.0 - 10.0 * (1 - a) ** n)


def test_larger_k_smooths_more():
    rng = np.random.default_rng(0)
    trace = rng.normal(-80.0, 6.0, size=(200, 1))
    spread = []
    for k in (0, 4, 8, 13):
        f = L3Filter(k)
        out = np.array([f.step(m)[0] for m in trace])
        spread.append(out[50:].std())
    assert spread == sorted(spread, reverse=True)


def test_returned_values_are_copies():
    f = L3Filter(4)
    out = f.step([-80.0])
    out[0] = 0.0
    assert f.step([-80.0])[0] == -80.0
