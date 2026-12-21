"""Spatially correlated log-normal shadowing (proposal, Phase 2).

"Log-normal shadowing will be added with the urban macro values of TR 38.901,
which are 6 dB standard deviation and 50 m decorrelation distance for
non-line-of-sight conditions. The shadowing map will be spatially correlated
and fixed for each seed, so that every cell border gets its own irregular shape."

Each cell gets its own map: a zero-mean Gaussian field in dB over the whole
layout, with standard deviation `std_db` and the exponential autocorrelation
exp(-d / dcorr_m) over the 2D distance d that TR 38.901 uses for its
large-scale parameters (section 7.5). The maps of different cells are
independent, as in TR 38.901 for links to different sites (every cell of the
mobile-env layouts is on its own site). The values 6 dB and 50 m (UMa NLOS),
the correlation function and the independence across sites were cross-checked
against the TR 38.901 implementation of the Sionna library (version 0.19.2,
`channel/tr38901/lsp.py` and `models/UMa_NLoS.json`), since 3gpp.org is not
reachable from the cloud machine.

The field is drawn exactly on a grid (`resolution_m`, 1 m by default) by
circulant embedding (Dietrich and Newsam, 1997) and read between grid points by
bilinear interpolation. Map coordinates are taken to be metres, as for the path
loss (mobile-env does not state its units).
"""
import math

import numpy as np
from scipy.special import ndtr

from mro.radio import umi_los_pathloss_db, umi_los_probability, umi_nlos_pathloss_db

SHADOWING_STREAM = 38901  # keeps the shadowing draws apart from mobile-env's own random streams


def _embedding_eigenvalues(nx, ny, resolution_m, dcorr_m, max_doublings=4):
    """Eigenvalues of the circulant embedding of the grid covariance, padded until all are >= 0."""
    mx, my = 2 * (nx - 1), 2 * (ny - 1)
    for _ in range(max_doublings + 1):
        ix = np.minimum(np.arange(mx), mx - np.arange(mx)) * resolution_m
        iy = np.minimum(np.arange(my), my - np.arange(my)) * resolution_m
        d = np.hypot(ix[:, None], iy[None, :])
        lam = np.fft.fft2(np.exp(-d / dcorr_m)).real
        if lam.min() >= -1e-9 * lam.max():
            return np.clip(lam, 0.0, None)
        mx, my = 2 * mx, 2 * my
    raise RuntimeError("circulant embedding is not non-negative definite; increase max_doublings")


def correlated_fields(nx, ny, count, resolution_m, dcorr_m, rng):
    """`count` independent unit-variance fields on an nx by ny grid with exp(-d/dcorr) correlation."""
    lam = _embedding_eigenvalues(nx, ny, resolution_m, dcorr_m)
    mx, my = lam.shape
    scale = np.sqrt(lam / (mx * my))
    fields = []
    while len(fields) < count:
        z = rng.standard_normal((mx, my)) + 1j * rng.standard_normal((mx, my))
        y = np.fft.fft2(scale * z)
        fields.append(y.real[:nx, :ny])
        fields.append(y.imag[:nx, :ny])
    return np.stack(fields[:count])


class ShadowingMap:
    """One fixed shadowing map per cell, in dB, for a given seed. With `site_corr` = rho > 0, every map is
    sqrt(rho) times a field common to all sites plus sqrt(1 - rho) times its own, so that two sites' shadowing
    at the same point has correlation rho (inter-site correlation 0.5 in R2-122522, the source of TR 36.839's
    HetNet mobility study)."""

    def __init__(self, width, height, num_bs, std_db, dcorr_m, seed, resolution_m=1.0, site_corr=0.0):
        self.width, self.height = float(width), float(height)
        self.resolution_m = float(resolution_m)
        self.std_db = float(std_db)
        self.nx = int(round(self.width / self.resolution_m)) + 1
        self.ny = int(round(self.height / self.resolution_m)) + 1
        if self.std_db == 0.0:
            self.maps = np.zeros((num_bs, self.nx, self.ny))
        else:
            rng = np.random.default_rng([SHADOWING_STREAM, seed])
            unit = correlated_fields(self.nx, self.ny, num_bs + 1, self.resolution_m, dcorr_m, rng)
            own, common = unit[:num_bs], unit[num_bs]
            self.maps = self.std_db * (math.sqrt(1.0 - site_corr) * own + math.sqrt(site_corr) * common)

    def values_db(self, x, y):
        """Shadowing of every cell at position (x, y), bilinear between grid points."""
        return bilinear(self.maps, x, y, self.resolution_m)


def bilinear(maps, x, y, resolution_m):
    """Values of the (count, nx, ny) grid maps at position (x, y), bilinear between grid points."""
    nx, ny = maps.shape[1:]
    gx = min(max(x / resolution_m, 0.0), nx - 1.0)
    gy = min(max(y / resolution_m, 0.0), ny - 1.0)
    i0, j0 = min(int(gx), nx - 2), min(int(gy), ny - 2)
    fx, fy = gx - i0, gy - j0
    m = maps
    return ((1 - fx) * (1 - fy) * m[:, i0, j0] + fx * (1 - fy) * m[:, i0 + 1, j0]
            + (1 - fx) * fy * m[:, i0, j0 + 1] + fx * fy * m[:, i0 + 1, j0 + 1])


UMI_LOS_SF = (4.0, 10.0)  # TR 38.901 V19.5.0 Table 7.4.1-1 (std) and Table 7.5-6 Part-1 (decorrelation), UMi LOS
UMI_NLOS_SF = (7.82, 13.0)  # the same tables, UMi NLOS
UMI_STATE_DCORR_M = 50.0  # Table 7.6.3.1-2: correlation distance of the LOS/NLOS state, UMi


class UmiLosShadowing:
    """TR 38.901 UMi-Street Canyon with a LOS or NLOS state per link, for the path loss model "umi_los".

    The state of the link to cell c at (x, y) is LOS when U_c(x, y) < Pr_LOS(d_2D) (Table 7.4.2-1; clause 7.6.3.3:
    "a realization of a random variable ... If the realization is less than the LOS probability, the state is LOS").
    U_c is a spatially consistent uniform field: the standard normal CDF of a Gaussian field with exp(-d / 50 m)
    correlation (Table 7.6.3.1-2). [The TR names neither the distribution nor the generation method; uniform is the
    only distribution for which the comparison gives LOS with probability Pr_LOS, and the field is drawn like the
    shadowing.] Each cell has a LOS and an NLOS shadowing field (4 dB / 10 m and 7.82 dB / 13 m); fields of
    different cells are independent (different sites). `values_db` returns what is added to PL_UMi-LOS: the
    state's shadowing and, in NLOS, max(PL_LOS, PL'_NLOS) - PL_LOS. The state switches hard at the field's level
    crossing (7.6.3.3; the optional soft LOS state is not used).
    """

    def __init__(self, width, height, sites, fc_ghz, seed, resolution_m=1.0):
        self.sites = [(int(x), int(y)) for x, y in sites]
        self.fc_ghz, self.resolution_m = float(fc_ghz), float(resolution_m)
        nx, ny = int(round(float(width) / resolution_m)) + 1, int(round(float(height) / resolution_m)) + 1
        n = len(self.sites)
        draw = [correlated_fields(nx, ny, n, resolution_m, dcorr, np.random.default_rng([SHADOWING_STREAM, seed, k]))
                for k, dcorr in enumerate((UMI_STATE_DCORR_M, UMI_LOS_SF[1], UMI_NLOS_SF[1]), start=1)]
        self.state_u = ndtr(draw[0])
        self.los_db, self.nlos_db = UMI_LOS_SF[0] * draw[1], UMI_NLOS_SF[0] * draw[2]

    def los(self, x, y):
        """LOS state of every cell's link at (x, y) (distance as mobile-env's, integer positions)."""
        d = np.array([np.hypot(sx - int(x), sy - int(y)) for sx, sy in self.sites])
        return bilinear(self.state_u, x, y, self.resolution_m) < umi_los_probability(d), d

    def values_db(self, x, y):
        los, d = self.los(x, y)
        excess = np.array([umi_nlos_pathloss_db(di, self.fc_ghz) - umi_los_pathloss_db(di, self.fc_ghz) for di in d])
        return np.where(los, bilinear(self.los_db, x, y, self.resolution_m),
                        excess + bilinear(self.nlos_db, x, y, self.resolution_m))
