"""Phase 2 channel model in the simulator: Phase 1 is reproduced when it is off, and each part works."""
import numpy as np
import pandas as pd
import pytest

from mro.radio import sinr_db
from mro.simulator import PHASE1, ChannelConfig, count_ping_pongs, simulate, vehicle_users

LARGE = "mobile-large-central-v0"
SMALL = "mobile-small-central-v0"
SWEEP = pd.read_csv("experiments/results/sweep_runs.csv")


def events_key(result):
    return [(e["step"], e["ue_id"], e["from_bs"], e["to_bs"]) for e in result.events]


@pytest.mark.parametrize("offset, hys, ttt, seed",
                         [(3, 0.0, 0, 42), (0, 3.0, 2, 45), (-6, 6.0, 0, 51), (6, 3.0, 0, 48)])
def test_default_channel_reproduces_the_milestone_1_sweep(offset, hys, ttt, seed):
    row = SWEEP[(SWEEP["mode"] == "all") & (SWEEP.offset_db == offset) & (SWEEP.hys_db == hys)
                & (SWEEP.ttt_steps == ttt) & (SWEEP.seed == seed)].iloc[0]
    res = simulate(LARGE, seed, 80, cio_db=np.full((13, 13), offset), hys_db=hys, ttt_steps=ttt)
    assert len(res.events) == row.handovers
    assert count_ping_pongs(res.events) == row.ping_pongs


def test_hata_in_km_shifts_every_link_by_the_same_constant_and_keeps_every_decision():
    # 3 x (44.9 - 6.55 log10 50) dB: log10(1000) = 3 times the Hata distance slope for 50 m masts.
    shift = 3 * (44.9 - 6.55 * np.log10(50.0))
    cio = np.zeros((13, 13))
    cio[0, 2] = 6.0
    for hys in (0.0, 3.0):
        old = simulate(LARGE, 42, 80, cio_db=cio, hys_db=hys)
        new = simulate(LARGE, 42, 80, cio_db=cio, hys_db=hys, channel=ChannelConfig(pathloss="hata-km"))
        assert events_key(new) == events_key(old)
        diff = [n["serving_snr_db"] - o["serving_snr_db"] for n, o in zip(new.user_steps, old.user_steps)]
        assert np.allclose(diff, shift, atol=1e-6)
    assert shift == pytest.approx(101.3, abs=0.05)


def test_sinr_by_hand():
    # Two equal cells and no noise: 0 dB each. A cell 10 dB above the other: +10 / -10 dB.
    assert np.allclose(sinr_db([-80.0, -80.0], -300.0), [0.0, 0.0])
    assert np.allclose(sinr_db([-70.0, -80.0], -300.0), [10.0, -10.0])
    # One cell and noise only: SINR is the SNR.
    assert np.allclose(sinr_db([-80.0], -90.0), [10.0])
    # Interference and noise add in mW: -80 dBm + -80 dBm = -76.99 dBm.
    assert sinr_db([-70.0, -80.0], -80.0)[0] == pytest.approx(10.0 - 10 * np.log10(2.0))


def test_sinr_ranks_cells_like_received_power():
    rng = np.random.default_rng(0)
    for _ in range(100):
        rx = rng.uniform(-110, -60, size=7)
        assert np.argsort(sinr_db(rx, -90.0)).tolist() == np.argsort(rx).tolist()


def test_whole_map_lets_users_reach_the_whole_large_layout():
    default = pd.DataFrame(simulate(LARGE, 42, 80).user_steps)
    whole = pd.DataFrame(simulate(LARGE, 42, 80, channel=ChannelConfig(whole_map=True)).user_steps)
    assert default.ue_x.max() <= 200 and default.ue_y.max() <= 200
    assert whole.ue_x.max() > 250 and whole.ue_y.max() > 250
    assert whole.ue_x.max() <= 300 and whole.ue_y.max() <= 300


def test_whole_map_changes_nothing_where_the_movement_area_was_already_the_map():
    # The small layout is 200 x 200, the size mobile-env builds the movement area from.
    whole = simulate(SMALL, 42, 60, channel=ChannelConfig(whole_map=True))
    assert events_key(whole) == events_key(simulate(SMALL, 42, 60))


def test_vehicle_group_is_fixed_per_seed_and_moves_at_its_speed():
    assert vehicle_users(30, 0.5, 42) == vehicle_users(30, 0.5, 42)
    assert len(vehicle_users(30, 0.5, 42)) == 15
    assert vehicle_users(30, 0.0, 42) == set()
    channel = ChannelConfig(whole_map=True, vehicle_share=0.5)
    us = pd.DataFrame(simulate(LARGE, 42, 80, channel=channel).user_steps).sort_values(["ue_id", "step"])
    us["moved"] = np.hypot(us.groupby("ue_id").ue_x.diff(), us.groupby("ue_id").ue_y.diff())
    vehicles = us[us.vehicle].moved.dropna()
    walkers = us[~us.vehicle].moved.dropna()
    assert us.groupby("ue_id").vehicle.first().sum() == 15
    # A step is at most the speed (less only when a waypoint is reached).
    assert vehicles.max() == pytest.approx(30.0 / 3.6) and walkers.max() == pytest.approx(1.5)
    assert (np.isclose(vehicles, 30.0 / 3.6)).mean() > 0.8


PHASE2_LIKE = ChannelConfig(pathloss="hata-km", shadowing_std_db=6.0, metric="sinr", filter_k=4,
                            whole_map=True, vehicle_share=0.5)


@pytest.fixture(scope="module")
def phase2_run():
    return simulate(LARGE, 42, 80, hys_db=3.0, channel=PHASE2_LIKE)


def test_with_the_full_channel_every_user_still_has_exactly_one_serving_cell(phase2_run):
    seen = set()
    serving = {}
    for row in phase2_run.user_steps:
        key = (row["step"], row["ue_id"])
        assert key not in seen
        seen.add(key)
        assert 0 <= row["serving_bs"] < 13
        serving[key] = row["serving_bs"]
    for ev in phase2_run.events:
        assert ev["from_bs"] != ev["to_bs"] and ev["a3_margin_db"] > 0
        assert serving[(ev["step"], ev["ue_id"])] == ev["to_bs"]


def test_shadowing_changes_the_decisions(phase2_run):
    no_shadow = simulate(LARGE, 42, 80, hys_db=3.0, channel=ChannelConfig(
        pathloss="hata-km", metric="sinr", filter_k=4, whole_map=True, vehicle_share=0.5))
    assert events_key(no_shadow) != events_key(phase2_run)


def test_phase1_constant_is_all_off():
    assert PHASE1 == ChannelConfig(pathloss="mobile-env", shadowing_std_db=0.0, metric="power", filter_k=0,
                                   whole_map=False, vehicle_share=0.0, pedestrian_speed_mps=1.5, step_s=1.0)
    with pytest.raises(ValueError):
        ChannelConfig(metric="rssi")
    with pytest.raises(ValueError):
        ChannelConfig(pathloss="free-space")



def test_hata_km_has_no_singularity_where_mobile_env_gives_distance_zero():
    from mobile_env.core.entities import UserEquipment

    from mro.radio import pathloss_db
    from mro.simulator import make_env

    env = make_env(LARGE, 42)
    core = env.unwrapped
    bs = core.stations[0]
    ue = UserEquipment(99, velocity=1.5, snr_tr=2e-8, noise=1e-9, height=1.5)
    ue.x, ue.y = bs.x + 0.4, bs.y + 0.7    # same 1 m square as the site after mobile-env's truncation
    assert bs.point.distance(ue.point) == 0.0
    assert core.channel.power_loss(bs, ue) < -400.0
    at_zero = pathloss_db(core, bs, ue, "hata-km")
    ue.x, ue.y = bs.x + 1.0, bs.y           # 1 m away
    assert at_zero == pytest.approx(pathloss_db(core, bs, ue, "hata-km"))
    assert 30.0 < at_zero < 40.0
    env.close()


def test_shorter_step_moves_users_less_per_step_and_episodes_can_be_longer():
    channel = ChannelConfig(whole_map=True, vehicle_share=0.5, step_s=0.2)
    us = pd.DataFrame(simulate(LARGE, 42, 400, channel=channel).user_steps).sort_values(["ue_id", "step"])
    assert us.step.max() == 399
    us["moved"] = np.hypot(us.groupby("ue_id").ue_x.diff(), us.groupby("ue_id").ue_y.diff())
    assert us[us.vehicle].moved.max() == pytest.approx(30.0 / 3.6 * 0.2)
    assert us[~us.vehicle].moved.max() == pytest.approx(1.5 * 0.2)


@pytest.mark.parametrize("whole_map, max_steps", [(False, 100), (True, 400)])
def test_advance_moves_users_exactly_like_stepping_mobile_env(whole_map, max_steps):
    from mro.simulator import advance, make_env

    a = make_env(LARGE, 43, whole_map, max_steps)
    b = make_env(LARGE, 43, whole_map, max_steps)
    for env in (a, b):
        for ue in env.unwrapped.users.values():
            ue.velocity = 30.0 / 3.6 * 0.2 if ue.ue_id % 2 else 1.5 * 0.2
    noop = np.zeros(a.unwrapped.NUM_USERS, dtype=int)
    for _ in range(max_steps + 5):
        _, _, _, truncated, _ = a.step(noop)
        done = advance(b.unwrapped)
        pa = [(u.ue_id, u.x, u.y) for u in a.unwrapped.active]
        pb = [(u.ue_id, u.x, u.y) for u in b.unwrapped.active]
        assert pa == pb and a.unwrapped.time == b.unwrapped.time and truncated == done
        if truncated:
            break
    assert truncated and a.unwrapped.time == max_steps


def test_distance_without_shapely_is_identical_to_mobile_env():
    from mobile_env.core.entities import UserEquipment

    from mro.radio import mobile_env_distance_m
    from mro.simulator import make_env

    env = make_env(LARGE, 42)
    rng = np.random.default_rng(0)
    ue = UserEquipment(99, velocity=1.5, snr_tr=2e-8, noise=1e-9, height=1.5)
    for _ in range(5000):
        ue.x, ue.y = rng.uniform(0, 300, size=2)
        for bs in env.unwrapped.stations.values():
            assert mobile_env_distance_m(bs, ue) == bs.point.distance(ue.point)
    env.close()


def test_umi_pathloss_follows_tr38901():
    from mro.radio import umi_nlos_pathloss_db
    # d2D 100 m: d3D = sqrt(100^2 + 8.5^2); PL' = 35.3 log10 d3D + 22.4 + 21.3 log10 2.5 (above PL_LOS here)
    d3 = np.hypot(100.0, 8.5)
    assert umi_nlos_pathloss_db(100.0, 2.5) == pytest.approx(35.3 * np.log10(d3) + 22.4 + 21.3 * np.log10(2.5))
    assert umi_nlos_pathloss_db(3.0, 2.5) == umi_nlos_pathloss_db(10.0, 2.5)  # 10 m lower limit
    assert umi_nlos_pathloss_db(200.0, 2.5) > umi_nlos_pathloss_db(100.0, 2.5)


def test_rsrq_range_and_load():
    from mro.radio import rsrq_db
    # one cell, no noise: -3 dB empty (2 of 12 REs), -10.8 dB at full load (12 of 12)
    assert np.isclose(rsrq_db([-80.0], -400.0, 0.0)[0], 10 * np.log10(1 / 2))
    assert np.isclose(rsrq_db([-80.0], -400.0, 1.0)[0], 10 * np.log10(1 / 12))
    # a neighbour's load lowers RSRQ but leaves the order of equal cells unchanged
    full, half = rsrq_db([-80.0, -80.0], -400.0, 1.0), rsrq_db([-80.0, -80.0], -400.0, [1.0, 0.5])
    assert np.all(half > full) and np.isclose(half[0], half[1])


def test_umi_los_probability_and_state_map():
    from mro.radio import umi_los_pathloss_db, umi_los_probability, umi_nlos_pathloss_db
    from mro.shadowing import UmiLosShadowing
    assert umi_los_probability(10.0) == 1.0 and umi_los_probability(18.0) == 1.0
    assert umi_los_probability(30.0) == pytest.approx(0.6 + np.exp(-30 / 36) * 0.4)
    assert umi_los_probability(60.0) == pytest.approx(0.3 + np.exp(-60 / 36) * 0.7)
    assert umi_nlos_pathloss_db(80.0, 2.5) >= umi_los_pathloss_db(80.0, 2.5)
    m = UmiLosShadowing(200, 200, [(0, 0)], 2.5, seed=7)
    assert m.los(5.0, 5.0)[0][0]  # within 18 m: always LOS
    at_60m = [UmiLosShadowing(120, 120, [(0, 0)], 2.5, seed=s).los(0.0, 60.0)[0][0] for s in range(60)]
    assert 0.25 < np.mean(at_60m) < 0.62  # Pr_LOS(60 m) = 0.43 over networks (binomial SE 0.064)
    values = [m.values_db(x, 100.0)[0] for x in (100.0, 101.0)]
    assert abs(values[1] - values[0]) < 8.0  # spatially consistent: no fresh draw per position
    with pytest.raises(ValueError):
        ChannelConfig(pathloss="umi_los", shadowing_std_db=4.0)
