import math
from types import SimpleNamespace

import numpy as np
import pytest

from mro import manhattan as M
from mro.radio import m2135_umi_los_pathloss_db
from mro.simulator import ChannelConfig


def test_los_and_corner_formulas_match_the_table():
    fc = 2.5
    assert m2135_umi_los_pathloss_db(100.0, fc) == pytest.approx(22.0 * 2 + 28.0 + 20 * math.log10(fc))
    # d'BP = 4 * 9 * 0.5 * 2.5e9 / 3e8 = 150 m: the second piece beyond it
    far = 40 * math.log10(200) + 7.8 - 18 * math.log10(9) - 18 * math.log10(0.5) + 2 * math.log10(fc)
    assert m2135_umi_los_pathloss_db(200.0, fc) == pytest.approx(far)

    def one(dk, dl):
        n = max(2.8 - 0.0024 * dk, 1.84)
        return m2135_umi_los_pathloss_db(dk, fc) + 17.9 - 12.5 * n + 10 * n * math.log10(dl) + 3 * math.log10(fc)

    assert M.corner_pathloss_db(50.0, 40.0, fc) == pytest.approx(min(one(50, 40), one(40, 50)))
    # within half a street width of the LoS street the LoS loss applies
    assert M.corner_pathloss_db(50.0, 5.0, fc) == pytest.approx(m2135_umi_los_pathloss_db(math.hypot(50, 5), fc))


def test_turning_a_corner_drops_the_signal_and_parallel_streets_lose_more():
    grid = M.StreetGrid(300.0, 300.0, 60.0)
    (sx, sy), street = grid.snap(100.0, 95.0)
    assert (sx, sy) == (100.0, 90.0) and street == ("x", 90.0)
    ys = np.array([98.0, 102.0])  # on the perpendicular street x = 150, 2 m either side of the w/2 limit
    pl, los = M.site_pathloss_db(grid, (sx, sy), street, np.full(2, 150.0), ys, 2.5)
    assert los.tolist() == [True, False] and pl[1] - pl[0] > 10.0
    # a parallel street (y = 150) at the crossing equals the perpendicular street there, and grows along it
    pl_cross, _ = M.site_pathloss_db(grid, (sx, sy), street, np.array([150.0]), np.array([150.0]), 2.5)
    pl_par, _ = M.site_pathloss_db(grid, (sx, sy), street, np.array([175.0]), np.array([150.0]), 2.5)
    assert pl_par[0] > pl_cross[0]


def test_walkers_stay_on_the_streets():
    grid = M.StreetGrid(300.0, 300.0, 60.0)
    walk = M.StreetWalk(grid, 0.25, traffic_seed=7)
    for i in range(20):
        ue = SimpleNamespace(ue_id=i, velocity=3.0)
        ue.x, ue.y = walk.start()
        for _ in range(200):
            ue.x, ue.y = walk.move(ue)
            on_street = min(np.abs(grid.xs - ue.x).min(), np.abs(grid.ys - ue.y).min()) < 1e-6
            assert on_street and 0.0 <= ue.x <= 300.0 and 0.0 <= ue.y <= 300.0


def test_channel_config_checks_the_street_options():
    with pytest.raises(ValueError):
        ChannelConfig(pathloss="umi_manhattan")
    with pytest.raises(ValueError):
        ChannelConfig(street_pitch_m=60.0)
    with pytest.raises(ValueError):
        ChannelConfig(mobility="streets")
    ChannelConfig(pathloss="umi_manhattan", street_pitch_m=60.0, mobility="streets")
