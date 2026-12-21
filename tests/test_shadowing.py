"""Correlated shadowing maps: statistics, determinism and interpolation."""
import numpy as np
import pytest

from mro.shadowing import ShadowingMap, correlated_fields


@pytest.fixture(scope="module")
def fields():
    # 400 unit-variance fields on a 151 x 151 grid (1 m), 50 m decorrelation distance.
    return correlated_fields(151, 151, 400, 1.0, 50.0, np.random.default_rng(1))


def test_fields_have_unit_variance(fields):
    assert fields.mean() == pytest.approx(0.0, abs=0.03)
    assert fields.var() == pytest.approx(1.0, abs=0.03)


@pytest.mark.parametrize("lag", [10, 25, 50, 100])
def test_correlation_is_exp_minus_d_over_dcorr(fields, lag):
    along_x = np.mean(fields[:, :-lag, :] * fields[:, lag:, :])
    along_y = np.mean(fields[:, :, :-lag] * fields[:, :, lag:])
    diagonal_lag = int(round(lag / np.sqrt(2)))
    diagonal = np.mean(fields[:, :-diagonal_lag, :-diagonal_lag] * fields[:, diagonal_lag:, diagonal_lag:])
    assert along_x == pytest.approx(np.exp(-lag / 50.0), abs=0.03)
    assert along_y == pytest.approx(np.exp(-lag / 50.0), abs=0.03)
    assert diagonal == pytest.approx(np.exp(-diagonal_lag * np.sqrt(2) / 50.0), abs=0.03)


def test_maps_of_different_cells_are_uncorrelated(fields):
    assert np.mean(fields[0::2] * fields[1::2]) == pytest.approx(0.0, abs=0.03)


def test_same_seed_gives_the_same_map_and_another_seed_a_different_one():
    a = ShadowingMap(300, 300, 13, 6.0, 50.0, seed=42)
    b = ShadowingMap(300, 300, 13, 6.0, 50.0, seed=42)
    c = ShadowingMap(300, 300, 13, 6.0, 50.0, seed=43)
    assert np.array_equal(a.maps, b.maps)
    assert not np.allclose(a.maps, c.maps)
    assert a.maps.shape == (13, 301, 301)


def test_std_is_scaled_to_std_db():
    maps = np.concatenate([ShadowingMap(300, 300, 13, 6.0, 50.0, seed=s).maps for s in range(42, 52)])
    assert maps.std() == pytest.approx(6.0, rel=0.06)


def test_zero_std_gives_zero_shadowing():
    m = ShadowingMap(300, 300, 13, 0.0, 50.0, seed=42)
    assert np.all(m.values_db(123.4, 56.7) == 0.0)


def test_values_match_the_grid_at_grid_points_and_interpolate_between():
    m = ShadowingMap(200, 300, 7, 6.0, 50.0, seed=42)
    assert np.allclose(m.values_db(10.0, 20.0), m.maps[:, 10, 20])
    assert np.allclose(m.values_db(200.0, 300.0), m.maps[:, 200, 300])
    assert np.allclose(m.values_db(10.5, 20.0), 0.5 * (m.maps[:, 10, 20] + m.maps[:, 11, 20]))
    # Positions are clamped to the map.
    assert np.allclose(m.values_db(-5.0, 400.0), m.maps[:, 0, 300])


def test_inter_site_correlation_keeps_the_variance_and_leaves_zero_unchanged():
    base = ShadowingMap(300, 300, 13, 6.0, 13.0, seed=7)
    same = ShadowingMap(300, 300, 13, 6.0, 13.0, seed=7, site_corr=0.0)
    assert np.array_equal(base.maps, same.maps)
    maps = [ShadowingMap(300, 300, 13, 6.0, 13.0, seed=s, site_corr=0.5).maps / 6.0 for s in range(5)]
    m = np.concatenate(maps)
    assert m.var() == pytest.approx(1.0, abs=0.05)
    pairs = np.mean([np.mean(x[0::2][:6] * x[1::2][:6]) for x in maps])
    assert pairs == pytest.approx(0.5, abs=0.05)
