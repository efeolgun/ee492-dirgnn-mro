"""Street grid with the UMi Manhattan-grid path loss and walkers on the streets (run register R49, street corners).

Path loss, ITU-R Report M.2135-1 (2009) Table A1-2 = 3GPP TR 36.814 V9.2.0 Table B.1.2.1-1, UMi (official texts read
on 07.12.2026, docs/standards/umi_manhattan.md); fc in GHz, distances in m, h_BS = 10 m, h_UT = 1.5 m:
- LoS: PL = 22.0 log10(d) + 28.0 + 20 log10(fc) for 10 m < d < d'BP, then
  40 log10(d) + 7.8 - 18 log10(h'BS) - 18 log10(h'UT) + 2 log10(fc); d'BP = 4 h'BS h'UT fc / c, h' = h - 1 m.
- NLoS, Manhattan grid: PL = min(PL(d1, d2), PL(d2, d1)) with
  PL(dk, dl) = PL_LoS(dk) + 17.9 - 12.5 n_j + 10 n_j log10(dl) + 3 log10(fc), n_j = max(2.8 - 0.0024 dk, 1.84);
  d1 = BS to the centre of the perpendicular street, d2 = UT along the perpendicular street from the centre of the
  LoS street; "when 0 < min(d1, d2) < w/2, the LoS PL is applied"; street width w = 20 m.
- Shadowing: LoS 3 dB, NLoS 4 dB (same table), one field per site and state with TR 38.901 Table 7.5-6's UMi
  decorrelation distances (LOS 10 m, NLOS 13 m) [my choice: M.2135-1's SF correlation is not on file].

The grid: streets of width w along x and y every `pitch_m` (block + street), the first centre line half a pitch
from the map edge [my choice: M.2135-1 gives no block size or BS position; the model in experiments/failure_model.py
takes UMTS 30.03's block and street for the pitch]. Each site moves to the nearest street centre line, which becomes
its LoS street ("the main street, where there is LoS from all locations to the BS"). A position is LoS on the site's
own street and uses the formula on a perpendicular street. A parallel street (two corners) is outside the stated
geometry [my extension, after the recursive street-microcell idea of J.-E. Berg, PIMRC 1995]: through each
perpendicular street, the loss at the crossing is converted to an equivalent LoS distance and the corner formula is
applied again for the distance along the parallel street; the best route wins, never below the loss at its crossing
nor below the table's UMi hexagonal-layout NLoS formula 36.7 log10(d) + 22.7 + 26 log10(fc).

Walkers stay on the street centre lines: a uniform start on the street network, constant speed, and at each
crossing straight on or a turn left or right with probability `turn_prob` each; at the map edge they turn back.
"""
import math

import numpy as np

from mro.radio import M2135_MIN_DISTANCE_M, STREET_WIDTH_M, m2135_umi_los_pathloss_db as los_pathloss_db
from mro.shadowing import SHADOWING_STREAM, bilinear, correlated_fields

LOS_SF_DB, NLOS_SF_DB = 3.0, 4.0
LOS_DCORR_M, NLOS_DCORR_M = 10.0, 13.0
STREET_STREAM = 906


def corner_pathloss_db(d1, d2, fc_ghz):
    """M.2135-1 Table A1-2, UMi NLoS Manhattan grid: min(PL(d1, d2), PL(d2, d1)); LoS while min(d1, d2) < w/2."""
    d1 = np.asarray(d1, dtype=float)
    d2 = np.asarray(d2, dtype=float)

    def one(dk, dl):
        n = np.maximum(2.8 - 0.0024 * dk, 1.84)
        dl = np.maximum(dl, M2135_MIN_DISTANCE_M)
        return los_pathloss_db(dk, fc_ghz) + 17.9 - 12.5 * n + 10.0 * n * np.log10(dl) + 3.0 * math.log10(fc_ghz)

    nlos = np.minimum(one(d1, d2), one(d2, d1))
    return np.where(np.minimum(d1, d2) < STREET_WIDTH_M / 2, los_pathloss_db(np.hypot(d1, d2), fc_ghz), nlos)


def equivalent_los_distance_m(pl_db, fc_ghz):
    """Distance whose LoS loss equals `pl_db` (the LoS loss rises monotonically with distance)."""
    grid = np.geomspace(M2135_MIN_DISTANCE_M, 1e5, 4000)
    return np.interp(pl_db, los_pathloss_db(grid, fc_ghz), grid)


def hexagonal_nlos_db(d, fc_ghz):
    """M.2135-1 Table A1-2, UMi NLoS hexagonal cell layout."""
    d = np.maximum(np.asarray(d, dtype=float), M2135_MIN_DISTANCE_M)
    return 36.7 * np.log10(d) + 22.7 + 26.0 * math.log10(fc_ghz)


class StreetGrid:
    """Street centre lines every `pitch_m` along x and y on a `width` x `height` map."""

    def __init__(self, width, height, pitch_m):
        self.width, self.height, self.pitch = width, height, pitch_m
        self.xs = np.arange(pitch_m / 2, width, pitch_m)    # x of the streets along y
        self.ys = np.arange(pitch_m / 2, height, pitch_m)   # y of the streets along x

    def snap(self, x, y):
        """Nearest point on a street centre line and that street: ("x", y0) runs along x at y0, ("y", x0) along y."""
        iy = int(np.argmin(np.abs(self.ys - y)))
        ix = int(np.argmin(np.abs(self.xs - x)))
        if abs(self.ys[iy] - y) <= abs(self.xs[ix] - x):
            return (x, self.ys[iy]), ("x", self.ys[iy])
        return (self.xs[ix], y), ("y", self.xs[ix])


def site_pathloss_db(grid, site, street, x, y, fc_ghz):
    """Path loss from a site on `street` to the points (x, y) (arrays), by the rules in the module docstring,
    and whether each point is LoS."""
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    axis, c = street
    # rotate so that the site's street runs along u at v = c
    u, v, bu = (x, y, site[0]) if axis == "x" else (y, x, site[1])
    across = grid.xs if axis == "x" else grid.ys  # positions of the perpendicular streets along the LoS street
    half = STREET_WIDTH_M / 2
    d = np.hypot(u - bu, v - c)
    k = np.argmin(np.abs(u[..., None] - across), axis=-1)
    d1, d2 = np.abs(across[k] - bu), np.abs(v - c)
    on_los = d2 <= half
    on_perp = np.abs(u - across[k]) <= half
    perp = corner_pathloss_db(d1, d2, fc_ghz)
    # parallel street: two corners; through each perpendicular street the loss at the crossing is taken as the LoS
    # loss of an equivalent distance, and the corner formula is applied again from there; the best route wins
    dj = np.abs(u[..., None] - across)
    crossing = corner_pathloss_db(np.abs(across - bu), d2[..., None], fc_ghz)
    route = np.maximum(corner_pathloss_db(equivalent_los_distance_m(crossing, fc_ghz), dj, fc_ghz), crossing)
    parallel = np.maximum(route.min(axis=-1), hexagonal_nlos_db(d, fc_ghz))
    los = on_los | (on_perp & (np.minimum(d1, d2) < half))
    pl = np.where(on_los, los_pathloss_db(d, fc_ghz), np.where(on_perp, perp, parallel))
    return pl, los


class ManhattanChannel:
    """Per-site path loss maps on the street grid plus the LoS / NLoS shadowing (fixed for the network seed).

    `values_db(x, y)` returns, per site, the path loss minus the LoS path loss of the 2D distance plus the
    shadowing, so that with `pathloss` "umi_manhattan" (LoS loss of the distance) the total is the grid's loss.
    """

    def __init__(self, grid, sites, streets, fc_ghz, seed, resolution_m=1.0):
        self.res = resolution_m
        nx, ny = int(grid.width / resolution_m) + 1, int(grid.height / resolution_m) + 1
        gx, gy = np.meshgrid(np.arange(nx) * resolution_m, np.arange(ny) * resolution_m, indexing="ij")
        rng = np.random.default_rng([SHADOWING_STREAM, STREET_STREAM, seed])
        n = len(sites)
        los_sf = LOS_SF_DB * correlated_fields(nx, ny, n, resolution_m, LOS_DCORR_M, rng)
        nlos_sf = NLOS_SF_DB * correlated_fields(nx, ny, n, resolution_m, NLOS_DCORR_M, rng)
        self.maps = np.empty((n, nx, ny))
        for i, (site, street) in enumerate(zip(sites, streets)):
            pl, los = site_pathloss_db(grid, site, street, gx, gy, fc_ghz)
            self.maps[i] = pl - los_pathloss_db(np.hypot(gx - site[0], gy - site[1]), fc_ghz) + np.where(
                los, los_sf[i], nlos_sf[i])

    def values_db(self, x, y):
        return bilinear(self.maps, x, y, self.res)


class StreetWalk:
    """Walkers on the street centre lines (module docstring)."""

    def __init__(self, grid, turn_prob, traffic_seed):
        self.grid, self.turn = grid, turn_prob
        self.rng = np.random.default_rng([STREET_STREAM, traffic_seed])
        self.width, self.height = grid.width, grid.height
        self.heading = {}

    def start(self):
        """A uniform point on the street network (streets along x and y have equal total length on a square map)."""
        g = self.grid
        if self.rng.random() < len(g.ys) * g.width / (len(g.ys) * g.width + len(g.xs) * g.height):
            return (self.rng.uniform(0.0, g.width), float(self.rng.choice(g.ys)))
        return (float(self.rng.choice(g.xs)), self.rng.uniform(0.0, g.height))

    def move(self, ue):
        g = self.grid
        p = np.array([ue.x, ue.y], dtype=float)
        if ue.ue_id not in self.heading:
            on_x = np.min(np.abs(g.ys - p[1])) < 1e-6
            sign = 1.0 if self.rng.random() < 0.5 else -1.0
            self.heading[ue.ue_id] = np.array([sign, 0.0]) if on_x else np.array([0.0, sign])
        step = ue.velocity
        while step > 1e-9:
            h = self.heading[ue.ue_id]
            axis = 0 if h[0] else 1
            lines = g.xs if axis == 0 else g.ys
            ahead = lines[(lines - p[axis]) * h[axis] > 1e-9]
            limit = g.width if axis == 0 else g.height
            edge = limit if h[axis] > 0 else 0.0
            nxt = (ahead.min() if h[axis] > 0 else ahead.max()) if ahead.size else edge
            gap = abs(nxt - p[axis])
            if gap > step:
                p[axis] += h[axis] * step
                break
            p[axis] = nxt
            step -= gap
            if not ahead.size:  # map edge: turn back
                self.heading[ue.ue_id] = -h
                continue
            r = self.rng.random()
            if r < 2 * self.turn:
                side = 1.0 if r < self.turn else -1.0
                self.heading[ue.ue_id] = np.array([-h[1], h[0]]) * side
        return tuple(p)
