import dataclasses

import numpy as np
import pytest

from mro.fading import EPA, TUX, window_n_eff
from mro.simulator import ChannelConfig, power_plan_db, simulate, window_fading_db

ENV = "mobile-small-central-v0"


def test_n_eff_of_one_flat_tap_at_rest_is_the_number_of_receive_antennas():
    flat = ([0], [0.0])
    assert window_n_eff(0.0, flat, 1) == pytest.approx(1.0)
    assert window_n_eff(0.0, flat, 2) == pytest.approx(2.0)


def test_n_eff_grows_with_speed_and_delay_spread():
    assert window_n_eff(6 / 3.6, TUX) > window_n_eff(3 / 3.6, TUX) > window_n_eff(0.0, TUX)
    assert window_n_eff(3 / 3.6, TUX) > window_n_eff(3 / 3.6, EPA)


def test_window_fading_needs_the_200_ms_step_and_excludes_the_tdl_fading():
    for bad in (dict(step_s=1.0), dict(step_s=0.2, fast_fading=True), dict(step_s=0.2, window_fading_n_eff=-1.0)):
        with pytest.raises(ValueError):
            ChannelConfig(**{"window_fading_n_eff": 10.0, **bad})


def test_window_fading_is_seeded_and_changes_the_measurements():
    plain = ChannelConfig(step_s=0.2)
    faded = ChannelConfig(step_s=0.2, window_fading_n_eff=2.0)
    a, b = simulate(ENV, 7, 40, channel=faded), simulate(ENV, 7, 40, channel=faded)
    c = simulate(ENV, 7, 40, channel=plain)
    assert [r["serving_sinr_db"] for r in a.user_steps] == [r["serving_sinr_db"] for r in b.user_steps]
    assert [r["serving_sinr_db"] for r in a.user_steps] != [r["serving_sinr_db"] for r in c.user_steps]


@pytest.mark.parametrize("law", ["gamma", "lognormal"])
def test_window_gain_has_mean_one_and_variance_one_over_n(law):
    channel = ChannelConfig(step_s=0.2, window_fading_n_eff=8.0, window_fading_law=law)
    gain = 10 ** (window_fading_db(channel, np.random.default_rng(0), 400_000) / 10)
    assert gain.mean() == pytest.approx(1.0, abs=0.003)
    assert gain.var() == pytest.approx(1 / 8, rel=0.03)


def test_window_fading_law_is_checked():
    with pytest.raises(ValueError):
        ChannelConfig(step_s=0.2, window_fading_n_eff=8.0, window_fading_law="rice")


def test_power_plan_boosts_half_of_the_cells_per_network():
    channel = ChannelConfig(power_boost_db=3.0)
    a, b = power_plan_db(channel, 13, 100), power_plan_db(channel, 13, 101)
    assert sorted(a) == [0.0] * 7 + [3.0] * 6
    assert list(a) == list(power_plan_db(channel, 13, 100)) and list(a) != list(b)
    assert not power_plan_db(ChannelConfig(), 13, 100).any()


def test_power_plan_cell_count_and_weaker_cells():
    channel = ChannelConfig(power_boost_db=-16.0, power_boost_cells=3)
    a = power_plan_db(channel, 13, 100)
    assert sorted(a) == [-16.0] * 3 + [0.0] * 10
    half = power_plan_db(ChannelConfig(power_boost_db=3.0), 13, 100)
    assert set(np.flatnonzero(a)) <= set(np.flatnonzero(half))  # the same seeded draw, its first 3 cells


def test_admission_control_rejects_handovers_into_full_cells():
    large = "mobile-large-central-v0"
    free = simulate(large, 3, 100, channel=ChannelConfig(step_s=0.2))
    capped = simulate(large, 3, 100, channel=ChannelConfig(step_s=0.2, admission_max_users=1))
    assert not free.rejections and capped.rejections
    assert all(r["from_bs"] != r["to_bs"] for r in capped.rejections)
    assert len(capped.events) < len(free.events)


def test_hotspots_are_seeded_and_gather_the_users():
    hot = ChannelConfig(step_s=0.2, hotspot_count=1, hotspot_radius_m=10.0, hotspot_share=1.0)
    a, b = simulate(ENV, 5, 30, channel=hot, network_seed=1), simulate(ENV, 5, 30, channel=hot, network_seed=1)
    spread = simulate(ENV, 5, 30, channel=ChannelConfig(step_s=0.2), network_seed=1)
    def xy(res):
        return np.array([[u["ue_x"], u["ue_y"]] for u in res.user_steps if u["step"] == 0])
    assert (xy(a) == xy(b)).all()
    assert xy(a).std(axis=0).sum() < xy(spread).std(axis=0).sum()


def test_load_scales_each_cells_interference():
    from mro.radio import sinr_db
    rx, noise = np.array([-70.0, -80.0, -80.0]), -300.0
    assert np.allclose(sinr_db(rx, noise, np.ones(3)), sinr_db(rx, noise))
    # cell 0 hears cells 1 and 2 at half and zero load: interference 0.5 x 1e-8 mW
    assert sinr_db(rx, noise, np.array([1.0, 0.5, 0.0]))[0] == pytest.approx(10.0 + 10 * np.log10(2.0))


def test_load_coupling_follows_the_users_and_lowers_interference():
    large = "mobile-large-central-v0"
    full = simulate(large, 3, 40, channel=ChannelConfig(step_s=0.2))
    coupled = simulate(large, 3, 40, channel=ChannelConfig(step_s=0.2, load_demand=0.6))
    assert not full.cell_load and len(coupled.cell_load) == 40
    loads = np.array(coupled.cell_load)
    assert (loads >= 0).all() and (loads <= 1).all() and loads.min() < 1
    # a cell that serves nobody has load 0
    served = {u["serving_bs"] for u in coupled.user_steps if u["step"] == 10}
    assert all(loads[10, m] == 0 for m in range(loads.shape[1]) if m not in served)
    # the first step is at full load; later the same positions see less interference
    key = [(u["step"], u["ue_id"], u["serving_bs"]) for u in full.user_steps if u["step"] == 0]
    assert key == [(u["step"], u["ue_id"], u["serving_bs"]) for u in coupled.user_steps if u["step"] == 0]
    sinr = {(u["step"], u["ue_id"]): u["best_sinr_db"] for u in full.user_steps}
    later = [(u["best_sinr_db"], sinr[u["step"], u["ue_id"]]) for u in coupled.user_steps if u["step"] > 0]
    assert all(c >= f - 1e-9 for c, f in later)


def test_one_way_flow_keeps_its_radius_and_direction():
    from mro.mobility import OneWayRing
    flow = ChannelConfig(step_s=0.2, flow_share=1.0)
    res = simulate("mobile-large-central-v0", 7, 50, channel=flow, network_seed=3)
    centre = np.array([150.0, 150.0])
    for ue_id in {u["ue_id"] for u in res.user_steps}:
        path = np.array([[u["ue_x"], u["ue_y"]] for u in res.user_steps if u["ue_id"] == ue_id]) - centre
        r = np.hypot(path[:, 0], path[:, 1])
        assert np.allclose(r, r[0]) and 0.2 * 150 <= r[0] <= 0.9 * 150
        turn = np.sign(path[:-1, 0] * path[1:, 1] - path[:-1, 1] * path[1:, 0])
        sign = OneWayRing(300, 300, 1.0, (0.2, 0.9), None, 3, 7).sign
        assert (turn == sign).all()
    assert simulate("mobile-large-central-v0", 7, 5, channel=ChannelConfig(step_s=0.2)).user_steps[0]["ue_x"] != \
        res.user_steps[0]["ue_x"]


def test_failures_after_a_refusal_are_their_own_type():
    large = "mobile-large-central-v0"
    from mro.labels import RlfConfig
    rlf = RlfConfig(q_out_db=-8.0, q_in_db=-6.0, rlf_steps=5, window_steps=5)
    res = simulate(large, 3, 200, channel=ChannelConfig(step_s=0.2, admission_max_users=1), rlf=rlf)
    refused = {(r["ue_id"], r["to_bs"]): [] for r in res.rejections}
    for r in res.rejections:
        refused[r["ue_id"], r["to_bs"]].append(r["step"])
    kinds = [f["type"] for f in res.failures]
    assert "rejection" in kinds
    for f in res.failures:
        recent = any(0 <= f["step"] - s <= 5 for s in refused.get((f["ue_id"], f["reestablished_bs"]), []))
        assert (f["type"] == "rejection") == recent


def test_rsrp_error_moves_the_measurement_not_the_radio():
    large = "mobile-large-central-v0"
    clean = simulate(large, 4, 60, channel=ChannelConfig(step_s=0.2, filter_k=0))
    noisy = simulate(large, 4, 60, channel=ChannelConfig(step_s=0.2, filter_k=0, rsrp_error_db=1.216))
    again = simulate(large, 4, 60, channel=ChannelConfig(step_s=0.2, filter_k=0, rsrp_error_db=1.216))
    def key(r):
        return [(u["step"], u["ue_id"], u["best_bs"], u["best_sinr_db"]) for u in r.user_steps]
    assert key(clean) == key(noisy)  # radio unchanged
    assert [u["measured_best_bs"] for u in noisy.user_steps] == [u["measured_best_bs"] for u in again.user_steps]
    assert any(u["measured_best_bs"] != u["best_bs"] for u in noisy.user_steps)
    assert all(u["measured_best_bs"] == u["best_bs"] for u in clean.user_steps)


def test_bounce_walks_straight_and_turns_back_into_the_map_at_the_edge():
    from types import SimpleNamespace

    from mro.mobility import StraightBounce
    walk = StraightBounce(100.0, 50.0, 7)
    ue = SimpleNamespace(ue_id=0, x=50.0, y=25.0, velocity=3.0)
    path = [(ue.x, ue.y)]
    for _ in range(400):
        ue.x, ue.y = walk.move(ue)
        path.append((ue.x, ue.y))
    path = np.array(path)
    steps = np.diff(path, axis=0)
    assert (path >= 0).all() and (path <= [100.0, 50.0]).all()
    edge = (path[1:] == 0).any(axis=1) | (path[1:] == [100.0, 50.0]).any(axis=1)
    assert edge.sum() >= 5
    free = ~edge[:-1] & ~edge[1:]  # two inner steps in a row keep length and direction
    assert np.allclose(np.hypot(*steps[1:][free].T), 3.0)
    assert np.allclose(steps[1:][free], steps[:-1][free])
    with pytest.raises(ValueError):
        ChannelConfig(mobility="bounce", hotspot_count=2)
    a = simulate("mobile-large-central-v0", 7, 30, channel=ChannelConfig(step_s=0.2, mobility="bounce"))
    b = simulate("mobile-large-central-v0", 7, 30, channel=ChannelConfig(step_s=0.2, mobility="bounce"))
    assert [(u["ue_x"], u["ue_y"]) for u in a.user_steps] == [(u["ue_x"], u["ue_y"]) for u in b.user_steps]


def test_positive_control_boosts_the_widest_cells_interference():
    from mro.shadowing import ShadowingMap
    from mro.simulator import interference_weight, make_env
    core = make_env("mobile-large-central-v0", 1, False, 5).unwrapped
    stations = sorted(core.stations.values(), key=lambda bs: bs.bs_id)
    assert (interference_weight(ChannelConfig(), core, stations, None, np.zeros(13)) == 1.0).all()
    pc = ChannelConfig(pathloss="hata-km", shadowing_std_db=6.0, interference_boost_db=6.0, interference_boost_cells=3)
    maps = [ShadowingMap(core.width, core.height, 13, 6.0, 50.0, net) for net in (100, 101)]
    a, b = (interference_weight(pc, core, stations, m, np.zeros(13)) for m in maps)
    assert sorted(a) == [1.0] * 10 + [pytest.approx(10 ** 0.6)] * 3
    assert (a == interference_weight(pc, core, stations, maps[0], np.zeros(13))).all() and (a != b).any()
    with pytest.raises(ValueError):
        ChannelConfig(interference_boost_db=-1.0)
    # the P_A form with both signs: the same widest cells up, as many narrowest cells down, the rest unchanged
    pa = dataclasses.replace(pc, interference_boost_db=3.0, interference_cut_db=3.0)
    c = interference_weight(pa, core, stations, maps[0], np.zeros(13))
    assert ((c > 1) == (a > 1)).all()
    assert sorted(c) == [pytest.approx(10 ** -0.3)] * 3 + [1.0] * 7 + [pytest.approx(10 ** 0.3)] * 3
    with pytest.raises(ValueError):
        interference_weight(dataclasses.replace(pa, interference_boost_cells=7), core, stations, maps[0], np.zeros(13))
    # R92: the positive control's 6 dB contrast inside p-a, on the same widest cells
    f1 = interference_weight(dataclasses.replace(pc, interference_boost_db=0.0, interference_rest_db=6.0), core,
                             stations, maps[0], np.zeros(13))
    assert f1 == pytest.approx(a / 10 ** 0.6)
    f2 = interference_weight(dataclasses.replace(pc, interference_boost_db=3.0, interference_rest_db=3.0), core,
                             stations, maps[0], np.zeros(13))
    assert f2 == pytest.approx(a / 10 ** 0.3)
    assert (interference_weight(dataclasses.replace(pc, interference_rest_db=0.0), core, stations, maps[0],
                                np.zeros(13)) == a).all()
    for bad in ({"interference_rest_db": -1.0}, {"interference_rest_db": 3.0, "interference_cut_db": 3.0},
                {"pa_constant_total_power": True}):
        with pytest.raises(ValueError):
            ChannelConfig(**bad)


def test_positive_control_lowers_the_sinr_but_not_the_rsrp():
    base = ChannelConfig(step_s=0.2, pathloss="hata-km", shadowing_std_db=6.0)
    pc = ChannelConfig(step_s=0.2, pathloss="hata-km", shadowing_std_db=6.0, interference_boost_db=6.0)
    a, b = simulate(ENV, 4, 20, channel=base, network_seed=100), simulate(ENV, 4, 20, channel=pc, network_seed=100)
    assert [u["measured_best_bs"] for u in a.user_steps] == [u["measured_best_bs"] for u in b.user_steps]
    sa, sb = (np.array([u["serving_sinr_db"] for u in r.user_steps]) for r in (a, b))
    assert (sb <= sa + 1e-9).all() and (sb < sa - 0.1).any()


def test_pa_at_constant_total_power_lowers_the_crs_by_the_power_the_data_would_add():
    from mro.radio import pa_total_power_db
    assert pa_total_power_db([0.0, 1.0, 2.0, 3.0]) == pytest.approx([0.0, 0.957, 1.923, 2.895], abs=1e-3)
    # every cell at p-a +3 dB: all CRS drop by the same 2.90 dB, so the best cell is unchanged and its SNR drops by it
    extra = ChannelConfig(step_s=0.2, pathloss="hata-km", shadowing_std_db=6.0, interference_boost_db=3.0,
                          interference_boost_cells=3)  # every cell of the small layout
    const = dataclasses.replace(extra, pa_constant_total_power=True)
    a, b = simulate(ENV, 4, 20, channel=extra, network_seed=100), simulate(ENV, 4, 20, channel=const, network_seed=100)
    assert [u["best_bs"] for u in a.user_steps] == [u["best_bs"] for u in b.user_steps]
    shift = [v["best_snr_db"] - u["best_snr_db"] for u, v in zip(a.user_steps, b.user_steps)]
    assert shift == pytest.approx([-float(pa_total_power_db(3.0))] * len(shift))
    assert b.interference_weight.tolist() == pytest.approx([10 ** 0.3] * b.num_stations)  # for screen.py --sign pa
    with pytest.raises(ValueError):
        ChannelConfig(pa_constant_total_power=True)


def test_hotspot_modes_cluster_the_start_or_the_waypoints():
    def start_spread(mode):
        ch = ChannelConfig(step_s=0.2, hotspot_count=1, hotspot_radius_m=10.0, hotspot_share=1.0, hotspot_mode=mode)
        res = simulate(ENV, 5, 1, channel=ch, network_seed=1)
        return np.array([[u["ue_x"], u["ue_y"]] for u in res.user_steps]).std(axis=0).sum()
    assert start_spread("start") < start_spread("waypoints") / 3
    assert start_spread("both") == start_spread("start")
    with pytest.raises(ValueError):
        ChannelConfig(hotspot_mode="crowd")


def test_layout_scale_stretches_sites_map_and_users():
    big = ChannelConfig(step_s=0.2, layout_scale=2.0)
    a = simulate("mobile-large-central-v0", 3, 2, channel=ChannelConfig(step_s=0.2))
    b = simulate("mobile-large-central-v0", 3, 2, channel=big)
    pa = np.array([[u["ue_x"], u["ue_y"]] for u in a.user_steps if u["step"] == 0])
    pb = np.array([[u["ue_x"], u["ue_y"]] for u in b.user_steps if u["step"] == 0])
    assert np.allclose(pb, 2.0 * pa)
    with pytest.raises(ValueError):
        ChannelConfig(layout_scale=0.0)


def test_walker_speed_spread_gives_each_walker_its_own_speed():
    from mro.simulator import walker_speed
    ch = ChannelConfig(pedestrian_speed_mps=3 / 3.6, pedestrian_speed_spread_mps=1 / 3.6)
    speeds = [walker_speed(ch, 7, u) for u in range(200)]
    assert min(speeds) >= 2 / 3.6 and max(speeds) <= 4 / 3.6 and np.std(speeds) > 0.1
    assert speeds == [walker_speed(ch, 7, u) for u in range(200)]
    assert walker_speed(ChannelConfig(pedestrian_speed_mps=1.0), 7, 0) == 1.0
    with pytest.raises(ValueError):
        ChannelConfig(pedestrian_speed_mps=1.0, pedestrian_speed_spread_mps=1.0)


def test_a3_on_rsrq_takes_the_rsrp_decisions():
    """All cells share the carrier RSSI, so RSRQ differences are RSRP differences: same handovers, same margins."""
    base = ChannelConfig(pathloss="hata-km", shadowing_std_db=6.0, load_demand=1.2)
    runs = [simulate("mobile-large-central-v0", 7, 60, channel=dataclasses.replace(base, metric=m), network_seed=3)
            for m in ("power", "rsrq")]
    a, b = runs[0].events, runs[1].events
    assert len(a) == len(b) > 0
    for x, y in zip(a, b):
        assert (x["step"], x["ue_id"], x["from_bs"], x["to_bs"]) == (y["step"], y["ue_id"], y["from_bs"], y["to_bs"])
        assert np.isclose(x["a3_margin_db"], y["a3_margin_db"])


def test_legacy_a3_offset_on_every_cell_equals_a_global_a3_offset():
    base = ChannelConfig(step_s=0.2, pathloss="hata-km", shadowing_std_db=6.0)
    legacy = dataclasses.replace(base, legacy_a3_offset_db=2.0, legacy_a3_share=1.0)
    a = simulate("mobile-large-central-v0", 3, 80, hys_db=1.0, off_db=2.0, channel=base)
    b = simulate("mobile-large-central-v0", 3, 80, hys_db=1.0, channel=legacy)
    assert a.events
    assert [(e["step"], e["ue_id"], e["to_bs"]) for e in a.events] == [(e["step"], e["ue_id"], e["to_bs"])
                                                                      for e in b.events]
    assert (b.cio_db == 0).all()
    from mro.simulator import legacy_a3_offsets_db
    some = legacy_a3_offsets_db(dataclasses.replace(base, legacy_a3_offset_db=2.0, legacy_a3_share=0.38), 13, 100)
    assert set(some) <= {0.0, 2.0} and some.tolist() == legacy_a3_offsets_db(
        dataclasses.replace(base, legacy_a3_offset_db=2.0, legacy_a3_share=0.38), 13, 100).tolist()
    with pytest.raises(ValueError):
        ChannelConfig(legacy_a3_offset_db=2.0)


def test_edge_only_probe_boosts_one_side_of_disjoint_borders():
    from mro.shadowing import ShadowingMap
    from mro.simulator import make_env, zone_edges, zone_factor
    core = make_env("mobile-large-central-v0", 1, False, 5).unwrapped
    stations = sorted(core.stations.values(), key=lambda bs: bs.bs_id)
    shadow = ShadowingMap(core.width, core.height, 13, 6.0, 50.0, 100)
    off = ChannelConfig(pathloss="hata-km", shadowing_std_db=6.0)
    assert zone_edges(off, core, stations, shadow, np.zeros(13)) == []
    assert zone_factor(off, [], np.arange(13.0)) == 1.0
    probe = dataclasses.replace(off, zone_boost_db=6.0)
    edges = zone_edges(probe, core, stations, shadow, np.zeros(13))
    cells = [c for e in edges for c in e]
    assert len(edges) == 3 and len(set(cells)) == 6  # three borders, no cell in two of them
    i, j = edges[0]
    rx = np.full(13, -120.0)
    rx[j], rx[i] = -80.0, -83.0  # j strongest, i second within the 6 dB margin: the boosted side of (i, j)
    assert zone_factor(probe, edges, rx) == pytest.approx(10 ** 0.6)
    rx[j], rx[i] = -83.0, -80.0  # the same border seen from i's side: not boosted
    assert zone_factor(probe, edges, rx) == 1.0
    rx[j], rx[i] = -80.0, -87.0  # beyond the margin
    assert zone_factor(probe, edges, rx) == 1.0
    with pytest.raises(ValueError):
        ChannelConfig(zone_boost_db=-1.0)


def test_border_crowd_adds_static_load_at_cell_borders():
    from mro.shadowing import ShadowingMap
    from mro.simulator import border_crowd, crowd_demand, make_env
    core = make_env("mobile-large-central-v0", 1, False, 5).unwrapped
    stations = sorted(core.stations.values(), key=lambda bs: bs.bs_id)
    shadow = ShadowingMap(core.width, core.height, 13, 6.0, 50.0, 100)
    off = ChannelConfig(pathloss="hata-km", shadowing_std_db=6.0, load_demand=0.022)
    assert border_crowd(off, core, stations, shadow, np.zeros(13), 100) is None
    on = dataclasses.replace(off, crowd_min_users=10, crowd_max_users=100)
    rx, serving, noise, summary = border_crowd(on, core, stations, shadow, np.zeros(13), 100)
    assert all(10 <= n <= 100 for n in summary["sizes"]) and len(rx) == sum(summary["sizes"]) == sum(summary["served"])
    assert (serving == np.argmax(rx, axis=1)).all()  # each background user is served by its strongest cell
    again = border_crowd(on, core, stations, shadow, np.zeros(13), 100)
    assert np.array_equal(again[0], rx)  # fixed by the network seed
    full = crowd_demand(on, (rx, serving, noise, summary), np.ones(13))
    empty = crowd_demand(on, (rx, serving, noise, summary), np.zeros(13))
    assert (full >= empty).all() and full.sum() > empty.sum()  # more interference, lower SINR, more resources
    assert np.allclose(np.bincount(serving, minlength=13) > 0, empty > 0)
    with pytest.raises(ValueError):
        ChannelConfig(crowd_min_users=5, crowd_max_users=4, load_demand=0.022)
    with pytest.raises(ValueError):
        ChannelConfig(crowd_max_users=10)  # a crowd without load coupling changes nothing


def test_cyclic_probe_boosts_one_triangle_the_same_way_round():
    from mro.simulator import zone_cycle
    area = {(0, 1): 5, (1, 2): 4, (2, 0): 3, (1, 0): 9, (0, 2): 1, (2, 1): 1, (3, 0): 50}
    assert zone_cycle(area) == [(0, 1), (1, 2), (2, 0)]  # smallest directed area 3 beats the other rotation's 1
    assert zone_cycle({(0, 1): 5, (1, 0): 5}) == []  # no triangle
    with pytest.raises(ValueError):
        ChannelConfig(zone_cycle=True)


def test_cyclic_probe_picks_three_borders_of_one_triangle_on_a_network():
    from mro.shadowing import ShadowingMap
    from mro.simulator import make_env, zone_edges
    core = make_env("mobile-large-central-v0", 1, False, 5).unwrapped
    stations = sorted(core.stations.values(), key=lambda bs: bs.bs_id)
    shadow = ShadowingMap(core.width, core.height, 13, 6.0, 50.0, 100)
    probe = ChannelConfig(pathloss="hata-km", shadowing_std_db=6.0, zone_boost_db=6.0, zone_cycle=True)
    (i, j), (j2, k), (k2, i2) = zone_edges(probe, core, stations, shadow, np.zeros(13))
    assert (j, k, i) == (j2, k2, i2) and len({i, j, k}) == 3
