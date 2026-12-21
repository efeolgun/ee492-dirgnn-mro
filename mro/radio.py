"""Received power, SNR and SINR in dB.

mobile-env is used only for user movement and path loss (proposal, Phase 1).
Its connection logic is not used.

Path loss models (`pathloss`):

- "mobile-env": mobile-env's own Okumura-Hata code, as it is. It puts the
  distance in map units into the Hata distance term, which is defined in km.
  Taking map units as metres, every link loses 3 x (44.9 - 6.55 log10 h_BS) dB
  too much (101.3 dB for the 50 m masts of all layouts). Used in Phase 1.
- "hata-km": the same formula with the distance converted from metres to km.
  Since all masts have the same height, it differs from "mobile-env" by the same
  constant on every link, so every dB comparison between cells, and with it
  every A3 decision, is unchanged; only absolute levels move. The distance is
  at least 1 m: mobile-env truncates positions to whole metres
  (`BaseStation.point`, `UserEquipment.point`), so a user in the same 1 m
  square as a site gets distance 0, and log10(0 + 1e-16) gives a path loss of
  about -405 dB in mobile-env's own code.
- "umi": TR 38.901 UMi-Street Canyon NLOS (Table 7.4.1-1), max(PL_LOS, PL'_NLOS)
  with the table's 10 m masts and 1.5 m users (the layout's 50 m masts are not
  used), at mobile-env's 2.5 GHz, 2D distance at least 10 m (the table's lower
  limit). Use it with its shadowing, 7.82 dB and 13 m decorrelation (Table 7.5-6).
- "umi_los": the same UMi-Street Canyon with a LOS or NLOS state per link: this function gives PL_UMi-LOS, and
  `mro.shadowing.UmiLosShadowing` adds, per cell and position, the state's shadowing and, in NLOS, the NLOS
  excess max(PL_LOS, PL'_NLOS) - PL_LOS (TR 38.901 V19.5.0 Tables 7.4.1-1, 7.4.2-1, 7.5-6, 7.6.3.1-2, 7.6.3.3).
- "umi_manhattan": ITU-R M.2135-1 / TR 36.814 UMi on a street grid: this function gives the UMi LoS loss of the
  distance, and `mro.manhattan.ManhattanChannel` adds, per cell and position, the street-corner excess and the
  shadowing (run register R49).

SINR follows the proposal's Eq. 4 with every other cell transmitting (full load):

    SINR_u,j = P_u,j / (sum over m != j of P_u,m + N)

or, with cell loads rho_m in [0, 1] (`load`), the load-coupled form (Siomina and Yuan 2012, Eq. 3):

    SINR_u,j = P_u,j / (sum over m != j of rho_m P_u,m + N)
"""
import functools
import math

import numpy as np

PATHLOSS_MODELS = ("mobile-env", "hata-km", "umi", "umi_los", "umi_manhattan")
UMI_BS_HEIGHT_M, UMI_UT_HEIGHT_M, UMI_MIN_DISTANCE_M = 10.0, 1.5, 10.0  # TR 38.901 Table 7.4.1-1, UMi
SPEED_OF_LIGHT = 3.0e8
STREET_WIDTH_M, M2135_MIN_DISTANCE_M = 20.0, 10.0  # ITU-R M.2135-1 Table A1-2 / TR 36.814 Table B.1.2.1-1, UMi
EPSILON = 1e-16  # mobile-env adds the same epsilon to the distance to avoid log(0)
MIN_DISTANCE_M = 1.0


@functools.lru_cache(maxsize=None)
def _hata_terms(f, hb, hu):
    """The distance-independent terms of mobile-env's Hata formula (same expressions, computed once)."""
    ch = 0.8 + (1.1 * np.log10(f) - 0.7) * hu - 1.56 * np.log10(f)
    tmp_1 = 69.55 - ch + 26.16 * np.log10(f) - 13.82 * np.log10(hb)
    tmp_2 = 44.9 - 6.55 * np.log10(hb)
    return tmp_1, tmp_2


def hata_pathloss_db(bs, ue, distance_km):
    """Okumura-Hata urban path loss as written in mobile-env 2.1.0 (`OkumuraHata.power_loss`)."""
    tmp_1, tmp_2 = _hata_terms(bs.frequency, bs.height, ue.height)
    return tmp_1 + tmp_2 * np.log10(distance_km + EPSILON)


def mobile_env_distance_m(bs, ue):
    """The distance mobile-env uses: `bs.point.distance(ue.point)`, with both positions truncated to integers.

    Computed without building shapely points (about a third of the run time);
    with integer coordinates both give the correctly rounded sqrt of the same
    integer, so the result is identical (checked in the tests).
    """
    dx = int(bs.x) - int(ue.x)
    dy = int(bs.y) - int(ue.y)
    return math.sqrt(dx * dx + dy * dy)


def umi_los_pathloss_db(distance_2d_m, fc_ghz, h_bs=UMI_BS_HEIGHT_M, h_ut=UMI_UT_HEIGHT_M):
    """TR 38.901 Table 7.4.1-1, UMi-Street Canyon LOS: PL1 up to the breakpoint d'BP, PL2 beyond (h_E = 1 m)."""
    d2 = max(distance_2d_m, UMI_MIN_DISTANCE_M)
    d3 = math.hypot(d2, h_bs - h_ut)
    breakpoint = 4.0 * (h_bs - 1.0) * (h_ut - 1.0) * fc_ghz * 1e9 / SPEED_OF_LIGHT
    if d2 <= breakpoint:
        return 32.4 + 21.0 * math.log10(d3) + 20.0 * math.log10(fc_ghz)
    return (32.4 + 40.0 * math.log10(d3) + 20.0 * math.log10(fc_ghz)
            - 9.5 * math.log10(breakpoint ** 2 + (h_bs - h_ut) ** 2))


def umi_nlos_pathloss_db(distance_2d_m, fc_ghz, h_bs=UMI_BS_HEIGHT_M, h_ut=UMI_UT_HEIGHT_M):
    """TR 38.901 Table 7.4.1-1, UMi-Street Canyon NLOS: max(PL_UMi-LOS, PL'_UMi-NLOS), d3D in m, fc in GHz."""
    d3 = math.hypot(max(distance_2d_m, UMI_MIN_DISTANCE_M), h_bs - h_ut)
    nlos = 35.3 * math.log10(d3) + 22.4 + 21.3 * math.log10(fc_ghz) - 0.3 * (h_ut - 1.5)
    return max(umi_los_pathloss_db(distance_2d_m, fc_ghz, h_bs, h_ut), nlos)


def m2135_umi_los_pathloss_db(d, fc_ghz, h_bs=UMI_BS_HEIGHT_M, h_ut=UMI_UT_HEIGHT_M):
    """ITU-R M.2135-1 Table A1-2 (= TR 36.814 Table B.1.2.1-1), UMi LoS, 2D distance at least 10 m (arrays too)."""
    d = np.maximum(np.asarray(d, dtype=float), M2135_MIN_DISTANCE_M)
    bp = 4.0 * (h_bs - 1.0) * (h_ut - 1.0) * fc_ghz * 1e9 / SPEED_OF_LIGHT
    near = 22.0 * np.log10(d) + 28.0 + 20.0 * math.log10(fc_ghz)
    far = (40.0 * np.log10(d) + 7.8 - 18.0 * math.log10(h_bs - 1.0) - 18.0 * math.log10(h_ut - 1.0)
           + 2.0 * math.log10(fc_ghz))
    return np.where(d < bp, near, far)


def umi_los_probability(distance_2d_m):
    """TR 38.901 Table 7.4.2-1, UMi-Street Canyon: 1 up to 18 m, then 18/d + exp(-d/36) (1 - 18/d)."""
    d = np.asarray(distance_2d_m, dtype=float)
    far = np.maximum(d, 18.0)
    return np.where(d <= 18.0, 1.0, 18.0 / far + np.exp(-far / 36.0) * (1.0 - 18.0 / far))


def pathloss_db(core, bs, ue, model="mobile-env"):
    if model == "mobile-env":
        return core.channel.power_loss(bs, ue)
    if model == "hata-km":
        return hata_pathloss_db(bs, ue, max(mobile_env_distance_m(bs, ue), MIN_DISTANCE_M) / 1000.0)
    if model == "umi":
        return umi_nlos_pathloss_db(mobile_env_distance_m(bs, ue), bs.frequency / 1000.0)
    if model == "umi_los":
        return umi_los_pathloss_db(mobile_env_distance_m(bs, ue), bs.frequency / 1000.0)
    if model == "umi_manhattan":
        return float(m2135_umi_los_pathloss_db(mobile_env_distance_m(bs, ue), bs.frequency / 1000.0))
    raise ValueError(f"unknown path loss model {model!r}, expected one of {PATHLOSS_MODELS}")


def received_power_dbm(core, stations, ue, pathloss="mobile-env", shadowing_db=None):
    """Received power of `ue` from each station: transmit power minus path loss minus shadowing."""
    rx = np.array([bs.tx_power - pathloss_db(core, bs, ue, pathloss) for bs in stations], dtype=float)
    if shadowing_db is not None:
        rx = rx - shadowing_db
    return rx


def noise_dbm(ue):
    """Noise power of `ue` in dBm (mobile-env stores it in mW)."""
    return 10.0 * np.log10(ue.noise)


def snr_db(core, stations, ue):
    """SNR of `ue` from each station in dB, equal to mobile-env's own SNR in dB."""
    return received_power_dbm(core, stations, ue) - noise_dbm(ue)


def sinr_db(rx_dbm, noise_power_dbm, load=1.0):
    """SINR from each cell in dB (Eq. 4); `load` (scalar or per cell, 1 = full load) scales each cell's interference."""
    p = 10.0 ** (np.asarray(rx_dbm, dtype=float) / 10.0)
    others = ~np.eye(p.shape[0], dtype=bool)
    interference = (p * load)[None, :] * others
    return 10.0 * np.log10(p / (interference.sum(axis=1) + 10.0 ** (noise_power_dbm / 10.0)))


RS_RES_PER_RB = 2  # cell-specific reference signal REs per resource block in an RS-bearing symbol, one antenna port
RES_PER_RB = 12
RS_SYMBOLS_PER_SUBFRAME = 4  # OFDM symbols with CRS in a subframe, one antenna port, normal CP (TS 36.211 6.10.1.2)
SYMBOLS_PER_SUBFRAME = 14


def pa_total_power_db(pa_db):
    """Change of a cell's transmit power in dB when its data REs are P_A dB above its CRS REs (TS 36.213 5.2), with
    rho_B = rho_A (P_B = 0 for one antenna port, TS 36.213 Table 5.2-1). Per resource block and subframe: 8 CRS REs
    and 160 data REs, so 10 log10((8 + 160 x 10^(P_A/10)) / 168): 0.96, 1.92 and 2.90 dB at P_A 1, 2 and 3 dB.
    [My simplification: the control region's REs are counted as data REs.]"""
    rs = RS_SYMBOLS_PER_SUBFRAME * RS_RES_PER_RB
    data = SYMBOLS_PER_SUBFRAME * RES_PER_RB - rs
    return 10.0 * np.log10((rs + data * 10.0 ** (np.asarray(pa_db, dtype=float) / 10.0)) / (rs + data))


def rsrq_db(rx_dbm, noise_power_dbm, load=1.0):
    """RSRQ of each cell in dB (TS 36.214 5.1.3: N x RSRP / carrier RSSI over N resource blocks).

    Per resource block of an RS-bearing OFDM symbol, cell j sends its 2 reference REs always and its 10 data REs a
    share `load` of the time, so the RSSI per RE is sum_j p_j (2 + 10 rho_j) / 12 plus the noise, the serving cell
    included; RSRP is the power of one RE. So RSRQ = p_i / (sum_j p_j (2 + 10 rho_j) + 12 n): -3 dB alone and empty,
    -10.8 dB alone at full load (the usual LTE range ends). Unlike RSRP it falls with the load of every cell."""
    p = 10.0 ** (np.asarray(rx_dbm, dtype=float) / 10.0)
    rho = np.broadcast_to(np.asarray(load, dtype=float), p.shape)
    data = RES_PER_RB - RS_RES_PER_RB
    rssi = (p * (RS_RES_PER_RB + data * rho)).sum() + RES_PER_RB * 10.0 ** (noise_power_dbm / 10.0)
    return 10.0 * np.log10(p / rssi)


def sinr_db_samples(rx_dbm, noise_power_dbm, load=1.0):
    """`sinr_db` for each row of `rx_dbm` (one row per time sample, one column per cell)."""
    p = 10.0 ** (np.asarray(rx_dbm, dtype=float) / 10.0)
    others = ~np.eye(p.shape[1], dtype=bool)
    interference = (p * load)[:, None, :] * others[None]
    return 10.0 * np.log10(p / (interference.sum(axis=2) + 10.0 ** (noise_power_dbm / 10.0)))
