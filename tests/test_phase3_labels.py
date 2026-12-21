"""The Phase 3 label fixes (17.11.2026 review) and the network / traffic seed split."""
import dataclasses
import pathlib
import sys

import numpy as np
import pandas as pd
import pytest

import mro.simulator as simulator
from mro.fading import SAMPLE_S, UserFading
from mro.labels import classify_rlf
from mro.radio import noise_dbm, received_power_dbm, sinr_db_samples
from mro.shadowing import ShadowingMap
from mro.simulator import HandoverExecution, make_env, simulate

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments"))
from failure_model import MODELS, PHASE3_WINDOW_STEPS, run as failure_model_run  # noqa: E402

LARGE = "mobile-large-central-v0"
CH, RLF, EX, PP = MODELS["phase3"]


def test_phase3_model_values():
    assert CH.metric == "power" and CH.fast_fading and CH.vehicle_share == 0.2 and CH.step_s == 0.2
    assert RLF.window_steps == PHASE3_WINDOW_STEPS == 15 and RLF.rlf_steps == 5  # 3 s window, T310 1 s
    assert EX.state3_samples == 20 and EX.state3_samples * SAMPLE_S == pytest.approx(0.2)
    for name in ("tr36839", "tr36839_ff", "tr36839_ff_cars0", "tr36839_ff_cars50"):
        assert MODELS[name][2].state3_samples == 1 and MODELS[name][1].window_steps == 5


def test_state3_samples_must_be_positive_whole():
    with pytest.raises(ValueError):
        HandoverExecution(state3_samples=0)


def test_first_models_reproduce_the_saved_failure_model_runs():
    saved = pd.read_csv(ROOT / "experiments" / "results" / "failure_model" / "runs.csv")
    row = saved[(saved.model == "tr36839_ff") & (saved.metric == "power") & (saved.offset_db == 6)
                & (saved.ttt_steps == 2) & (saved.seed == 42)].iloc[0]
    new = failure_model_run(("tr36839_ff", "power", 6, (3.0, 2), 42))
    for key in ("handovers", "too_late", "too_early", "wrong_cell", "coverage", "hof_state3", "ping_pongs"):
        assert new[key] == row[key], key


def test_window_longer_than_t310_labels_a_return_to_the_source_too_early():
    # handover 3 -> 4 at step 100, RLF in 4 at step 108 (1.6 s later), back on 3
    last = (100, 3, 4)
    assert classify_rlf(108, 4, 3, last, window_steps=5) == ("too_late", (4, 3))
    assert classify_rlf(108, 4, 3, last, window_steps=15) == ("too_early", (3, 4))
    assert classify_rlf(116, 4, 3, last, window_steps=15) == ("too_late", (4, 3))


def test_network_seed_fixes_the_shadowing_and_the_traffic_seed_the_users(monkeypatch):
    seen = []
    real = simulator.ShadowingMap

    def spy(w, h, n, std, dcorr, seed, **options):
        seen.append(seed)
        return real(w, h, n, std, dcorr, seed, **options)

    monkeypatch.setattr(simulator, "ShadowingMap", spy)
    ch = dataclasses.replace(CH, fast_fading=False)
    a = simulate(LARGE, 7, 30, hys_db=3.0, channel=ch, network_seed=100)
    b = simulate(LARGE, 8, 30, hys_db=3.0, channel=ch, network_seed=100)
    c = simulate(LARGE, 7, 30, hys_db=3.0, channel=ch, network_seed=101)
    d = simulate(LARGE, 7, 30, hys_db=3.0, channel=ch)
    assert seen == [100, 100, 101, 7]
    pos = lambda r: [(u["ue_id"], u["ue_x"], u["ue_y"]) for u in r.user_steps]  # noqa: E731
    assert pos(a) == pos(c) == pos(d) and pos(a) != pos(b)
    assert [u["serving_snr_db"] for u in a.user_steps] != [u["serving_snr_db"] for u in c.user_steps]


def test_state3_check_uses_the_200_ms_filtered_target_sinr():
    """Recompute the state-3 check of every handover independently from the logged positions."""
    net, seed, steps = 100, 3, 150
    res = simulate(LARGE, seed, steps, cio_db=np.full((13, 13), 6.0), hys_db=3.0, channel=CH, rlf=RLF, execution=EX,
                   network_seed=net)
    env = make_env(LARGE, seed, CH.whole_map, steps)
    core = env.unwrapped
    stations = sorted(core.stations.values(), key=lambda bs: bs.bs_id)
    shadow = ShadowingMap(core.width, core.height, 13, CH.shadowing_std_db, CH.shadowing_dcorr_m, net)
    where = {(u["step"], u["ue_id"]): u for u in res.user_steps}
    failed = {(h["step"], h["ue_id"]) for h in res.handover_failures if h["state"] == 3}
    checked = 0
    for ev in res.events:
        u = where[(ev["step"], ev["ue_id"])]
        ue = core.users[ev["ue_id"]]
        ue.x, ue.y = u["ue_x"], u["ue_y"]
        rx = received_power_dbm(core, stations, ue, CH.pathloss, shadow.values_db(ue.x, ue.y))
        speed = CH.vehicle_speed_mps if u["vehicle"] else CH.pedestrian_speed_mps
        fading = UserFading(seed, ev["ue_id"], 13, speed, u["vehicle"])
        t_end = (ev["step"] + 1) * 0.2 + 0.050 + 0.040
        times = t_end - SAMPLE_S * np.arange(20)[::-1]
        assert times[-1] == pytest.approx(t_end) and times[-1] - times[0] == pytest.approx(0.19)
        target = sinr_db_samples(rx + 10 * np.log10(fading.gains(times)), noise_dbm(ue))[:, ev["to_bs"]].mean()
        assert (target < RLF.q_out_db) == ((ev["step"], ev["ue_id"]) in failed)
        checked += 1
    env.close()
    assert checked > 50 and failed
