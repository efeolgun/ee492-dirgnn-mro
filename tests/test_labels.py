"""Radio link failures and the TS 36.300 failure types, on made-up cases and in the simulator."""
import pytest

from mro.labels import FAILURE_TYPES, RadioLinkMonitor, RlfConfig, classify_rlf
from mro.simulator import ChannelConfig, simulate

W = 5  # window_steps


def test_rlf_needs_rlf_steps_consecutive_steps_below_q_out():
    m = RadioLinkMonitor(RlfConfig(q_out_db=-8.0, rlf_steps=3, window_steps=W))
    trace = [-9, -9, -7, -9, -9, -9, -9, -9, -9]
    assert [m.step(x) for x in trace] == [False, False, False, False, False, True, False, False, True]


def test_value_equal_to_q_out_is_not_below():
    m = RadioLinkMonitor(RlfConfig(q_out_db=-8.0, rlf_steps=1, window_steps=W))
    assert m.step(-8.0) is False
    assert m.step(-8.01) is True


def test_config_needs_whole_steps():
    for bad in (0, -1, 1.5):
        with pytest.raises(ValueError):
            RlfConfig(q_out_db=-8.0, rlf_steps=bad, window_steps=W)
        with pytest.raises(ValueError):
            RlfConfig(q_out_db=-8.0, rlf_steps=2, window_steps=bad)


def test_too_late_rlf_without_a_recent_handover_and_reestablishment_elsewhere():
    assert classify_rlf(50, 1, 2, None, W) == ("too_late", (1, 2))
    assert classify_rlf(50, 1, 2, (40, 0, 1), W) == ("too_late", (1, 2))   # handover 10 steps ago


def test_too_early_rlf_soon_after_handover_and_back_to_the_source():
    assert classify_rlf(43, 1, 0, (40, 0, 1), W) == ("too_early", (0, 1))
    assert classify_rlf(45, 1, 0, (40, 0, 1), W) == ("too_early", (0, 1))  # window is inclusive


def test_wrong_cell_rlf_soon_after_handover_and_to_a_third_cell():
    assert classify_rlf(43, 1, 2, (40, 0, 1), W) == ("wrong_cell", (0, 1))


def test_coverage_rlf_when_the_user_comes_back_to_the_same_cell():
    assert classify_rlf(50, 1, 1, None, W) == ("coverage", None)
    assert classify_rlf(43, 1, 1, (40, 0, 1), W) == ("coverage", None)


LARGE = "mobile-large-central-v0"
CHANNEL = ChannelConfig(pathloss="hata-km", shadowing_std_db=6.0, metric="sinr", whole_map=True, vehicle_share=0.5)


def key(result):
    return [(e["step"], e["ue_id"], e["from_bs"], e["to_bs"]) for e in result.events]


def test_unreachable_threshold_gives_no_failures_and_the_same_handovers():
    off = simulate(LARGE, 42, 80, hys_db=3.0, channel=CHANNEL)
    on = simulate(LARGE, 42, 80, hys_db=3.0, channel=CHANNEL,
                  rlf=RlfConfig(q_out_db=-200.0, rlf_steps=1, window_steps=W))
    assert on.failures == [] and key(on) == key(off)


def test_failures_in_the_simulator_are_consistent():
    # A deliberately harsh threshold and a negative CIO everywhere, so that failures happen.
    import numpy as np

    res = simulate(LARGE, 42, 80, cio_db=np.full((13, 13), -6.0), hys_db=3.0, channel=CHANNEL,
                   rlf=RlfConfig(q_out_db=0.0, rlf_steps=2, window_steps=W))
    assert len(res.failures) > 0
    rows = {(r["step"], r["ue_id"]): r for r in res.user_steps}
    for f in res.failures:
        assert f["type"] in FAILURE_TYPES
        assert f["serving_sinr_db"] < 0.0
        row = rows[(f["step"], f["ue_id"])]
        assert row["rlf"] and row["serving_bs"] == f["reestablished_bs"]
        if f["type"] == "too_late":
            assert (f["edge_from"], f["edge_to"]) == (f["failed_bs"], f["reestablished_bs"])
        if f["type"] in ("too_early", "wrong_cell"):
            assert f["edge_to"] == f["failed_bs"]
            prior = [e for e in res.events if e["ue_id"] == f["ue_id"] and e["step"] <= f["step"]]
            assert prior[-1]["to_bs"] == f["failed_bs"] and f["step"] - prior[-1]["step"] <= W
    # Every user still has exactly one serving cell per step, and handovers follow the log.
    for e in res.events:
        prev = rows.get((e["step"] - 1, e["ue_id"]))
        if prev is not None:
            assert prev["serving_bs"] == e["from_bs"]
