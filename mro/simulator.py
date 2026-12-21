"""Serving-cell and handover simulation on top of mobile-env (proposal, Phases 1 and 2).

Every active user always has exactly one serving cell. At the first step a user
attaches to the cell with the highest measured value. After that, a handover to
neighbour n happens when the A3 entering condition (Eq. 1) holds with
Ocn = CIO[serving, n], the CIO matrix being in dB and rounded to Q-OffsetRange,
for the time-to-trigger (`mro.handover.HandoverDecider`). If several neighbours
are ready, the one with the largest A3 margin is chosen.

mobile-env only moves the users: `advance` runs the movement part of
mobile-env's `step` (move every active user, update the active set, advance
time) and skips the rest, which with no connections only computes data rates,
rewards and an observation of every user-site SNR that is never used (about
two thirds of the run time). It gives the same positions as stepping mobile-env
with no-operation actions (checked in the tests). Its connect/disconnect
actions are never used.

`ChannelConfig` holds the Phase 2 channel model. Its defaults switch every part
off and give the Phase 1 simulator exactly (checked in the tests):

- `pathloss`: "mobile-env", "hata-km", "umi" or "umi_los" (`mro.radio`).
- `shadowing_std_db`, `shadowing_dcorr_m`: correlated shadowing, one fixed map
  per cell and seed (`mro.shadowing`). "umi_los" brings its own state-dependent
  shadowing (`mro.shadowing.UmiLosShadowing`), so it needs these at 0.
- `shadowing_site_corr`: correlation between the sites' shadowing maps (0 = independent).
- `metric`: what A3 compares, "power" (received power, dBm), "sinr" (Eq. 4,
  dB, with the cells' load) or "rsrq" (TS 36.214 5.1.3, `mro.radio.rsrq_db`, dB,
  with the cells' load); TS 38.331 MeasTriggerQuantity allows all three.
- `filter_k`: L3 filter coefficient applied to the metric (Eq. 3,
  `mro.l3filter`); 0 is no filtering.
- `whole_map`: let random-waypoint movement use the whole layout. mobile-env
  builds its movement area from the default 200 x 200 size, so in the large
  (300 x 300) and medium (200 x 300) layouts users never reach part of the map.
- `step_s`: the duration of one step in seconds. mobile-env states no time
  unit; its default speed of 1.5 is a walking speed if a step is 1 s and a map
  unit is 1 m (an inference), so `step_s = 1` is mobile-env as it is. With a
  shorter step, users move `speed * step_s` metres per step; time-to-trigger,
  the L3 filter and the RLF timer are still counted in steps.
- `vehicle_share`, `vehicle_speed_mps`: two speed groups. A seeded random
  `vehicle_share` of the users move at `vehicle_speed_mps`, the rest at
  `pedestrian_speed_mps` (mobile-env's 1.5).
- `fast_fading`: multipath fast fading on every link, EPA for pedestrians and
  EVA for vehicles (`mro.fading`), sampled every 10 ms as in TR 36.839. Each
  step then has 20 samples (200 ms). The received power of a step is the
  linear mean of its samples (RSRP is a linear average, TS 36.214) and the
  SINR of a step is the mean in dB of the samples' SINR (Eq. 4 on each
  sample). [My choice: the mean in dB stands in for the filtered wideband CQI
  of TR 36.839, as the CQI index grows about linearly with the SINR in dB.]
  Radio link monitoring checks Qout on the step's 200 ms and Qin on its last
  100 ms (TR 36.839 section 5.2.1.2). Needs `step_s = 0.2`.
- `window_fading_n_eff`: a simpler fast fading (0 is off). Each step, every
  link's power is multiplied by one gain G ~ Gamma(N, 1/N), the moment-matched
  law of the linear mean of a Rayleigh link over the step's 10 ms samples and
  the band, with N from `mro.fading.window_n_eff`. The same gain enters the
  RSRP sample and the step's SINR (TR 36.839 filters the L1 samples linearly).
  [Approximations: consecutive steps fade independently (their correlation is
  below 0.2 for walkers at 200 ms), and Qin uses the step's SINR.] Needs
  `step_s = 0.2`, the window the gain is computed for. `window_fading_law`
  "lognormal" draws G from the lognormal law with the same mean 1 and variance
  1/N instead (a check of the law's shape).
- `hotspot_count` > 0: uneven user density (`mro.mobility.HotspotWaypoints`):
  a share `hotspot_share` of the start points and waypoints falls in discs of
  `hotspot_radius_m` around the network's hotspot centres. `hotspot_mode`
  "start" puts only the start points there (a crowd that disperses), "waypoints"
  only the waypoints (users gathering from a uniform start).
- `flow_share` > 0: one-way flow (`mro.mobility.OneWayRing`, a probe): that
  share of the users walk round the map centre in the network's direction, at
  radii `flow_radii` x half the shorter side of the map.
- `mobility` "bounce": TR 36.839 5.4.4 movement (`mro.mobility.StraightBounce`)
  instead of the random waypoint: straight lines at constant speed, a random
  new direction at the map edge.
- `pathloss` "umi_manhattan" with `street_pitch_m` > 0: a street grid of that
  pitch, each site moved to its nearest street, and the ITU-R M.2135-1 / TR
  36.814 UMi Manhattan-grid path loss with its shadowing (`mro.manhattan`);
  `mobility` "streets" keeps the walkers on the streets, turning at a crossing
  left or right with probability `turn_prob` each (run register R49).
- `admission_max_users` > 0: admission control. A handover into a cell that
  already serves that many users (at the end of the previous step) is rejected,
  as with the X2AP cause "No Radio Resources Available in Target Cell" (TS
  36.423); the user stays and A3 may trigger again. Re-establishment after a
  radio link failure is always admitted. Rejections are in `result.rejections`;
  a radio link failure that re-establishes on a cell which refused the user
  while T310 ran (the last `rlf_steps` steps) has type "rejection": the
  admission limit, not the handover parameters, caused it (TS 36.300 22.4.2.2
  would call it too-late), so it is no CIO label and no MRO problem
  [outside review of 05.12.2026; checked: 82 of 83 too-late failures of the
  capacity models follow such a refusal].
- `load_demand` > 0: load-coupled interference (Siomina and Yuan 2012, Eq. 1
  and 3). Each user needs `load_demand` bit/s/Hz of its cell's band, so cell m
  is busy a share rho_m = min(1, sum over its users of load_demand /
  log2(1 + SINR_u)) of the time and its interference counts rho_m times (Eq.
  4 with `mro.radio.sinr_db`'s `load`). [Solved one step behind: the loads of
  a step come from the SINRs of the step before (a walker moves 0.17 m in a 200
  ms step); the first step is at full load.] With `metric` "power", A3 stays on
  RSRP, which does not depend on load (TS 36.214 5.1.1); "sinr" and "rsrq" see it.
  The loads per step are in `result.cell_load`.
- `rsrp_error_db` > 0: RSRP measurement error, a zero-mean Gaussian of this
  standard deviation on every cell's measurement of each step, before the L3
  filter (TR 36.839 Table 5.2.4.1: 1.216 dB, the deviation that keeps 90 % of
  the errors within +-2 dB). Radio link monitoring and the handover failure
  checks use the true SINR (the same table: no measurement error there).
  [Independent per 200 ms step: my reading; TR 36.839 gives no correlation.]
- `interference_boost_db`: a positive control for the directed methods (0 is
  off; a probe, not a 3GPP model). The interference of the network's
  `interference_boost_cells` cells with the largest best-server area (strongest
  RSRP on a 5 m grid, with the network's shadowing and power plan) counts this
  much more in every SINR; their RSRP, so A3, is unchanged. Entering such a cell
  is then harder than leaving it: a known direction difference. This is the
  form of a per-cell PDSCH-to-CRS power offset (P_A, TS 36.213 5.2; TS 36.331
  p-a in {-6, -4.77, -3, -1.77, 0, 1, 2, 3} dB): CRS, so RSRP and the CRS-based
  link SINR of the serving cell, do not see it; the data REs a cell sends as
  interference do. `interference_cut_db` lowers the interference of as many
  cells with the smallest best-server area by that much (0 is off).
  `interference_rest_db` lowers the interference of every cell that is not one
  of the `interference_boost_cells` by that much (0 is off): with
  `interference_boost_db` 0 and 6 it is the plan p-a 0 dB on the widest cells and
  -6 dB on the rest, inside the p-a list (run register R92).
  `zone_boost_db`: an edge-only probe (0 is off; a probe, not a 3GPP model).
  On `zone_edges` borders (i, j) with no cell in two of them (largest area of
  "j strongest, i second within `zone_margin_db`" on the 5 m grid), a user whose
  strongest cell is j and second strongest i within `zone_margin_db` sees every
  cell's interference this much stronger; RSRP, so A3, is unchanged. Handover
  i -> j (made on j's side of the border) is then harder than j -> i, and no
  other border of i or j changes: a direction difference that one bias per cell
  (CRE) cannot express (run register R109). With `zone_cycle` the probe
  borders are instead the three borders of one triangle of cells, all boosted
  the same way round (i -> j, j -> k, k -> i), and `zone_edges` is ignored: at
  a fixed common level, one bias per cell cannot make all three edges easier
  than their reverses, since W_ij - W_ji = 2(c_j - c_i) sums to 0 around the
  cycle (run register R111).
  `crowd_max_users` > 0 (needs `load_demand` > 0): a static border crowd after
  TR 36.839 5.5.4.2 / R2-122522 (background users at cell borders that only
  load the cells; handover statistics, labels and features come from the
  walkers alone). Each cell m gets a cluster of a whole number of users drawn
  uniformly from [`crowd_min_users`, `crowd_max_users`] (TR 36.814 Config 2:
  [10-100] per macro cell; the draw law is ours), dropped uniformly in a disk of
  `crowd_radius_m` around a point of m's border (5 m grid points where m is
  strongest and the second cell within `crowd_margin_db`), all drawn from the
  network seed. Each background user needs `load_demand` bit/s/Hz of the
  strongest cell by RSRP (it never hands over and has no RSRP error) and adds
  load_demand / log2(1 + SINR) to that cell's load, as a walker does
  (run register R110).
  `pa_constant_total_power`: the same P_A plan at an unchanged total transmit
  power (run register R78): the CRS of such a cell is lowered by
  `mro.radio.pa_total_power_db` of its P_A (2.90 dB at +3 dB), so its RSRP,
  RSRQ, the A3 measurement, cell selection at attach and re-establishment and
  the CRS-based link SINR of a user it serves all drop by that much, while its
  data REs stay P_A above its CRS (so about where they were: +0.1 dB at +3 dB).
- `pedestrian_speed_spread_mps` > 0: each walker keeps its own speed, uniform
  within this much of `pedestrian_speed_mps` (drawn from the traffic seed).
- `layout_scale`: the layout's sites, map and user positions times this factor
  (1 is the layout as it is), to reach a 3GPP inter-site distance; the users'
  speed, the path loss and the shadowing stay physical (metres). The movement
  draws the same random numbers, so a run is the same traffic on a larger map.
- `legacy_a3_offset_db`, `legacy_a3_share`: an A3 offset per serving cell set
  before MRO and left alone by it (MRO tunes the CIO only, TS 28.313): each
  cell, drawn from the network seed, has this extra offset with this
  probability (0 is off). The A3 decision sees CIO_ij - a_i; the CIO matrix
  that MRO controls and that the results record is unchanged.
- `power_boost_db`: a power plan (0 is off). Half of the cells, drawn from the
  network seed, transmit this much more on every signal, so their RSRP and the
  interference they cause rise alike. `power_boost_cells` (0 = half, rounded
  down) sets how many cells; a negative `power_boost_db` makes them weaker.

`rlf` (an `mro.labels.RlfConfig`, None by default, which is Phase 1) adds radio
link failures on the serving cell's SINR, re-establishment on the strongest
cell, and the TS 36.300 failure type of each failure (`mro.labels`).
`execution` (a `HandoverExecution`, None by default) adds handover failures
during the handover procedure (TR 36.839).
"""
from dataclasses import dataclass, field

import copy

import gymnasium as gym
import numpy as np

import mobile_env  # noqa: F401  (registers the mobile-env environments)

from mro.handover import HandoverDecider
from mro.l3filter import L3Filter
from mro.manhattan import ManhattanChannel, StreetGrid, StreetWalk
from mro.fading import SAMPLE_S, UserFading
from mro.labels import RadioLinkMonitor, classify_rlf
from mro.mobility import HOTSPOT_MODES, HotspotWaypoints, OneWayRing, StraightBounce
from mro.qoffset import round_cio_matrix
from mro.radio import (PATHLOSS_MODELS, noise_dbm, pa_total_power_db, received_power_dbm, rsrq_db, sinr_db,
                       sinr_db_samples)
from mro.shadowing import ShadowingMap, UmiLosShadowing

# Version of the simulator's behaviour under its defaults. Bump it whenever a default changes what a run produces: the
# run caches carry it in their tag (experiments/phase3/common.py), so runs of an older version are never reused, and
# docs/parameter_registry.json pins the defaults of each version (tests/test_parameter_registry.py).
# 1: up to 07.12.2026. 2: HandoverExecution.t310_triggered_counts True (run register R80).
SIM_VERSION = 2
METRICS = ("power", "sinr", "rsrq")
SPEED_STREAM = 2410  # keeps the choice of vehicle users apart from the other random streams
WALKER_SPEED_STREAM = 2411  # each walker's own speed when `pedestrian_speed_spread_mps` > 0
WINDOW_FADING_STREAM = 6271  # the window fading's random stream
WINDOW_FADING_LAWS = ("gamma", "lognormal")
MOBILITY_MODELS = ("waypoint", "bounce", "streets")
POWER_PLAN_STREAM = 8317  # the power plan's choice of cells
LEGACY_A3_STREAM = 8318  # the choice of cells with a legacy A3 offset
MEASUREMENT_ERROR_STREAM = 3683  # the RSRP measurement error's random stream
CROWD_STREAM = 8319  # the border crowd's cluster centres, sizes and positions


@dataclass(frozen=True)
class ChannelConfig:
    pathloss: str = "mobile-env"
    shadowing_std_db: float = 0.0
    shadowing_dcorr_m: float = 50.0
    shadowing_site_corr: float = 0.0
    metric: str = "power"
    filter_k: int = 0
    whole_map: bool = False
    vehicle_share: float = 0.0
    vehicle_speed_mps: float = 30.0 / 3.6
    pedestrian_speed_mps: float = 1.5
    pedestrian_speed_spread_mps: float = 0.0
    step_s: float = 1.0
    fast_fading: bool = False
    window_fading_n_eff: float = 0.0
    window_fading_law: str = "gamma"
    power_boost_db: float = 0.0
    power_boost_cells: int = 0
    hotspot_count: int = 0
    hotspot_radius_m: float = 30.0
    hotspot_share: float = 0.5
    hotspot_mode: str = "both"
    admission_max_users: float = 0.0
    load_demand: float = 0.0
    flow_share: float = 0.0
    rsrp_error_db: float = 0.0
    flow_radii: tuple = (0.2, 0.9)
    mobility: str = "waypoint"
    interference_boost_db: float = 0.0
    interference_boost_cells: int = 3
    interference_cut_db: float = 0.0
    interference_rest_db: float = 0.0
    zone_boost_db: float = 0.0
    zone_edges: int = 3
    zone_margin_db: float = 6.0
    zone_cycle: bool = False
    crowd_min_users: int = 0
    crowd_max_users: int = 0
    crowd_radius_m: float = 10.0
    crowd_margin_db: float = 3.0
    pa_constant_total_power: bool = False
    legacy_a3_offset_db: float = 0.0
    legacy_a3_share: float = 0.0
    layout_scale: float = 1.0
    street_pitch_m: float = 0.0
    turn_prob: float = 0.25

    def __post_init__(self):
        if self.pathloss not in PATHLOSS_MODELS:
            raise ValueError(f"pathloss must be one of {PATHLOSS_MODELS}")
        if self.pathloss == "umi_los" and self.shadowing_std_db:
            raise ValueError('pathloss "umi_los" has its own LOS/NLOS shadowing; set shadowing_std_db to 0')
        if self.metric not in METRICS:
            raise ValueError(f"metric must be one of {METRICS}")
        if not 0.0 <= self.vehicle_share <= 1.0:
            raise ValueError("vehicle_share must be between 0 and 1")
        if self.step_s <= 0.0:
            raise ValueError("step_s must be positive")
        if self.fast_fading and abs(self.step_s - 0.2) > 1e-12:
            raise ValueError("fast fading follows TR 36.839's 200 ms Qout window, so it needs step_s = 0.2")
        if self.window_fading_n_eff < 0.0:
            raise ValueError("window_fading_n_eff must be 0 (off) or positive")
        if self.window_fading_n_eff > 0.0 and (self.fast_fading or abs(self.step_s - 0.2) > 1e-12):
            raise ValueError("the window fading replaces fast_fading and is computed for step_s = 0.2")
        if self.window_fading_law not in WINDOW_FADING_LAWS:
            raise ValueError(f"window_fading_law must be one of {WINDOW_FADING_LAWS}")
        if self.load_demand < 0.0:
            raise ValueError("load_demand must be 0 (full load) or positive")
        if self.rsrp_error_db < 0.0:
            raise ValueError("rsrp_error_db must be 0 (off) or positive")
        if not 0.0 <= self.flow_share <= 1.0:
            raise ValueError("flow_share must be between 0 and 1")
        if self.mobility not in MOBILITY_MODELS:
            raise ValueError(f"mobility must be one of {MOBILITY_MODELS}")
        if not 0.0 <= self.pedestrian_speed_spread_mps < self.pedestrian_speed_mps:
            raise ValueError("pedestrian_speed_spread_mps must be in [0, pedestrian_speed_mps)")
        if self.layout_scale <= 0.0:
            raise ValueError("layout_scale must be positive")
        if self.hotspot_mode not in HOTSPOT_MODES:
            raise ValueError(f"hotspot_mode must be one of {HOTSPOT_MODES}")
        if min(self.interference_boost_db, self.interference_cut_db, self.interference_rest_db,
               self.interference_boost_cells) < 0:
            raise ValueError("interference_boost_db, interference_cut_db, interference_rest_db and "
                             "interference_boost_cells must not be negative")
        if min(self.zone_boost_db, self.zone_edges, self.zone_margin_db) < 0:
            raise ValueError("zone_boost_db, zone_edges and zone_margin_db must not be negative")
        if self.zone_cycle and not self.zone_boost_db:
            raise ValueError("zone_cycle chooses the probe borders, so it needs zone_boost_db > 0")
        if not 0 <= self.crowd_min_users <= self.crowd_max_users or min(self.crowd_radius_m,
                                                                         self.crowd_margin_db) < 0:
            raise ValueError("need 0 <= crowd_min_users <= crowd_max_users and a non-negative crowd radius and margin")
        if self.crowd_max_users and not self.load_demand:
            raise ValueError("a border crowd only adds load, so it needs load_demand > 0")
        if self.interference_rest_db and self.interference_cut_db:
            raise ValueError("interference_rest_db already sets the narrowest cells; use it without interference_cut_db")
        if self.mobility == "bounce" and self.hotspot_count:
            raise ValueError("hotspots shape the waypoints, so they need mobility 'waypoint'")
        if (self.pathloss == "umi_manhattan") != (self.street_pitch_m > 0.0):
            raise ValueError('pathloss "umi_manhattan" needs a street_pitch_m > 0, and only it uses one')
        if self.pathloss == "umi_manhattan" and self.shadowing_std_db:
            raise ValueError('pathloss "umi_manhattan" has its own LoS/NLoS shadowing; set shadowing_std_db to 0')
        if self.pa_constant_total_power and not (self.interference_boost_db or self.interference_cut_db
                                                 or self.interference_rest_db):
            raise ValueError("pa_constant_total_power needs a P_A plan (interference_boost_db, interference_cut_db or "
                             "interference_rest_db)")
        if not 0.0 <= self.legacy_a3_share <= 1.0 or (self.legacy_a3_share > 0) != (self.legacy_a3_offset_db != 0):
            raise ValueError("legacy_a3_share in [0, 1] and legacy_a3_offset_db go together (both set or both 0)")
        if self.mobility == "streets" and (self.pathloss != "umi_manhattan" or self.hotspot_count or self.flow_share):
            raise ValueError('mobility "streets" needs the grid of pathloss "umi_manhattan" and no hotspots or flow')
        if not 0.0 <= self.shadowing_site_corr < 1.0 or (self.shadowing_site_corr and not self.shadowing_std_db):
            raise ValueError("shadowing_site_corr must be in [0, 1) and needs shadowing_std_db > 0")
        if not 0.0 <= self.turn_prob <= 0.5:
            raise ValueError("turn_prob must be in [0, 0.5]")


PHASE1 = ChannelConfig()


@dataclass(frozen=True)
class HandoverExecution:
    """Handover failures during the procedure, after TR 36.839 (section 5.2.1).

    TR 36.839 splits a handover into state 2 (A3 entering condition met, until
    the handover command is received: time-to-trigger plus 50 ms preparation)
    and state 3 (command received, until handover complete: 40 ms execution).
    A handover failure is counted if T310 has been triggered or is running when the command arrives
    (state 2) or if the target's wideband CQI is below Qout at the end of the
    execution time (state 3). Both fit inside one 200 ms step, so both checks
    are made at the step of the handover decision:

    - state 2: the handover is cancelled, the user stays on the source cell and
      T310 keeps running; a radio link failure follows if T310 expires (TR
      36.839 5.4.1, large-area simulations: "the UE is not removed from the
      simulation and T310 is kept running"). It counts as one handover failure per
      T310 run: later A3 triggers while T310 still runs are not new attempts.
    - state 3: the user re-establishes on the strongest cell, and the failure
      gets its TS 36.300 type with the handover source -> target as the last
      handover: on the source it is too-early, on a third cell wrong-cell.

    The state-3 check uses the target's SINR at the end of the execution time,
    `preparation_s + execution_s` after the step of the decision (TR 36.839
    Table 5.2.4.1: 50 ms and 40 ms). TR 36.839 (section 5.2.1.3) compares the
    target's "downlink filtered average wideband CQI" with Qout, filtered as
    for radio link monitoring, where Qout is checked on a 200 ms window. With
    fast fading the check therefore uses the mean in dB of the
    `state3_samples` 10 ms samples ending at that time: 20 samples = 200 ms
    (the default), the same window and the same mean in dB as the Qout check
    of T310. [My choice, as for T310: the mean in dB stands in for the
    filtered CQI; the large-scale part of the window is the step's own, since
    the user moves less than 2 m in 200 ms.] `state3_samples = 1` is the first
    implementation (one 10 ms sample at that time, used for the results saved
    before 17.11.2026); a single deep fade then fails the handover, which
    TR 36.839's filter rules out. Without fast fading the check uses the step's
    SINR (nothing changes within a step).

    `t310_triggered_counts`: TR 36.839 (V11.1.0, 5.2.1.3, state-2 criterion 1) counts a state-2 failure when "Timer
    T310 has been triggered or is running when the HO_CMD is received by the UE" (quoted in
    docs/standards/tr36839_def3.md). A3 is evaluated once per 200 ms step (Table 5.2.4.1: L1 measurement period 200 ms) and
    the command arrives `preparation_s` after the decision, while Qout is checked on the 200 ms window ending at the
    step (section 5.2.1.3). A source SINR below Qout at the decision step therefore means that T310 was triggered
    before the command arrived. True (the default since 07.12.2026, SIM_VERSION 2) counts such a handover as a
    state-2 failure, and T310 starts on the source at that step. False looks only at a T310 started on an earlier
    step, so the handover of such a step succeeds: the rule of every result before 07.12.2026, kept for the
    historical models [definition audit of 07.12.2026, run register R80: on dirgnn_umi_meas at Hys_eff 2, 4.9
    handovers per run were of this kind].
    """
    preparation_s: float = 0.050
    execution_s: float = 0.040
    state3_samples: int = 20
    t310_triggered_counts: bool = True

    def __post_init__(self):
        if self.state3_samples < 1 or int(self.state3_samples) != self.state3_samples:
            raise ValueError("state3_samples must be a whole number of 10 ms samples, at least 1")


@dataclass
class SimulationResult:
    num_stations: int
    cio_db: np.ndarray
    events: list = field(default_factory=list)       # one dict per handover
    user_steps: list = field(default_factory=list)   # one dict per active user per step
    failures: list = field(default_factory=list)     # one dict per radio link failure
    handover_failures: list = field(default_factory=list)  # one dict per TR 36.839 handover failure
    rejections: list = field(default_factory=list)  # one dict per handover refused by admission control
    cell_load: list = field(default_factory=list)  # with load coupling: the loads rho of each step
    interference_weight: np.ndarray = None  # per-cell P_A / positive-control weight of `interference_weight`
    zone_edges: list = None  # (source, target) borders of the edge-only probe (`zone_edges`)
    crowd: dict = None  # the border crowd (`border_crowd`): centres, users per cluster, users served per cell


def make_env(env_name, seed, whole_map=False, max_steps=None):
    """Create and reset the environment exactly as the prototype does for a fixed scenario.

    mobile-env ends an episode after 100 steps; a longer `max_steps` extends it
    (and the users' departure time with it).
    """
    config = {"seed": seed, "reset_rng_episode": True}
    if max_steps is not None and max_steps > 100:
        config.update({"EP_MAX_TIME": max_steps, "arrival_params": {"ep_time": max_steps}})
    env = gym.make(env_name, config=config)
    if whole_map:
        core = env.unwrapped
        if (core.movement.width, core.movement.height) != (core.width, core.height):
            size = {"width": core.width, "height": core.height}
            env.close()
            env = gym.make(env_name, config={**config, "movement_params": size})
    env.reset(seed=seed)
    return env


def advance(core):
    """One step of mobile-env's movement (the movement part of `MComCore.step`, mobile-env 2.1.0).

    Returns True once the episode's time is up, like mobile-env's `truncated`.
    """
    while True:
        for ue in core.active:
            ue.x, ue.y = core.movement.move(ue)
        core.active = sorted(
            [ue for ue in core.users.values() if ue.extime > core.time and ue.stime <= core.time],
            key=lambda ue: ue.ue_id,
        )
        core.time += 1
        # mobile-env skips ahead while no user is active
        if core.active or core.time_is_up:
            return core.time_is_up


def vehicle_users(num_users, share, seed):
    """Ids of the users in the vehicle group, fixed for each seed."""
    count = int(round(share * num_users))
    rng = np.random.default_rng([SPEED_STREAM, seed])
    return set(int(i) for i in rng.choice(num_users, size=count, replace=False))


def walker_speed(channel, seed, ue_id):
    """A walker's speed: `pedestrian_speed_mps`, or uniform within +-`pedestrian_speed_spread_mps` of it, per user."""
    if not channel.pedestrian_speed_spread_mps:
        return channel.pedestrian_speed_mps
    spread = channel.pedestrian_speed_spread_mps
    return np.random.default_rng([WALKER_SPEED_STREAM, seed, ue_id]).uniform(channel.pedestrian_speed_mps - spread,
                                                                              channel.pedestrian_speed_mps + spread)


def window_fading_db(channel, rng, num_stations):
    """One window gain per station in dB, mean 1 and variance 1 / N in linear terms (`window_fading_n_eff`)."""
    n = channel.window_fading_n_eff
    if channel.window_fading_law == "gamma":
        return 10.0 * np.log10(rng.gamma(n, 1.0 / n, num_stations))
    var_ln = np.log1p(1.0 / n)
    return 10.0 / np.log(10.0) * (rng.normal(-var_ln / 2, np.sqrt(var_ln), num_stations))


def legacy_a3_offsets_db(channel, num_stations, network_seed):
    """Per-serving-cell A3 offset already configured before MRO: `legacy_a3_offset_db` on each cell with probability
    `legacy_a3_share`, drawn from the network seed, 0 on the others."""
    rng = np.random.default_rng([LEGACY_A3_STREAM, network_seed])
    return np.where(rng.random(num_stations) < channel.legacy_a3_share, channel.legacy_a3_offset_db, 0.0)


def power_plan_db(channel, num_stations, network_seed):
    """Per-cell power above the layout's: `power_boost_db` on `power_boost_cells` cells (0: half, rounded down), drawn
    from the network seed, 0 on the rest."""
    boost = np.zeros(num_stations)
    if channel.power_boost_db:
        count = channel.power_boost_cells or num_stations // 2
        cells = np.random.default_rng([POWER_PLAN_STREAM, network_seed]).permutation(num_stations)[:count]
        boost[cells] = channel.power_boost_db
    return boost


def scale_layout(core, factor):
    """Multiply the sites, the map, the movement area and the users' start points by `factor`."""
    for bs in core.stations.values():
        bs.x, bs.y = bs.x * factor, bs.y * factor
    core.width, core.height = core.width * factor, core.height * factor
    core.movement.width, core.movement.height = core.movement.width * factor, core.movement.height * factor
    for ue in core.users.values():
        ue.x, ue.y = ue.x * factor, ue.y * factor


BOOST_GRID_M = 5.0  # grid of the best-server areas that choose the positive control's cells


def interference_weight(channel, core, stations, shadowing, boost):
    """Per-cell interference weight: 10^(interference_boost_db / 10) on the `interference_boost_cells` cells with
    the largest best-server area, 10^(-interference_cut_db / 10) on as many cells with the smallest, 1 on the others;
    10^(-interference_rest_db / 10) on every cell outside the widest (with interference_rest_db, cut is 0)."""
    weight = np.ones(len(stations))
    if not (channel.interference_boost_db or channel.interference_cut_db or channel.interference_rest_db):
        return weight
    probe = copy.copy(next(iter(core.users.values())))
    area = np.zeros(len(stations))
    for x in np.arange(BOOST_GRID_M / 2, core.width, BOOST_GRID_M):
        for y in np.arange(BOOST_GRID_M / 2, core.height, BOOST_GRID_M):
            probe.x, probe.y = x, y
            shadow = shadowing.values_db(x, y) if shadowing is not None else None
            area[np.argmax(received_power_dbm(core, stations, probe, channel.pathloss, shadow) + boost)] += 1
    order = np.argsort(-area, kind="stable")
    k = channel.interference_boost_cells
    weight[order[:k]] = 10.0 ** (channel.interference_boost_db / 10.0)
    weight[order[k:]] = 10.0 ** (-channel.interference_rest_db / 10.0)
    if channel.interference_cut_db:
        if 2 * k > len(stations):
            raise ValueError("interference_cut_db needs at most half of the cells in interference_boost_cells")
        weight[order[-k:]] = 10.0 ** (-channel.interference_cut_db / 10.0)
    return weight


def zone_edges(channel, core, stations, shadowing, boost):
    """Edge-only probe: `zone_edges` borders (source i, target j) with no cell in two of them, chosen by the largest
    area (5 m grid, the network's shadowing and power plan) where j is the strongest cell and i the second strongest
    within `zone_margin_db`, in that order of area."""
    if not channel.zone_boost_db:
        return []
    probe = copy.copy(next(iter(core.users.values())))
    area = {}
    for x in np.arange(BOOST_GRID_M / 2, core.width, BOOST_GRID_M):
        for y in np.arange(BOOST_GRID_M / 2, core.height, BOOST_GRID_M):
            probe.x, probe.y = x, y
            shadow = shadowing.values_db(x, y) if shadowing is not None else None
            rx = received_power_dbm(core, stations, probe, channel.pathloss, shadow) + boost
            second, best = np.argsort(rx, kind="stable")[-2:]
            if rx[best] - rx[second] < channel.zone_margin_db:
                area[int(second), int(best)] = area.get((int(second), int(best)), 0) + 1
    if channel.zone_cycle:
        cycle = zone_cycle(area)
        if not cycle:
            raise ValueError("zone_cycle: no three cells of this network border each other")
        return cycle
    chosen, used = [], set()
    for (i, j), _ in sorted(area.items(), key=lambda kv: (-kv[1], kv[0])):
        if i not in used and j not in used:
            chosen.append((i, j))
            used |= {i, j}
        if len(chosen) == channel.zone_edges:
            break
    return chosen


def zone_cycle(area):
    """The cyclic probe's borders [(i, j), (j, k), (k, i)]: the triangle and direction of rotation whose smallest
    directed zone area is the largest (ties: the smallest cells in order); [] if no three cells border each other."""
    cells = sorted({c for edge in area for c in edge})
    best, chosen = 0, []
    for i in cells:
        for j in cells:
            for k in cells:
                if len({i, j, k}) < 3 or i != min(i, j, k):
                    continue
                size = min(area.get((i, j), 0), area.get((j, k), 0), area.get((k, i), 0))
                if size > best:
                    best, chosen = size, [(i, j), (j, k), (k, i)]
    return chosen


def zone_factor(channel, edges, rx):
    """Interference factor of a user at received powers `rx`: 10^(zone_boost_db / 10) on the target side of a probe
    border (strongest cell j, second strongest i within zone_margin_db, (i, j) a probe border), else 1. `rx` is the
    mean received power before window fading and RSRP error (dirgnn_zone has neither; review K2)."""
    if not edges:
        return 1.0
    second, best = np.argsort(rx, kind="stable")[-2:]
    inside = (int(second), int(best)) in edges and rx[best] - rx[second] < channel.zone_margin_db
    return 10.0 ** (channel.zone_boost_db / 10.0) if inside else 1.0


def border_crowd(channel, core, stations, shadowing, boost, network_seed):
    """Static border crowd: the received power of each background user from each cell (one row per user), its serving
    cell (strongest RSRP) and a summary for the result; None when `crowd_max_users` is 0."""
    if not channel.crowd_max_users:
        return None
    rng = np.random.default_rng([CROWD_STREAM, network_seed])
    probe = copy.copy(next(iter(core.users.values())))

    def rx_at(x, y):
        probe.x, probe.y = x, y
        shadow = shadowing.values_db(x, y) if shadowing is not None else None
        return received_power_dbm(core, stations, probe, channel.pathloss, shadow) + boost

    border = {m: [] for m in range(len(stations))}
    for x in np.arange(BOOST_GRID_M / 2, core.width, BOOST_GRID_M):
        for y in np.arange(BOOST_GRID_M / 2, core.height, BOOST_GRID_M):
            rx = rx_at(x, y)
            second, best = np.argsort(rx, kind="stable")[-2:]
            if rx[best] - rx[second] < channel.crowd_margin_db:
                border[int(best)].append((x, y))
    centres, sizes, rows = [], [], []
    for m in range(len(stations)):
        size = int(rng.integers(channel.crowd_min_users, channel.crowd_max_users + 1))
        if not border[m] or not size:
            centres.append(None)
            sizes.append(0)
            continue
        cx, cy = border[m][int(rng.integers(len(border[m])))]
        r = channel.crowd_radius_m * np.sqrt(rng.random(size))
        a = 2.0 * np.pi * rng.random(size)
        xs = np.clip(cx + r * np.cos(a), 0.0, core.width)
        ys = np.clip(cy + r * np.sin(a), 0.0, core.height)
        rows += [rx_at(x, y) for x, y in zip(xs, ys)]
        centres.append((float(cx), float(cy)))
        sizes.append(size)
    rx = np.array(rows).reshape(-1, len(stations))
    serving = np.argmax(rx, axis=1)
    summary = {"centres": centres, "sizes": sizes,
               "served": np.bincount(serving, minlength=len(stations)).tolist()}
    return rx, serving, 10.0 * np.log10(probe.noise), summary


def crowd_demand(channel, crowd, interference):
    """Share of each cell's resources its background users need this step (`load_demand` / log2(1 + SINR) each)."""
    rx, serving, noise, _ = crowd
    sinr = sinr_db_samples(rx, noise, interference)[np.arange(len(serving)), serving]
    return np.bincount(serving, weights=channel.load_demand / np.log2(1.0 + 10.0 ** (sinr / 10.0)),
                       minlength=rx.shape[1])


def simulate(env_name, seed, max_steps, cio_db=None, hys_db=0.0, off_db=0.0, ttt_steps=0, channel=PHASE1, rlf=None,
             execution=None, network_seed=None):
    """Run one episode and return the handover log and per-user-step records.

    `seed` is the traffic seed: users (arrival, start, waypoints), the choice of
    vehicle users and the fast fading. `network_seed` fixes the network, which
    in these layouts is the shadowing map (the sites, powers and band are fixed
    by the layout); None uses `seed` for it as well, as every run before
    17.11.2026 did, so that each seed was a different network.
    """
    if execution is not None and rlf is None:
        raise ValueError("handover execution needs an RlfConfig (its Qout)")
    env = make_env(env_name, seed, channel.whole_map, max_steps)
    core = env.unwrapped
    stations = sorted(core.stations.values(), key=lambda bs: bs.bs_id)
    if channel.layout_scale != 1.0:
        scale_layout(core, channel.layout_scale)
    num_stations = len(stations)
    if cio_db is None:
        cio_db = np.zeros((num_stations, num_stations))
    cio_db = round_cio_matrix(cio_db)
    result = SimulationResult(num_stations=num_stations, cio_db=cio_db)

    shadowing = None
    network = seed if network_seed is None else network_seed
    if channel.shadowing_std_db > 0.0:
        shadowing = ShadowingMap(core.width, core.height, num_stations, channel.shadowing_std_db,
                                 channel.shadowing_dcorr_m, network, site_corr=channel.shadowing_site_corr)
    if channel.pathloss == "umi_los":
        shadowing = UmiLosShadowing(core.width, core.height, [(bs.x, bs.y) for bs in stations],
                                    stations[0].frequency / 1000.0, network)
    if channel.pathloss == "umi_manhattan":
        grid = StreetGrid(core.width, core.height, channel.street_pitch_m)
        streets = []
        for bs in stations:
            (bs.x, bs.y), street = grid.snap(bs.x, bs.y)
            streets.append(street)
        shadowing = ManhattanChannel(grid, [(bs.x, bs.y) for bs in stations], streets,
                                     stations[0].frequency / 1000.0, network)
        if channel.mobility == "streets":
            core.movement = StreetWalk(grid, channel.turn_prob, seed)
            for ue in core.users.values():
                ue.x, ue.y = core.movement.start()
    boost = power_plan_db(channel, num_stations, network)
    # A legacy A3 offset a_i of the serving cell i: Mn + Ocn - Hys > Mp + Off + a_i is Ocn - a_i in the A3 margin
    decision_cio_db = cio_db
    if channel.legacy_a3_share:
        decision_cio_db = cio_db - legacy_a3_offsets_db(channel, num_stations, network)[:, None]
    if channel.mobility == "bounce":
        core.movement = StraightBounce(core.width, core.height, seed)
    if channel.hotspot_count:
        core.movement = HotspotWaypoints(core.width, core.height, channel.hotspot_count, channel.hotspot_radius_m,
                                         channel.hotspot_share, network, seed, channel.hotspot_mode)
        for ue in core.users.values():
            ue.x, ue.y = core.movement.start()
    if channel.flow_share:
        core.movement = OneWayRing(core.width, core.height, channel.flow_share, channel.flow_radii, core.movement,
                                   network, seed)
        for ue in core.users.values():
            core.movement.place(ue)
    served = np.zeros(num_stations)  # users served per cell at the end of the previous step (admission control)
    load = np.ones(num_stations)  # each cell's load (full unless load-coupled)
    weight = interference_weight(channel, core, stations, shadowing, boost)
    crs = -pa_total_power_db(10.0 * np.log10(weight)) if channel.pa_constant_total_power else 0.0
    result.interference_weight = weight
    zones = zone_edges(channel, core, stations, shadowing, boost)
    result.zone_edges = zones
    crowd = border_crowd(channel, core, stations, shadowing, boost, network)
    if crowd is not None:
        result.crowd = crowd[3]
    rejected = {}  # (user, cell): the step of the cell's last admission refusal of the user
    vehicles = vehicle_users(core.NUM_USERS, channel.vehicle_share, seed)
    fading = {}
    for ue in core.users.values():
        speed = channel.vehicle_speed_mps if ue.ue_id in vehicles else walker_speed(channel, seed, ue.ue_id)
        ue.velocity = speed * channel.step_s
        if channel.fast_fading:
            fading[ue.ue_id] = UserFading(seed, ue.ue_id, num_stations, speed, ue.ue_id in vehicles)
    qin_samples = int(round(0.100 / SAMPLE_S))  # TR 36.839: Qin on a 100 ms window

    deciders, filters, monitors, last_handover = {}, {}, {}, {}
    blocked = set()  # users whose handover command was lost while T310 runs (TR 36.839 state 2)
    for step in range(max_steps):
        active_ids = {ue.ue_id for ue in core.active}
        demand = np.zeros(num_stations)  # the share of each cell's resources its users need this step
        interference = load * weight  # interference factor per cell (load, positive control)
        for ue_id in list(deciders):
            if ue_id not in active_ids:
                del deciders[ue_id]
                del filters[ue_id]
                monitors.pop(ue_id, None)
                last_handover.pop(ue_id, None)
        for ue in sorted(core.active, key=lambda u: u.ue_id):
            shadow = shadowing.values_db(ue.x, ue.y) if shadowing is not None else None
            rx = received_power_dbm(core, stations, ue, channel.pathloss, shadow) + boost + crs
            ue_interference = interference * zone_factor(channel, zones, rx)  # edge-only probe (1 if off)
            if channel.window_fading_n_eff > 0.0:
                rx = rx + window_fading_db(channel, np.random.default_rng([WINDOW_FADING_STREAM, seed, ue.ue_id,
                                                                           step]), num_stations)
            noise = noise_dbm(ue)
            sinr_in = None
            if channel.fast_fading:
                local_rx = rx
                samples = local_rx + 10.0 * np.log10(fading[ue.ue_id].window_gains(step, channel.step_s))
                sample_sinr = sinr_db_samples(samples, noise, ue_interference)
                rx = 10.0 * np.log10((10.0 ** (samples / 10.0)).mean(axis=0))
                sinr = sample_sinr.mean(axis=0)
                sinr_in = sample_sinr[-qin_samples:].mean(axis=0)
            else:
                sinr = sinr_db(rx, noise, ue_interference)
            raw = {"power": rx, "sinr": sinr}.get(channel.metric)
            if raw is None:
                raw = rsrq_db(rx, noise, ue_interference)
            if channel.rsrp_error_db:
                raw = raw + np.random.default_rng([MEASUREMENT_ERROR_STREAM, seed, ue.ue_id, step]).normal(
                    0.0, channel.rsrp_error_db, num_stations)
            if ue.ue_id not in deciders:
                deciders[ue.ue_id] = HandoverDecider(decision_cio_db, hys_db, off_db, ttt_steps)
                filters[ue.ue_id] = L3Filter(channel.filter_k)
                if rlf is not None:
                    monitors[ue.ue_id] = RadioLinkMonitor(rlf)
            measured = filters[ue.ue_id].step(raw)
            decider = deciders[ue.ue_id]
            handover = decider.step(measured)
            if handover is not None and channel.admission_max_users:
                p, target, _ = handover
                if served[target] >= channel.admission_max_users:
                    result.rejections.append({"step": step, "ue_id": ue.ue_id, "from_bs": p, "to_bs": target})
                    rejected[ue.ue_id, target] = step
                    decider.reestablish(p)
                    handover = None
                else:
                    served[target] += 1
                    served[p] -= 1
            during = None
            if execution is not None and not monitors[ue.ue_id].running:
                blocked.discard(ue.ue_id)
            if handover is not None and execution is not None:
                p, target, _ = handover
                triggered = execution.t310_triggered_counts and sinr[p] < rlf.q_out_db
                if monitors[ue.ue_id].running or triggered:
                    # TR 36.839 state 2: T310 runs (or was triggered) when the handover command arrives, so the
                    # command is lost. The user stays on the source cell and T310 keeps running.
                    # One failure per T310 run: the user stays in state 2 until T310 stops or expires.
                    if ue.ue_id not in blocked:
                        result.handover_failures.append({"step": step, "ue_id": ue.ue_id, "from_bs": p,
                                                         "to_bs": target, "state": 2})
                        blocked.add(ue.ue_id)
                    decider.reestablish(p)
                    handover = None
                else:
                    # TR 36.839 state 3: the target's wideband SINR at the end of the execution
                    # time must not be below Qout.
                    end_sinr = sinr
                    if channel.fast_fading:
                        t_end = (step + 1) * channel.step_s + execution.preparation_s + execution.execution_s
                        times = t_end - SAMPLE_S * np.arange(execution.state3_samples)[::-1]
                        g = fading[ue.ue_id].gains(times)
                        end_sinr = sinr_db_samples(local_rx + 10.0 * np.log10(g), noise, ue_interference).mean(axis=0)
                    if end_sinr[target] < rlf.q_out_db:
                        during = "state3"
                        result.handover_failures.append({"step": step, "ue_id": ue.ue_id, "from_bs": p,
                                                         "to_bs": target, "state": 3})
            if handover is not None:
                p, target, margin = handover
                result.events.append({
                    "episode": 0,
                    "step": step,
                    "ue_id": ue.ue_id,
                    "from_bs": p,
                    "to_bs": target,
                    "rx_old_dbm": float(rx[p]),
                    "rx_new_dbm": float(rx[target]),
                    "measured_old": float(measured[p]),
                    "measured_new": float(measured[target]),
                    "a3_margin_db": margin,
                    "ue_x": ue.x,
                    "ue_y": ue.y,
                })
                last_handover[ue.ue_id] = (step, p, target)
            failure = None
            if rlf is not None:
                monitor = monitors[ue.ue_id]
                if handover is not None:
                    monitor.reset()
                s_in = None if sinr_in is None else sinr_in[decider.serving]
                if during is not None or monitor.step(sinr[decider.serving], s_in):
                    if during is not None:
                        monitor.reset()
                    failed = decider.serving
                    reestablished = int(np.argmax(rx))
                    last = last_handover.get(ue.ue_id)
                    kind, edge = classify_rlf(step, failed, reestablished, last, rlf.window_steps)
                    if rejected.get((ue.ue_id, reestablished), -rlf.rlf_steps - 1) >= step - rlf.rlf_steps:
                        # the target refused this user while T310 ran: a capacity failure, not a mobility one
                        kind, edge = "rejection", (failed, reestablished)
                    failure = {
                        "step": step,
                        "ue_id": ue.ue_id,
                        "failed_bs": failed,
                        "reestablished_bs": reestablished,
                        "type": kind,
                        "edge_from": None if edge is None else edge[0],
                        "edge_to": None if edge is None else edge[1],
                        "serving_sinr_db": float(sinr[failed]),
                        # the last handover, so the failure can be re-classified with another window
                        "last_ho_step": None if last is None else last[0],
                        "last_ho_from": None if last is None else last[1],
                        "last_ho_to": None if last is None else last[2],
                        "ue_x": ue.x,
                        "ue_y": ue.y,
                    }
                    if execution is not None:
                        failure["during_handover"] = during is not None
                    result.failures.append(failure)
                    decider.reestablish(reestablished)
                    last_handover.pop(ue.ue_id, None)
            s = decider.serving
            demand[s] += channel.load_demand / np.log2(1.0 + 10.0 ** (sinr[s] / 10.0))
            snr = rx - noise
            result.user_steps.append({
                "step": step,
                "ue_id": ue.ue_id,
                "serving_bs": s,
                "serving_snr_db": float(snr[s]),
                "best_bs": int(np.argmax(rx)),
                "measured_best_bs": int(np.argmax(measured)),  # L3-filtered metric, no offsets: independent of the CIOs
                "measured_best_sinr_db": float(sinr[int(np.argmax(measured))]),  # its SINR, like an RSRQ report
                "speed_mps": ue.velocity / channel.step_s,
                "best_snr_db": float(snr.max()),
                "serving_sinr_db": float(sinr[s]),
                "best_sinr_db": float(sinr.max()),
                "snr_threshold_db": float(10.0 * np.log10(ue.snr_threshold)),
                "vehicle": ue.ue_id in vehicles,
                "rlf": failure is not None,
                "ue_x": ue.x,
                "ue_y": ue.y,
            })
        served = np.bincount(np.array([d.serving for i, d in deciders.items() if i in active_ids], dtype=int),
                             minlength=num_stations)
        if crowd is not None:
            demand += crowd_demand(channel, crowd, interference)
        if channel.load_demand:
            load = np.minimum(1.0, demand)
            result.cell_load.append(load)
        if advance(core):
            break
    env.close()
    return result


def count_ping_pongs(events, min_stay_steps=3):
    """Count handovers that return to the previous cell within `min_stay_steps` steps.

    Same rule as the prototype's ping-pong check (a handover j -> i that follows
    a handover i -> j of the same user at most `min_stay_steps` steps earlier),
    without its extra rule that suppresses repeated ping-pongs.
    """
    last = {}
    count = 0
    for ev in sorted(events, key=lambda e: (e["ue_id"], e["step"])):
        prev = last.get(ev["ue_id"])
        if (prev is not None and prev["from_bs"] == ev["to_bs"] and prev["to_bs"] == ev["from_bs"]
                and ev["step"] - prev["step"] <= min_stay_steps):
            count += 1
        last[ev["ue_id"]] = ev
    return count
