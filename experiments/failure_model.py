"""Failure model after TR 36.839: does it give too-early failures, and how do A3 on SINR and on RSRP compare?

TR 36.839 (3GPP's mobility evaluation for LTE, Rel-11) gives a basis for the
values Phase 2 had to choose:
- radio link failure: Qout -8 dB, Qin -6 dB, T310 1 s, N310 = N311 = 1
  (Table 5.2.1.3.1) -> `RlfConfig(q_in_db=-6)`;
- handover failure during the procedure, states 2 and 3 (section 5.2.1),
  with fast fading included (Table 5.2.4.1) -> `HandoverExecution`;
- ping-pong: back to the previous cell after a time of stay below the
  minimum time of stay, 1 s (Definition 5) -> fewer than 5 steps;
- UE speeds 3, 30, 60, 120 km/h (Table 5.2.4.1) -> pedestrians at 3 km/h,
  vehicles at 30 km/h;
- the share of vehicles is not in TR 36.839 (it lists the speeds, not a mix) nor
  in the proposal (which only says "two speed groups"): 20% from TR 38.913
  section 6.1.2, dense urban, "80% indoor (3km/h), 20% outdoor (30km/h)".
  [Our walkers are outdoors; the simulator has no indoor loss.]
- the A3 event on RSRP ("Event A3 RSRP", Table 5.5.5.2.1.1) -> metric "power".

Models compared (all with the Phase 2 channel otherwise):
- "phase2": the Phase 2 sweep as run (RLF below -8 dB for 5 steps, no handover
  failures, ping-pong window 3 s, pedestrians 1.5 m/s, half of the users vehicles);
- "tr36839": the values above, handover failures without fast fading;
- "tr36839_ff": the same with fast fading, EPA for pedestrians and EVA for
  vehicles, sampled every 10 ms (TS 36.101 Annex B.2; see mro/fading.py and
  `ChannelConfig.fast_fading`);
- "tr36839_ff_cars0", "tr36839_ff_cars50": the same with no vehicles, or half
  of the users vehicles, to show what the vehicles change.

Each with A3 on SINR (the proposal) and on RSRP (TR 36.839), same CIO on all
pairs from -6 to +6 dB, Hys 3 dB, TTT 0 and 400 ms (2 steps, the whole number of
steps closest to TR 36.839's 480 ms), seeds 42-51.

- "phase3": "tr36839_ff" with the two label fixes of 17.11.2026 (state-3 check on the 200 ms filtered
  SINR, too-early window 3 s); its metric is replaced by each of the two metrics here like the others.
- "dirgnn": "phase3" without fast fading and cars (the Dir-GNN draft's model). Its too-early window was the draft's
  1 s until 07.12.2026 and is 3 s since (R79); the state-2 check is TR 36.839's "has been triggered or is running" (R80).
- "dirgnn_fading": "dirgnn" with the simple window fading (TUx, walker, one receive antenna).
- "dirgnn_fading_2rx", "dirgnn_fading_epa", "dirgnn_fading_lognormal", "dirgnn_tdl": the other fading approaches
  (two receive antennas, EPA profile, lognormal law, Phase 3's 10 ms tapped-delay-line fading).
- "dirgnn_power": "dirgnn" with half of the cells 3 dB stronger.
- "dirgnn_admission", "dirgnn_hotspot", "dirgnn_hotspot_admission": "dirgnn" with admission control, hotspots, both.
- "dirgnn_load50", "dirgnn_load70": "dirgnn" with load-coupled interference at a mean cell load of about 0.5, 0.7.
- "dirgnn_umi", "dirgnn_umi_load70": TR 38.901 UMi path loss and shadowing, without / with load coupling.
- "dirgnn_meas", "dirgnn_umi_meas": "dirgnn" / "dirgnn_umi" with TR 36.839's RSRP measurement error.
- "dirgnn_flow": "dirgnn" with every user on a one-way ring round the map centre (a probe).
- "dirgnn_bounce", "dirgnn_umi_meas_bounce": "dirgnn" / "dirgnn_umi_meas" with TR 36.839's straight-line movement.
- "dirgnn_cars": "dirgnn" with 20 % of the users at 30 km/h.
- "dirgnn_pc": "dirgnn" with a planted direction difference (positive control, a probe): the interference of the three
  widest cells counts four times.
- "dirgnn_pc3", "dirgnn_pc_load70": the positive control at +3 dB, and at +6 dB with load-coupled interference.
- "dirgnn_pc4", "dirgnn_pc5": the positive control at +4 and +5 dB (run register R107).
- "dirgnn_umi_meas_load90" and its "_hotspot1", "_gather" forms: mean load about 0.89, uniform or with crowds.
- "dirgnn_umi_meas_load70_sinr", "dirgnn_umi_meas_sinr": A3 on SINR instead of RSRP, with and without the partial load.
- "dirgnn_umi_meas_los": "dirgnn_umi_meas" with a spatially consistent LOS/NLOS state per link (TR 38.901 UMi).
- "dirgnn_umi_meas_speeds", "dirgnn_umi_meas_load70_speeds": walkers at 2 to 4 km/h each instead of all at 3 km/h.
- "dirgnn_umi_meas_isd200": "dirgnn_umi_meas" on the layout scaled to the 3GPP UMi inter-site distance.
- "dirgnn_umi_meas_fading", "dirgnn_umi_meas_fading_2rx": "dirgnn_umi_meas" with the window fading, 1 or 2 antennas.
- "dirgnn_pc_fading": "dirgnn_pc" with the window fading of "dirgnn_umi_meas_fading" (run register R84).
- "dirgnn_umi_meas_manhattan": "dirgnn_umi_meas_isd200" on a Manhattan street grid with walkers on the streets.
- "dirgnn_umi_meas_sitecorr", "dirgnn_pc_sitecorr": the two with inter-site shadowing correlation 0.5.
- "dirgnn_umi_meas_pa3", "dirgnn_umi_meas_pa3m3": "dirgnn_umi_meas" with a per-cell P_A plan (3GPP form of the PC).
- "dirgnn_umi_meas_pc6": "dirgnn_umi_meas" with the PC's +6 dB on the same 3 cells (run register R88; not 3GPP).
- "dirgnn_umi_meas_pa1c", "_pa2c", "_pa3c": the P_A plan at constant total power (lower CRS, data unchanged).
- "dirgnn_umi_meas_pa0m6", "dirgnn_umi_meas_pa3r3", "dirgnn_pa0m6", "dirgnn_pa3r3": the positive control's 6 dB contrast
  inside p-a (0 / -6 or +3 / -3 dB) on the UMi rung or on the positive control's channel (run register R92).
- "dirgnn_het16", "dirgnn_umi_meas_het16", "dirgnn_umi_meas_het6", "dirgnn_umi_meas_load70_het16": 3 of 13 cells 16 dB
  (or 6 dB) weaker, the HetNet macro / pico power ratio at the layout's sites (run register R98).
- "dirgnn_pc_sinr": the positive control with A3 on SINR instead of RSRP (run register R102).
- "dirgnn_umi_meas_legacy", "dirgnn_umi_meas_load70_legacy": the two with legacy per-cell A3 offsets.
- "dirgnn_zone", "dirgnn_zone_cycle": edge-only probes on three disjoint borders (R109) or one cycle of borders (R111).
- "dirgnn_umi_meas_crowd", "dirgnn_umi_meas_crowd55": static border crowds (R2-122522 demand) carry the load (R110).
- "dirgnn_umi_meas_load70" and its "_hotspot", "_disperse", "_gather", "_flow50", "_hotspot1", "_power" forms:
  "dirgnn_umi_meas" with load-coupled interference (mean load about 0.7) and uniform, clustered, dispersing, gathering,
  half one-way or one-crowd users, or the power plan. "dirgnn_umi_meas_load50": the same at a mean load of about 0.5.

Run from the repository root:  uv run python experiments/failure_model.py   # about 20 minutes on 4 cores
(`--models phase3` runs one model and replaces only its rows in the saved runs.csv.)
"""
import dataclasses
import itertools
import pathlib
import sys
from multiprocessing import Pool

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments"))

from mro.fading import EPA, TUX, window_n_eff  # noqa: E402
from mro.labels import RlfConfig  # noqa: E402
from mro.simulator import HandoverExecution, count_ping_pongs, simulate  # noqa: E402
from phase2_sweep import CHANNEL, ENV, N, PING_PONG_STEPS, RLF, SEEDS, STEPS  # noqa: E402

TR_RLF = RlfConfig(q_out_db=-8.0, rlf_steps=5, window_steps=5, q_in_db=-6.0)
TR_PING_PONG_STEPS = 4  # time of stay below 1 s = at most 4 steps of 200 ms
# TR 38.913 section 6.1.2 (dense urban): "80% indoor (3km/h), 20% outdoor (30km/h)"
VEHICLE_SHARE = 0.2
TR_CHANNEL = dataclasses.replace(CHANNEL, pedestrian_speed_mps=3 / 3.6, vehicle_share=VEHICLE_SHARE)
TR_FADED = dataclasses.replace(TR_CHANNEL, fast_fading=True)
# The models below are the ones the saved results were made with (before 17.11.2026): the state-3
# check on one 10 ms sample and a too-early window equal to T310. They are kept so that those results
# can be reproduced; new work uses "phase3" (see `PHASE3_RLF` below).
FIRST_EXECUTION = HandoverExecution(state3_samples=1, t310_triggered_counts=False)
MODELS = {
    "phase2": (CHANNEL, RLF, None, PING_PONG_STEPS),
    "tr36839": (TR_CHANNEL, TR_RLF, FIRST_EXECUTION, TR_PING_PONG_STEPS),
    "tr36839_ff": (TR_FADED, TR_RLF, FIRST_EXECUTION, TR_PING_PONG_STEPS),
    # what if there are no cars, or as many cars as walkers (the Phase 2 share)
    "tr36839_ff_cars0": (dataclasses.replace(TR_FADED, vehicle_share=0.0), TR_RLF, FIRST_EXECUTION,
                         TR_PING_PONG_STEPS),
    "tr36839_ff_cars50": (dataclasses.replace(TR_FADED, vehicle_share=0.5), TR_RLF, FIRST_EXECUTION,
                          TR_PING_PONG_STEPS),
}
# Phase 3 model (17.11.2026): "tr36839_ff" with A3 on RSRP (TR 36.839; Prof. Aravanis, 30.10.2026) and the
# two label fixes of the 17.11.2026 review:
# - state-3 handover failure checked on the 200 ms filtered target SINR (`HandoverExecution()` default),
#   as TR 36.839 section 5.2.1.3 says ("filtered average"), instead of one 10 ms sample;
# - too-early / wrong-cell window 3 s (15 steps). It was 1 s = T310, and an RLF comes at least T310 after
#   the SINR first drops below Qout, so an RLF counted as too-early only if T310 started on the step of the
#   handover itself; RLFs 1.2-2.4 s after a handover that re-establish on its source were labelled
#   too-late on the reverse edge. 3GPP gives no value: TS 38.300 15.5.2.2.2 compares a "UE reported timer"
#   with a configured threshold (e.g. Tstore_UE_cntxt). [My choice: 3 s, clearly longer than T310, with
#   2 s and 5 s as a check; the label does not change the simulation, so the check relabels the same runs.]
PHASE3_WINDOW_STEPS = 15
PHASE3_RLF = dataclasses.replace(TR_RLF, window_steps=PHASE3_WINDOW_STEPS)
# Phase 3 is kept as its results were made (17.11.2026): the state-2 check before the R80 fix.
MODELS["phase3"] = (dataclasses.replace(TR_FADED, metric="power"), PHASE3_RLF,
                    HandoverExecution(t310_triggered_counts=False), TR_PING_PONG_STEPS)
# Phase 3 under the definitions of 07.12.2026 (run register R83): the same model with TR 36.839's state-2 check
# (HandoverExecution default, R80); the too-early window is already 3 s. Run with the Phase 3 scripts' --model option.
MODELS["phase3_v2"] = (MODELS["phase3"][0], PHASE3_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
# Every model below (the Dir-GNN study) uses the two definitions the audit of 07.12.2026 restored (run register R79,
# R80): the too-early / wrong-cell window of Phase 3, 3 s (DIRGNN_RLF; the draft's T_early = 1 s equals T310, so
# no radio link failure could be too-early), and the state-2 check of TR 36.839 Definition 3, T310 "running or
# triggered" (the HandoverExecution default).
DIRGNN_RLF = PHASE3_RLF
# Dir-GNN model (Prof. Aravanis's draft of 02.12.2026, docs/dirgnn_draft/; his feedback of 02.12.2026: keep the
# model as simple as possible, no fast fading): "phase3" without fast fading and without cars (04.12.2026:
# pedestrians only for now). The draft's too-early / wrong-cell window T_early = 1 s (5 steps, TR_RLF) was used until
# 07.12.2026; it equals T310, so Phase 3's 3 s replaces it (DIRGNN_RLF, run register R79).
MODELS["dirgnn"] = (dataclasses.replace(MODELS["phase3"][0], fast_fading=False, vehicle_share=0.0), DIRGNN_RLF,
                    HandoverExecution(), TR_PING_PONG_STEPS)
# Its fading variant (05.12.2026: test a simple fast fading): the window fading of mro.simulator with N_eff of a
# walker (3 km/h), the TUx delay profile (TR 36.839 Table 5.2.4.1 allows "TU or ITU") and one receive antenna (Prof.
# Aravanis, 02.12.2026). No parameter is fitted: N_eff follows from the profile, the speed and the 200 ms window.
MODELS["dirgnn_fading"] = (dataclasses.replace(MODELS["dirgnn"][0], window_fading_n_eff=window_n_eff(3 / 3.6, TUX, 1)),
                           DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
# The other fading approaches discussed (05.12.2026: compare them all), each against "dirgnn_fading":
# two receive antennas (TR 36.839 Table 5.2.4.1, "1x2"), the EPA profile instead of TUx, the lognormal law with the
# same mean and variance, and the 10 ms tapped-delay-line fading of Phase 3 (EPA for walkers, one antenna).
_FADED = MODELS["dirgnn_fading"][0]
MODELS["dirgnn_fading_2rx"] = (dataclasses.replace(_FADED, window_fading_n_eff=window_n_eff(3 / 3.6, TUX, 2)),
                               DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
MODELS["dirgnn_fading_epa"] = (dataclasses.replace(_FADED, window_fading_n_eff=window_n_eff(3 / 3.6, EPA, 1)),
                               DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
MODELS["dirgnn_fading_lognormal"] = (dataclasses.replace(_FADED, window_fading_law="lognormal"), DIRGNN_RLF,
                                     HandoverExecution(), TR_PING_PONG_STEPS)
MODELS["dirgnn_tdl"] = (dataclasses.replace(MODELS["dirgnn"][0], fast_fading=True), DIRGNN_RLF, HandoverExecution(),
                        TR_PING_PONG_STEPS)
# Its power-plan variant (05.12.2026: does power not unbalance the cells as a HetNet would?): half of the
# cells 3 dB stronger [my choice: one Q-OffsetRange-sized step of the A3 offset's scale; no HetNet cell types].
MODELS["dirgnn_power"] = (dataclasses.replace(MODELS["dirgnn"][0], power_boost_db=3.0), DIRGNN_RLF, HandoverExecution(),
                          TR_PING_PONG_STEPS)
# Capacity and uneven density (05.12.2026: the most promising sources of a direction difference; outside review of
# 05.12.2026: the directed screen was never run with a capacity limit). Admission control: a handover into a cell that
# already serves ADMISSION_MAX_USERS users is rejected (TS 36.423 cause "No Radio Resources Available in Target Cell")
# [my choice: twice the mean users per cell, 30 users / 13 cells; 3GPP leaves the admission rule to the eNB].
# Hotspots: half of the waypoints in two 30 m discs per network [my choice, the pilot "C" of 04.12.2026].
ADMISSION_MAX_USERS = 2 * 30 / 13
MODELS["dirgnn_admission"] = (dataclasses.replace(MODELS["dirgnn"][0], admission_max_users=ADMISSION_MAX_USERS),
                              DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
MODELS["dirgnn_hotspot"] = (dataclasses.replace(MODELS["dirgnn"][0], hotspot_count=2), DIRGNN_RLF, HandoverExecution(),
                            TR_PING_PONG_STEPS)
MODELS["dirgnn_hotspot_admission"] = (dataclasses.replace(MODELS["dirgnn_hotspot"][0],
                                                          admission_max_users=ADMISSION_MAX_USERS),
                                      DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
# Load-coupled interference (the chain load -> interference -> harder handover; outside review of 05.12.2026: the
# standard form, Siomina and Yuan 2012 Eq. 1 and 3, at more than one load level): LOAD_DEMAND bit/s/Hz per user
# [my choice of two levels: the demands give a mean cell load of about 0.5 and 0.7 on training networks 200-201 at
# W = 0 (0.53 and 0.71 measured, 2 x 2 runs); the outside review's pilot gave 0.52 at 0.6].
LOAD_DEMAND = {"dirgnn_load50": 0.6, "dirgnn_load70": 1.2}
for _name, _demand in LOAD_DEMAND.items():
    MODELS[_name] = (dataclasses.replace(MODELS["dirgnn"][0], load_demand=_demand), DIRGNN_RLF, HandoverExecution(),
                     TR_PING_PONG_STEPS)
# TR 38.901 UMi-Street Canyon NLOS channel (outside review of 05.12.2026; the night's pilot kept the UMa 50 m
# decorrelation by mistake): path loss of Table 7.4.1-1 (mro.radio "umi"), shadowing 7.82 dB (same table) with the
# UMi NLOS decorrelation distance 13 m (Table 7.5-6; checked in Sionna 0.19.2's TR 38.901 parameters,
# models/UMi_NLoS.json corrDistSF 13 and sigmaSF 7.82, as the shadowing module's UMa values were). With load-coupled
# interference at the higher demand: the first variant whose best common setting keeps problems (pilot of the
# outside review), so a direction can be tested there.
UMI = dict(pathloss="umi", shadowing_std_db=7.82, shadowing_dcorr_m=13.0)
MODELS["dirgnn_umi"] = (dataclasses.replace(MODELS["dirgnn"][0], **UMI), DIRGNN_RLF, HandoverExecution(),
                        TR_PING_PONG_STEPS)
MODELS["dirgnn_umi_load70"] = (dataclasses.replace(MODELS["dirgnn_load70"][0], **UMI), DIRGNN_RLF, HandoverExecution(),
                               TR_PING_PONG_STEPS)
# With TR 36.839's RSRP measurement error (Table 5.2.4.1, 1.216 dB; simulator-foundations audit of 05.12.2026: with it a
# blind common offset is no longer free of ping-pongs): the base and the UMi channel.
RSRP_ERROR_DB = 1.216
MODELS["dirgnn_meas"] = (dataclasses.replace(MODELS["dirgnn"][0], rsrp_error_db=RSRP_ERROR_DB), DIRGNN_RLF,
                         HandoverExecution(), TR_PING_PONG_STEPS)
MODELS["dirgnn_umi_meas"] = (dataclasses.replace(MODELS["dirgnn_umi"][0], rsrp_error_db=RSRP_ERROR_DB), DIRGNN_RLF,
                             HandoverExecution(), TR_PING_PONG_STEPS)
# With a LOS or NLOS state per link (run register R44; TR 38.901 V19.5.0 Tables 7.4.1-1, 7.4.2-1, 7.5-6, 7.6.3.1-2 and
# clause 7.6.3.3, read from the official text on 06.12.2026): the two sides of a cell border can have different path
# loss slopes, a direction source that needs no load.
MODELS["dirgnn_umi_meas_los"] = (dataclasses.replace(MODELS["dirgnn_umi_meas"][0], pathloss="umi_los",
                                                     shadowing_std_db=0.0), DIRGNN_RLF, HandoverExecution(),
                                 TR_PING_PONG_STEPS)
# One-way flow probe (05.12.2026: uneven mobility as a source of direction): every user walks round the map
# centre in the network's direction (mro.mobility.OneWayRing) [my choice: all users, the strongest form of the probe].
MODELS["dirgnn_flow"] = (dataclasses.replace(MODELS["dirgnn"][0], flow_share=1.0), DIRGNN_RLF, HandoverExecution(),
                         TR_PING_PONG_STEPS)
# TR 36.839 5.4.4 movement (straight lines, random bounce at the edge) instead of the random waypoint (simulator
# audit of 05.12.2026): the base and the most TR-like channel (UMi, RSRP measurement error).
MODELS["dirgnn_bounce"] = (dataclasses.replace(MODELS["dirgnn"][0], mobility="bounce"), DIRGNN_RLF, HandoverExecution(),
                           TR_PING_PONG_STEPS)
MODELS["dirgnn_umi_meas_bounce"] = (dataclasses.replace(MODELS["dirgnn_umi_meas"][0], mobility="bounce"), DIRGNN_RLF,
                                    HandoverExecution(), TR_PING_PONG_STEPS)
# Speed-diverse variant (05.12.2026: change the users?): "dirgnn" with VEHICLE_SHARE of the users at 30 km/h
# (TR 38.913 dense urban), the source of per-edge differences measured in the 4.12.2026 pilot.
MODELS["dirgnn_cars"] = (dataclasses.replace(MODELS["dirgnn"][0], vehicle_share=VEHICLE_SHARE), DIRGNN_RLF,
                         HandoverExecution(), TR_PING_PONG_STEPS)
# Positive control for the Dir-GNN loop (independent audit of 05.12.2026, finding Y2; a probe, not a 3GPP model): the
# outside review's planted asymmetry as an option. The interference of the three cells with the widest best-server area
# (a stand-in for the busiest: on networks 100-104 two or three of them are the three cells with the most served users)
# counts four times (+6 dB) in every SINR, their RSRP unchanged; entering them is harder than leaving them. The review's
# directed screen found -45 % problems on it.
MODELS["dirgnn_pc"] = (dataclasses.replace(MODELS["dirgnn"][0], interference_boost_db=6.0, interference_boost_cells=3),
                       DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
# Built on the positive control (06.12.2026: how do we build on it?): a smaller planted difference, +3 dB (x2), for
# the dose-response; and the planted difference under load-coupled interference (demand of "dirgnn_load70"), where a
# CIO change moves users, so load and the interference on the neighbours' other borders: the case in which message
# passing could add to a per-edge model.
MODELS["dirgnn_pc3"] = (dataclasses.replace(MODELS["dirgnn_pc"][0], interference_boost_db=3.0), DIRGNN_RLF,
                        HandoverExecution(), TR_PING_PONG_STEPS)
# The dose between the two (run register R107, viability audit V4): +4 and +5 dB on the same three cells.
for _db in (4, 5):
    MODELS[f"dirgnn_pc{_db}"] = (dataclasses.replace(MODELS["dirgnn_pc"][0], interference_boost_db=float(_db)),
                                 DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
# Edge-only probe (viability audit V7, run register R109): +6 dB interference on the target side of three disjoint
# borders (simulator zone_boost_db), RSRP unchanged; the PC's dose on a border instead of a cell, so CRE cannot fix it.
MODELS["dirgnn_zone"] = (dataclasses.replace(MODELS["dirgnn"][0], zone_boost_db=6.0), DIRGNN_RLF, HandoverExecution(),
                         TR_PING_PONG_STEPS)
# Cyclic edge-only probe (run register R111): the same dose on the three borders of one triangle of cells, all hard the
# same way round, a pattern that one bias per cell cannot follow.
MODELS["dirgnn_zone_cycle"] = (dataclasses.replace(MODELS["dirgnn_zone"][0], zone_cycle=True), DIRGNN_RLF,
                               HandoverExecution(), TR_PING_PONG_STEPS)
# Border crowd (run register R110, after TR 36.839 5.5.4.2 / R2-122522): "dirgnn_umi_meas" where every user needs
# R2-122522's 220 kbit/s over 10 MHz (0.022 bit/s/Hz) and static background users at the cell borders carry the load:
# [10, 100] per cell drawn per network (TR 36.814 Config 2 range) or 55 on every cell (its middle, R2-122522's
# near-uniform loading); cluster radius 10 m and border margin 3 dB are ours.
_CROWD = dataclasses.replace(MODELS["dirgnn_umi_meas"][0], load_demand=0.022)
for _name, _users in {"_crowd": (10, 100), "_crowd55": (55, 55)}.items():
    MODELS[f"dirgnn_umi_meas{_name}"] = (dataclasses.replace(_CROWD, crowd_min_users=_users[0],
                                                             crowd_max_users=_users[1]),
                                         DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
# Direction-asymmetric pressure on the channel without a floor (06.12.2026: Prof. Aravanis's load logic, partial
# rather than full load, with users concentrated and dispersing or the reverse): "dirgnn_umi_meas" (TR 38.901 UMi + TR
# 36.839 RSRP error) with load-coupled interference at the higher demand (Siomina and Yuan 2012; TR 36.839 cell loading
# "50 %"), and five user distributions [my choice of form and of the halves; hotspot count and radius as
# "dirgnn_hotspot"]: uniform; two hotspots (start points and waypoints); a crowd that disperses (start points only);
# users that gather (waypoints only); half of the users on the one-way ring. Added 06.12.2026 (the author: power and crowds
# too, exhaust the walker scenarios): one crowd instead of two (the steepest load difference between neighbours), and
# the power plan of "dirgnn_power" (stronger cells serve more users, so their load and the interference they cause rise
# together).
_PRESSURE = dataclasses.replace(MODELS["dirgnn_umi_meas"][0], load_demand=LOAD_DEMAND["dirgnn_load70"])
for _name, _extra in {"": {}, "_hotspot": dict(hotspot_count=2),
                      "_disperse": dict(hotspot_count=2, hotspot_mode="start"),
                      "_gather": dict(hotspot_count=2, hotspot_mode="waypoints"),
                      "_flow50": dict(flow_share=0.5),
                      "_hotspot1": dict(hotspot_count=1),
                      "_power": dict(power_boost_db=MODELS["dirgnn_power"][0].power_boost_db)}.items():
    MODELS[f"dirgnn_umi_meas_load70{_name}"] = (dataclasses.replace(_PRESSURE, **_extra), DIRGNN_RLF,
                                                HandoverExecution(), TR_PING_PONG_STEPS)
# The 3GPP UMi inter-site distance (independent audit O8: our sites are 27-70 m apart, TR 38.901 Table 7.2-1 gives UMi
# ISD 200 m): "dirgnn_umi_meas" on the layout scaled so that its density-equivalent hexagonal ISD,
# sqrt(2 A / (sqrt(3) N)) for N sites on the map area A, is 200 m (89.4 m -> scale 2.24); runs are as many times longer
# (experiments/phase3/common.py), so each user crosses about as many borders [my choice: the density-equivalent ISD;
# the layout is not hexagonal].
UMI_ISD_M = 200.0
_ISD = float(np.sqrt(2 * 300.0 * 300.0 / (np.sqrt(3) * 13)))  # mobile-large-central-v0: 13 sites on 300 m x 300 m
MODELS["dirgnn_umi_meas_isd200"] = (dataclasses.replace(MODELS["dirgnn_umi_meas"][0], layout_scale=UMI_ISD_M / _ISD),
                                    DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
MODELS["dirgnn_pc_load70"] = (dataclasses.replace(MODELS["dirgnn_pc"][0], load_demand=LOAD_DEMAND["dirgnn_load70"]),
                              DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
# The other TR 36.839 cell loading, "50 %", on the same channel; and a load between the two TR levels (06.12.2026,
# experiments/dirgnn/asymmetry.py: at demand 1.2 the borders are 1.35 dB apart by direction but 1.1 dB further from
# Qout than at full load, so the partial load removes the pressure its asymmetry would act on) [my choice: demand 4.0,
# mean cell load 0.89 on UMi + RSRP error, training networks 200-201, 2 x 2 runs at W = 0; demand 1.2 gives 0.78
# there, 0.71 on the Hata channel].
MODELS["dirgnn_umi_meas_load90"] = (dataclasses.replace(MODELS["dirgnn_umi_meas"][0], load_demand=4.0), DIRGNN_RLF,
                                    HandoverExecution(), TR_PING_PONG_STEPS)
# Both axes at once (06.12.2026: do crowds and load not create the pressure themselves?): the high load with one
# crowd or with gathering users, so that the busiest cells sit at full load (pressure) next to lighter ones (direction).
_LOAD90 = MODELS["dirgnn_umi_meas_load90"][0]
for _name, _extra in {"_hotspot1": dict(hotspot_count=1),
                      "_gather": dict(hotspot_count=2, hotspot_mode="waypoints")}.items():
    MODELS[f"dirgnn_umi_meas_load90{_name}"] = (dataclasses.replace(_LOAD90, **_extra), DIRGNN_RLF, HandoverExecution(),
                                                TR_PING_PONG_STEPS)
# A3 on SINR instead of RSRP (TS 38.331 MeasTriggerQuantity rsrp | rsrq | sinr; the proposal's first choice):
# unlike RSRP it sees the load, so the border itself moves with load [my choice: the RSRP error of TR 36.839 kept on
# the SINR]; also at full load, where only the trigger quantity differs from "dirgnn_umi_meas" (06.12.2026: try
# RSRQ and SINR as full scenarios, RSRP stays the reference). A3 on RSRQ is not a model of its own: on one carrier all
# cells share the RSSI, so RSRQ_j - RSRQ_i = RSRP_j - RSRP_i and every A3 decision is the RSRP one
# (tests/test_channel_options.py).
for _name, _base in {"_load70_sinr": _PRESSURE, "_sinr": MODELS["dirgnn_umi_meas"][0]}.items():
    MODELS[f"dirgnn_umi_meas{_name}"] = (dataclasses.replace(_base, metric="sinr"), DIRGNN_RLF, HandoverExecution(),
                                         TR_PING_PONG_STEPS)
MODELS["dirgnn_umi_meas_load50"] = (dataclasses.replace(MODELS["dirgnn_umi_meas"][0],
                                                        load_demand=LOAD_DEMAND["dirgnn_load50"]),
                                    DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
# Mild speed heterogeneity without cars (06.12.2026: cars stay out for now, close sites make them fail too often at
# once; let the walkers' speeds differ a little, 2 to 4 km/h round TR 36.839's 3 km/h): on the channel without a floor,
# alone and with the partial load.
WALKER_SPREAD_MPS = 1 / 3.6
MODELS["dirgnn_umi_meas_speeds"] = (dataclasses.replace(MODELS["dirgnn_umi_meas"][0],
                                                        pedestrian_speed_spread_mps=WALKER_SPREAD_MPS),
                                    DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
MODELS["dirgnn_umi_meas_load70_speeds"] = (dataclasses.replace(_PRESSURE,
                                                               pedestrian_speed_spread_mps=WALKER_SPREAD_MPS),
                                           DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
# The fading side check on the main rung (run register R51, 07.12.2026: the fading variants above all sit on the
# Hata/UMa base, never on the UMi channel without a floor): the window fading of "dirgnn_fading" (TUx, one antenna,
# Prof. Aravanis) and of "dirgnn_fading_2rx" (TR 36.839's 1x2) on "dirgnn_umi_meas".
for _name, _rx in {"_fading": 1, "_fading_2rx": 2}.items():
    MODELS[f"dirgnn_umi_meas{_name}"] = (dataclasses.replace(MODELS["dirgnn_umi_meas"][0],
                                                             window_fading_n_eff=window_n_eff(3 / 3.6, TUX, _rx)),
                                         DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
# The window fading of "dirgnn_umi_meas_fading" on the positive control (run register R84, 07.12.2026 16:31Z: the
# full Dir-GNN protocol on the fading side of the main rung and of the positive control, a side rung).
MODELS["dirgnn_pc_fading"] = (dataclasses.replace(MODELS["dirgnn_pc"][0],
                                                  window_fading_n_eff=window_n_eff(3 / 3.6, TUX, 1)),
                              DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
# Street corners (run register R49, 07.12.2026): "dirgnn_umi_meas_isd200" on a Manhattan street grid (mro/manhattan.py),
# with the UMi Manhattan-grid path loss and its LoS / NLoS shadowing of ITU-R M.2135-1 Table A1-2 (street width 20 m)
# and walkers on the streets that turn left or right with probability 0.25 each at a crossing; the street pitch is
# UMTS 30.03 (ETSI TR 101 112 V3.2.0) Manhattan's block 200 m plus street 30 m [my choice: the two texts give different
# street widths; the pitch is of the order of the 200 m inter-site distance, so most sites have their own street].
MODELS["dirgnn_umi_meas_manhattan"] = (dataclasses.replace(MODELS["dirgnn_umi_meas_isd200"][0],
                                                           pathloss="umi_manhattan", shadowing_std_db=0.0,
                                                           street_pitch_m=230.0, mobility="streets", turn_prob=0.25),
                                       DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
# Inter-site shadowing correlation 0.5 (run register R50; R2-122522, Ericsson, the source of TR 36.839 5.5.4.2:
# "intra-site correlation 1.0, inter-site 0.5"; TR 38.901 draws the sites independently): a robustness check of the
# direction asymmetry measured on the main rung and on the positive control.
for _base in ("dirgnn_umi_meas", "dirgnn_pc"):
    MODELS[f"{_base}_sitecorr"] = (dataclasses.replace(MODELS[_base][0], shadowing_site_corr=0.5), DIRGNN_RLF,
                                   HandoverExecution(), TR_PING_PONG_STEPS)
# A per-cell PDSCH-to-CRS power offset on the main rung (run register R60; TS 36.213 V19.5.0 5.2, TS 36.331 V19.4.0
# p-a in {-6, -4.77, -3, -1.77, 0, 1, 2, 3} dB, read 07.12.2026, the development records):
# arm 1, the 3 cells with the widest best-server area at p-a +3 dB; arm 2, those at +3 dB and the 3 narrowest at
# -3 dB [my choice of cells, the positive control's rule; the arms were fixed before any run].
MODELS["dirgnn_umi_meas_pa3"] = (dataclasses.replace(MODELS["dirgnn_umi_meas"][0], interference_boost_db=3.0,
                                                     interference_boost_cells=3),
                                 DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
MODELS["dirgnn_umi_meas_pa3m3"] = (dataclasses.replace(MODELS["dirgnn_umi_meas_pa3"][0], interference_cut_db=3.0),
                                   DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
# The positive control's dose on the UMi + measurement-error channel (run register R88, 08.12.2026 16:58Z: how far
# the PC gain depends on the channel; repeats the 06.12.2026 audit's audit_umi_meas_pc6 under defs-v2). +6 dB is the
# PC's planted dose and lies outside the TS 36.331 p-a list (max +3 dB): a probe, not a 3GPP model. Its +3 dB twin is
# "dirgnn_umi_meas_pa3" (the same definition).
MODELS["dirgnn_umi_meas_pc6"] = (dataclasses.replace(MODELS["dirgnn_umi_meas_pa3"][0], interference_boost_db=6.0),
                                 DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
# The positive control's 6 dB contrast inside the p-a list (run register R92, 09.12.2026 11:28Z and 15:50:53Z "both
# forms"; TS 36.331 p-a list as above): F1 p-a 0 dB on the 3 widest cells and -6 dB on the rest ("_pa0m6"), F2 +3 dB
# and -3 dB ("_pa3r3"); on the UMi rung and on the positive control's Hata channel.
for _base, _name in (("dirgnn_umi_meas", "dirgnn_umi_meas"), ("dirgnn_pc", "dirgnn")):
    for _suffix, _boost, _rest in (("pa0m6", 0.0, 6.0), ("pa3r3", 3.0, 3.0)):
        MODELS[f"{_name}_{_suffix}"] = (dataclasses.replace(MODELS[_base][0], interference_boost_db=_boost,
                                                            interference_boost_cells=3, interference_rest_db=_rest),
                                        DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
# The same P_A plan at an unchanged total transmit power (run register R78, setup audit 07.12.2026: the arms above
# add power): p-a +1, +2 and +3 dB on the 3 widest cells, whose CRS drops by 0.96, 1.92 and 2.90 dB.
for _pa in (1, 2, 3):
    MODELS[f"dirgnn_umi_meas_pa{_pa}c"] = (dataclasses.replace(MODELS["dirgnn_umi_meas_pa3"][0],
                                                               interference_boost_db=float(_pa),
                                                               pa_constant_total_power=True),
                                           DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
# A legacy per-cell A3 offset that MRO does not touch (run register R70; operator mix of T-Mobile 5G, offset +
# hysteresis 8 dB on 53 % and 10 dB on 33 % of the observations: a_i = +2 dB on a cell with probability 0.38;
# Ghoshal et al. 2025, arXiv 2511.03116, preprint) [my reading: the paper does not measure whether neighbours differ,
# so independent cells are our assumption], on the main rung and at load 0.78.
for _base in ("dirgnn_umi_meas", "dirgnn_umi_meas_load70"):
    MODELS[f"{_base}_legacy"] = (dataclasses.replace(MODELS[_base][0], legacy_a3_offset_db=2.0, legacy_a3_share=0.38),
                                 DIRGNN_RLF, HandoverExecution(), TR_PING_PONG_STEPS)
# The models whose results were made before the audit of 07.12.2026 and are kept as they were made. Every other model
# must use a too-early window longer than T310 and TR 36.839's state-2 check (run registers R79, R80); importing this
# module fails otherwise, so neither definition can fall back silently again.
HISTORICAL_MODELS = ("phase2", "tr36839", "tr36839_ff", "tr36839_ff_cars0", "tr36839_ff_cars50", "phase3")


def check_models(models=None):
    """Raise if a current (not historical) model's definitions break the audit's rules."""
    for name, (_, rlf, execution, _) in (models or MODELS).items():
        if name in HISTORICAL_MODELS:
            continue
        if rlf is None or execution is None:
            raise ValueError(f"model {name}: needs radio link failures and handover execution")
        if rlf.q_in_db is not None and rlf.window_steps <= rlf.rlf_steps:
            raise ValueError(f"model {name}: the too-early window must be longer than T310, or no radio link "
                             f"failure can be too-early (run register R79)")
        if not execution.t310_triggered_counts:
            raise ValueError(f"model {name}: the state-2 check must count a T310 triggered on the decision step "
                             f"(TR 36.839 Definition 3, run register R80)")


# HetNet-like power imbalance (run register R98; 19.12.2026: firm up the HetNet claims): 3 of the 13 cells, drawn from
# the network seed, transmit 16 dB less on every signal, the macro / pico power ratio of TR 36.839's HetNet study
# (R2-122522 Annex B: macro 46 dBm, pico 30 dBm). [Our adaptation: the weak cells keep the macro sites of the layout and
# its antenna; TR 36.839 adds picos inside the macro cells. A -6 dB dose and the partial-load form (weak cells serve
# fewer users, so they load less and interfere less) are our choices.]
HET_CELLS = 3
for _name, _base, _db in (("dirgnn_het16", "dirgnn", -16.0), ("dirgnn_umi_meas_het16", "dirgnn_umi_meas", -16.0),
                          ("dirgnn_umi_meas_het6", "dirgnn_umi_meas", -6.0),
                          ("dirgnn_umi_meas_load70_het16", "dirgnn_umi_meas_load70", -16.0)):
    MODELS[_name] = (dataclasses.replace(MODELS[_base][0], power_boost_db=_db, power_boost_cells=HET_CELLS), DIRGNN_RLF,
                     HandoverExecution(), TR_PING_PONG_STEPS)
# The positive control with A3 on SINR (run register R102; 20.12.2026: does a standard 3GPP knob close the gap?):
# TS 38.331 allows the SINR as A3 trigger quantity, and the SINR sees the planted interference that RSRP does not.
MODELS["dirgnn_pc_sinr"] = (dataclasses.replace(MODELS["dirgnn_pc"][0], metric="sinr"), DIRGNN_RLF, HandoverExecution(),
                            TR_PING_PONG_STEPS)
check_models()  # after every model is defined, the R98 models included (review C4)
METRICS = ["sinr", "power"]
OFFSETS = [-6, -3, 0, 3, 6]
SETTINGS = [(3.0, 0), (3.0, 2)]
OUT = ROOT / "experiments" / "results" / "failure_model"


def run(job):
    model, metric, offset, (hys, ttt), seed = job
    channel, rlf, execution, pp_steps = MODELS[model]
    channel = dataclasses.replace(channel, metric=metric)
    res = simulate(ENV, seed, STEPS, cio_db=np.full((N, N), float(offset)), hys_db=hys, ttt_steps=ttt,
                   channel=channel, rlf=rlf, execution=execution)
    types = [f["type"] for f in res.failures]
    sinr = np.array([u["serving_sinr_db"] for u in res.user_steps])
    row = {"model": model, "metric": metric, "offset_db": offset, "hys_db": hys, "ttt_steps": ttt, "seed": seed,
           "handovers": len(res.events), "ping_pongs": count_ping_pongs(res.events, pp_steps),
           "hof_state2": sum(h["state"] == 2 for h in res.handover_failures),
           "hof_state3": sum(h["state"] == 3 for h in res.handover_failures),
           "mean_serving_sinr_db": float(sinr.mean()), "outage_share": float((sinr < rlf.q_out_db).mean())}
    for t in ("too_late", "too_early", "wrong_cell", "coverage"):
        row[t] = types.count(t)
    row["too_early_during_ho"] = sum(f["type"] == "too_early" and f.get("during_handover", False)
                                     for f in res.failures)
    # A handover that fails at the end of execution and re-establishes on its own target: the
    # target was right, so it gets no TS 36.300 type and is counted under "coverage".
    row["hof_reest_on_target"] = sum(f["type"] == "coverage" and f.get("during_handover", False)
                                     for f in res.failures)
    return row


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--models", nargs="+", choices=list(MODELS), default=list(MODELS),
                        help="run only these models and replace their rows in the saved runs.csv")
    models = parser.parse_args().models
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = list(itertools.product(models, METRICS, OFFSETS, SETTINGS, SEEDS))
    with Pool() as pool:
        rows = pool.map(run, jobs, chunksize=4)
    runs = pd.DataFrame(rows)
    if set(models) != set(MODELS) and (OUT / "runs.csv").exists():
        old = pd.read_csv(OUT / "runs.csv")
        runs = pd.concat([old[~old.model.isin(models)], runs], ignore_index=True)
    runs.to_csv(OUT / "runs.csv", index=False)
    cols = ["handovers", "too_late", "too_early", "too_early_during_ho", "wrong_cell", "coverage",
            "hof_reest_on_target", "ping_pongs",
            "hof_state2", "hof_state3", "mean_serving_sinr_db", "outage_share"]
    summary = runs.groupby(["model", "metric", "hys_db", "ttt_steps", "offset_db"])[cols].mean().round(2)
    summary.to_csv(OUT / "summary.csv")
    pd.set_option("display.width", 250)
    print(summary.to_string())


if __name__ == "__main__":
    main()
