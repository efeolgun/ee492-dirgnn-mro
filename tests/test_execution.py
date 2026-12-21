"""TR 36.839 radio link monitoring (T310 with Qin) and handover failures during the procedure."""
import dataclasses

import numpy as np
import pytest

from mro.fading import EPA, EVA, SAMPLE_S, UserFading, WAVELENGTH_M, window_times
from mro.labels import RadioLinkMonitor, RlfConfig
from mro.simulator import ChannelConfig, HandoverExecution, simulate

LARGE = "mobile-large-central-v0"
CHANNEL = ChannelConfig(pathloss="hata-km", shadowing_std_db=6.0, metric="sinr", filter_k=4, whole_map=True,
                        vehicle_share=0.5, step_s=0.2)
FADED = dataclasses.replace(CHANNEL, fast_fading=True)
T310 = RlfConfig(q_out_db=-8.0, rlf_steps=5, window_steps=5, q_in_db=-6.0)


def test_t310_starts_below_qout_stops_above_qin_and_expires():
    m = RadioLinkMonitor(T310)
    # starts at -9; -7 is between Qout and Qin, so T310 keeps running; expires 5 steps after it started
    assert [m.step(x) for x in [-9, -7, -7, -9, -7]] == [False] * 5
    assert m.running
    assert m.step(-7) is True and not m.running


def test_t310_stops_only_above_qin():
    m = RadioLinkMonitor(T310)
    assert [m.step(x) for x in [-9, -6.0, -7]] == [False, False, False]
    assert m.running  # -6.0 is not above Qin
    m.step(-5.9)
    assert not m.running


def test_qin_below_qout_is_rejected():
    with pytest.raises(ValueError):
        RlfConfig(q_out_db=-8.0, rlf_steps=5, window_steps=5, q_in_db=-9.0)


def test_fading_is_deterministic_and_has_unit_mean():
    f = UserFading(42, 3, 13, 3 / 3.6, vehicle=False)
    t = window_times(10, 0.2)
    assert t.shape == (20,) and t[0] == pytest.approx(2.0) and t[-1] == pytest.approx(2.19)
    assert np.array_equal(f.gains(t), UserFading(42, 3, 13, 3 / 3.6, vehicle=False).gains(t))
    assert not np.array_equal(f.gains(t), UserFading(43, 3, 13, 3 / 3.6, vehicle=False).gains(t))
    assert np.allclose(f.window_gains(10, 0.2), f.gains(t), rtol=1e-9, atol=1e-12)
    # mean 1 over many independent links (fading leaves the mean power unchanged)
    g = np.concatenate([UserFading(1, u, 13, 30 / 3.6, vehicle=True).gains(np.arange(0, 20, 0.5)).ravel()
                        for u in range(40)])
    assert g.mean() == pytest.approx(1.0, abs=0.03)


def test_fading_profiles_match_ts36101():
    # TS 36.101 Table B.2.1-1: r.m.s. delay spread EPA 43 ns, EVA 357 ns
    for (delays, powers), rms in ((EPA, 43e-9), (EVA, 357e-9)):
        p = 10 ** (np.array(powers) / 10)
        p = p / p.sum()
        tau = np.array(delays) * 1e-9
        spread = np.sqrt((p * tau ** 2).sum() - (p * tau).sum() ** 2)
        assert spread == pytest.approx(rms, rel=0.02)


def test_fading_decorrelates_over_the_coherence_time():
    # Clarke: the gain of one tap decorrelates after about 0.4 / f_D; a walker at 3 km/h has
    # f_D = 7 Hz, so 10 ms samples are strongly correlated and samples 1 s apart are not
    f = UserFading(7, 0, 200, 3 / 3.6, vehicle=False)
    g = f.gains(np.array([0.0, SAMPLE_S, 1.0]))
    corr = np.corrcoef(g)
    assert corr[0, 1] > 0.9 and abs(corr[0, 2]) < 0.3
    assert 3 / 3.6 / WAVELENGTH_M == pytest.approx(6.95, abs=0.01)


def test_fast_fading_needs_200_ms_steps():
    with pytest.raises(ValueError):
        ChannelConfig(step_s=1.0, fast_fading=True)


def test_qin_window_is_used_to_stop_t310():
    m = RadioLinkMonitor(T310)
    m.step(-9.0)
    assert m.running
    m.step(-7.0, qin_sinr_db=-5.0)  # 200 ms mean between Qout and Qin, last 100 ms above Qin
    assert not m.running


def test_execution_needs_rlf():
    with pytest.raises(ValueError):
        simulate(LARGE, 42, 20, channel=CHANNEL, execution=HandoverExecution())


def test_handover_failures_with_fading_are_labelled_and_consistent():
    cio = np.full((13, 13), 6.0)
    res = simulate(LARGE, 42, 200, cio_db=cio, hys_db=3.0, channel=FADED, rlf=T310, execution=HandoverExecution())
    state3 = [h for h in res.handover_failures if h["state"] == 3]
    during = [f for f in res.failures if f["during_handover"]]
    assert len(state3) == len(during) > 0
    assert any(f["type"] == "too_early" for f in during)
    for h, f in zip(state3, during):
        assert (h["step"], h["ue_id"]) == (f["step"], f["ue_id"])
        assert f["failed_bs"] == h["to_bs"] and f["last_ho_from"] == h["from_bs"]
        if f["type"] == "too_early":
            assert f["reestablished_bs"] == h["from_bs"]


def test_execution_that_never_fails_changes_nothing():
    never = RlfConfig(q_out_db=-200.0, rlf_steps=5, window_steps=5, q_in_db=-200.0)
    plain = simulate(LARGE, 42, 100, hys_db=3.0, channel=CHANNEL, rlf=never)
    checked = simulate(LARGE, 42, 100, hys_db=3.0, channel=CHANNEL, rlf=never, execution=HandoverExecution())
    assert checked.handover_failures == [] and checked.failures == []
    assert [(e["step"], e["ue_id"], e["to_bs"]) for e in plain.events] == \
           [(e["step"], e["ue_id"], e["to_bs"]) for e in checked.events]


def test_state2_failure_keeps_the_user_on_the_source():
    res = simulate(LARGE, 42, 100, hys_db=3.0, channel=CHANNEL, rlf=T310, execution=HandoverExecution())
    state2 = [h for h in res.handover_failures if h["state"] == 2]
    assert state2
    serving = {(u["step"], u["ue_id"]): u["serving_bs"] for u in res.user_steps}
    events = {(e["step"], e["ue_id"]) for e in res.events}
    for h in state2:
        assert (h["step"], h["ue_id"]) not in events
        rlf_now = any(f["step"] == h["step"] and f["ue_id"] == h["ue_id"] for f in res.failures)
        if not rlf_now:
            assert serving[(h["step"], h["ue_id"])] == h["from_bs"]


def test_state3_check_sees_the_same_interference_as_the_measurements(monkeypatch):
    """Every SINR of a step, the state-3 end-of-execution one included, uses the positive control's interference
    weights (gap review G6: the state-3 call once used the load alone)."""
    from mro import simulator
    seen = []
    real = simulator.sinr_db_samples

    def spy(samples, noise, interference):
        seen.append(np.asarray(interference, dtype=float).max())
        return real(samples, noise, interference)

    monkeypatch.setattr(simulator, "sinr_db_samples", spy)
    boosted = dataclasses.replace(FADED, interference_boost_db=6.0, interference_boost_cells=3)
    res = simulate(LARGE, 42, 200, cio_db=np.full((13, 13), 6.0), hys_db=3.0, channel=boosted, rlf=T310,
                   execution=HandoverExecution())
    assert any(h["state"] == 3 for h in res.handover_failures)
    assert min(seen) == pytest.approx(10 ** 0.6)


def test_t310_triggered_at_the_decision_step_is_a_state2_failure():
    """TR 36.839 Definition 3, "has been triggered or is running" (definition audit, run register R80): by default a handover
    decided on a step whose source SINR is below Qout is a state-2 failure; the old order let it through."""
    plain = simulate(LARGE, 42, 100, hys_db=3.0, channel=CHANNEL, rlf=T310,
                     execution=HandoverExecution(t310_triggered_counts=False))
    strict = simulate(LARGE, 42, 100, hys_db=3.0, channel=CHANNEL, rlf=T310, execution=HandoverExecution())

    def state2(r):
        return {(h["step"], h["ue_id"], h["from_bs"]) for h in r.handover_failures if h["state"] == 2}

    new = sorted(state2(strict) - state2(plain))
    assert new
    step, ue, source = new[0]
    # the two runs agree until then, and there the default rule let the handover through

    def before(r):
        return [(e["step"], e["ue_id"], e["to_bs"]) for e in r.events if e["step"] < step]

    assert before(plain) == before(strict)
    assert any(e["step"] == step and e["ue_id"] == ue and e["from_bs"] == source for e in plain.events)
    # the strict rule kept the user on the source, whose SINR on that step is below Qout
    rec = next(u for u in strict.user_steps if u["step"] == step and u["ue_id"] == ue)
    assert rec["serving_bs"] == source and rec["serving_sinr_db"] < T310.q_out_db
