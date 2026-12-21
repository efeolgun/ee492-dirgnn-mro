"""Handover decisions on made-up signal traces (received powers in dBm)."""
import numpy as np
import pytest

from mro.handover import HandoverDecider

ZERO = np.zeros((2, 2))


def run(decider, trace):
    """Feed a trace of [cell 0, cell 1] powers; return the steps where a handover happened."""
    out = []
    for t, rx in enumerate(trace):
        ho = decider.step(rx)
        if ho is not None:
            out.append((t, ho[0], ho[1]))
    return out


def crossing(steps=12):
    # Cell 0 falls 2 dB per step from -70, cell 1 rises 2 dB per step from -90:
    # they are equal at step 5, cell 1 is ahead by 2 dB per step after that.
    return [[-70.0 - 2 * t, -90.0 + 2 * t] for t in range(steps)]


def test_attaches_to_strongest_cell_first():
    d = HandoverDecider(ZERO)
    assert d.step([-90.0, -80.0]) is None
    assert d.serving == 1


def test_hands_over_at_first_step_neighbour_is_stronger_without_hys_or_ttt():
    # Step 5: equal (no handover, the condition is strict); step 6: +4 dB.
    assert run(HandoverDecider(ZERO), crossing()) == [(6, 0, 1)]


def test_time_to_trigger_delays_the_handover_by_k_steps():
    for k in range(4):
        assert run(HandoverDecider(ZERO, ttt_steps=k), crossing()) == [(6 + k, 0, 1)]


def test_hysteresis_delays_the_handover():
    # Neighbour ahead by 4 dB at step 6, 8 dB at step 7, 12 dB at step 8.
    assert run(HandoverDecider(ZERO, hys_db=5.0), crossing()) == [(7, 0, 1)]
    assert run(HandoverDecider(ZERO, hys_db=8.0), crossing()) == [(8, 0, 1)]


def test_positive_cio_hands_over_earlier_and_negative_later():
    cio_pos = np.array([[0.0, 4.0], [0.0, 0.0]])   # CIO(0 -> 1) = +4 dB
    cio_neg = np.array([[0.0, -4.0], [0.0, 0.0]])  # CIO(0 -> 1) = -4 dB
    # +4 dB: at step 4 the neighbour is 4 dB behind, -4 + 4 = 0, not > 0; step 5: 0 + 4 > 0.
    assert run(HandoverDecider(cio_pos), crossing()) == [(5, 0, 1)]
    # -4 dB: needs the neighbour more than 4 dB ahead: step 7 (+8 dB).
    assert run(HandoverDecider(cio_neg), crossing()) == [(7, 0, 1)]


def test_cio_is_directional():
    # CIO(1 -> 0) does not affect handovers from cell 0 to cell 1.
    cio = np.array([[0.0, 0.0], [6.0, 0.0]])
    assert run(HandoverDecider(cio), crossing()) == [(6, 0, 1)]


def test_ttt_counter_restarts_when_condition_stops_holding():
    # Neighbour ahead at steps 1, 2, then behind at 3, then ahead from 4 on.
    trace = [[-80, -85], [-80, -79], [-80, -79], [-80, -81], [-80, -79], [-80, -79], [-80, -79]]
    assert run(HandoverDecider(ZERO, ttt_steps=2), trace) == [(6, 0, 1)]


def test_hysteresis_stops_ping_pong_on_a_fluctuating_border():
    # The two cells swap places by 1 dB every step.
    trace = [[-80, -81] if t % 2 == 0 else [-81, -80] for t in range(10)]
    assert len(run(HandoverDecider(ZERO), trace)) == 9
    assert run(HandoverDecider(ZERO, hys_db=1.5), trace) == []


def test_ttt_stops_ping_pong_on_a_fluctuating_border():
    trace = [[-80, -81] if t % 2 == 0 else [-81, -80] for t in range(10)]
    assert run(HandoverDecider(ZERO, ttt_steps=1), trace) == []


def test_picks_the_largest_margin_when_several_neighbours_are_ready():
    d = HandoverDecider(np.zeros((3, 3)))
    d.step([-70.0, -90.0, -90.0])
    assert d.step([-80.0, -75.0, -72.0]) == (0, 2, 8.0)


def test_rejects_negative_or_fractional_ttt():
    with pytest.raises(ValueError):
        HandoverDecider(ZERO, ttt_steps=-1)
    with pytest.raises(ValueError):
        HandoverDecider(ZERO, ttt_steps=1.5)
