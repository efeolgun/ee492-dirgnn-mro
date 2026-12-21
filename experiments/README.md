# Experiments

## `week1_compare.py`: old handover logic against the new one (Week 1)

```bash
uv run python experiments/week1_compare.py
```

Large layout (`mobile-large-central-v0`, 13 cells, 30 users), 80 steps, zero CIO, the
prototype's fixed scenarios. "Old" is the prototype's own baseline simulation, used
unchanged. "New" is `mro/simulator.py`: one serving cell per user, A3 of Eq. 1 in dB,
CIO in dB rounded to Q-OffsetRange, no time-to-trigger or hysteresis yet (Weeks 3-4).
Both move the users identically (checked on seed 42).

Output on 13.10.2026:

| Quantity | Old, seed 42 | New, seed 42 | Old, seeds 42-51 | New, seeds 42-51 |
|---|---|---|---|---|
| User-steps with a serving cell | 48.5% | 100% | 38.9% [30.9%, 48.5%] | 100% |
| Handovers | 812 | 40 | 631 [495, 812] | 46.9 [40, 51] |
| Handovers involving cell 0 | 99.3% | 55.0% | 95.6% [90.8%, 99.8%] | 40.0% [27.5%, 55.0%] |
| Ping-pongs (return to the previous cell within 3 steps) | 781 | 1 | 600 [467, 781] | 1.2 [0, 2] |

Means with [min, max] over the 10 seeds. In the new simulator, 99.1% of user-steps
(seed 42) have a serving-cell SNR above mobile-env's own connection threshold.

**Direction check** (new simulator, seed 42, the same CIO on every cell pair):

| CIO on all pairs | -6 dB | -3 dB | 0 dB | +3 dB | +6 dB |
|---|---|---|---|---|---|
| Handovers | 34 | 35 | 40 | 407 | 809 |
| Ping-pongs | 0 | 0 | 1 | 355 | 744 |

Lowering the CIO removes handovers and raising it adds them, as Eq. 1 says. The jump
for positive values is expected: with the same +c dB on every pair and no hysteresis,
a user hands over as soon as a neighbour is within c dB, and after the handover the old
cell is also within c dB, so the user goes back. A common positive CIO acts like a
negative hysteresis. This is why hysteresis and time-to-trigger come before the
sensitivity study in the proposal (Weeks 3-4).

### Why cell 0 still appears in many handovers, and a mobile-env issue

Cell 0 is still involved in 40% of the new handovers. The likely reason (an inference)
is that users only reach part of the map, where cell 0 is one of the few large cells. In mobile-env 2.1.0 the large layout sets the map to 300 x 300, but the
random-waypoint movement keeps the default 200 x 200 area (`movement_params` is built
from the default size before the layout changes it). Users stay in x, y < 200
(observed range 0.3-199.9), so 8 of the 13 cell sites lie outside the area users can
reach, and cells 7, 10, 11 and 12 had no handovers in any of the 10 seeds. The medium
layout has the same issue (map 200 x 300, 2 of 7 sites outside); the small layout
does not. This very likely contributes to the S8 report's observation that only five source
cells had learned CIO rows on the large layout (an inference, not checked separately).

## `sensitivity_sweep.py`: CIO sensitivity study (Weeks 3-4, Milestone 1)

```bash
uv run python experiments/sensitivity_sweep.py               # about 7 minutes on 4 cores (429 s on 20.10.2026)
uv run python experiments/sensitivity_sweep.py --plots-only  # redraw from results/sweep_runs.csv
```

The proposal's Phase 1 study: "a common offset from -6 dB to +6 dB is applied first to
all cell pairs and then to a single pair". Large layout, 80 steps, the prototype's fixed
scenarios, seeds 42-51, every offset from -6 to +6 dB in 1 dB steps (all of them are
Q-OffsetRange values, so no rounding happens). Repeated for hysteresis 0, 3 and 6 dB and
time-to-trigger 0 and 2 steps, 1,560 runs in all. The single pair is the directed pair
with the most handovers at zero CIO over the 10 seeds: cell 0 to cell 2 (49 handovers;
45 in the reverse direction).

The TS 36.300 failure labels come in Phase 2, so instead of failure shares the sweep
records two offset-free measures of how far users are from the best cell: the share of
user-steps whose serving cell is not the strongest cell, and the mean number of dB the
serving cell is below the strongest cell. At zero CIO without hysteresis the first one is
0.3% instead of 0 because at those user-steps two cells have exactly the same received
power (checked on seed 42; most likely the user is equally far from both, an inference);
the dB measure is 0 there.

Every row is in `results/sweep_runs.csv`; `results/sweep_all_pairs.csv` and
`results/sweep_single_pair.csv` give the mean, min and max over the seeds.

### Same CIO on all pairs (means over 10 seeds)

| CIO (dB) | -6 | -3 | 0 | +1 | +3 | +6 |
|---|---|---|---|---|---|---|
| Handovers, Hys 0, TTT 0 | 34.5 | 38.8 | 46.9 | 201.7 | 499.3 | 901.2 |
| Handovers, Hys 0, TTT 2 | 33.4 | 37.3 | 43.4 | 66.0 | 165.2 | 297.0 |
| Handovers, Hys 3, TTT 0 | 30.7 | 34.5 | 38.8 | 40.3 | 46.9 | 499.3 |
| Handovers, Hys 6, TTT 0 | 26.0 | 30.7 | 34.5 | 36.0 | 38.8 | 46.9 |
| Ping-pongs, Hys 0, TTT 0 | 0 | 0 | 1.2 | 151.1 | 440.9 | 832.0 |
| dB below strongest cell, Hys 0, TTT 0 | 0.39 | 0.12 | 0.00 | 0.02 | 0.16 | 0.55 |
| dB below strongest cell, Hys 6, TTT 0 | 1.49 | 0.89 | 0.39 | 0.29 | 0.12 | 0.00 |

![](results/sweep_all_handovers.png)
![](results/sweep_all_pingpongs.png)
![](results/sweep_all_db_below_best.png)

What this shows:

1. **The CIO changes the decisions in the direction of Eq. 1.** For every hysteresis and
   time-to-trigger, the mean handover count rises with the CIO at every step from -6 to
   +6 dB. With time-to-trigger 0 this also holds for every seed on its own. With
   time-to-trigger 2 it holds for 357 of 360 seed-level steps; the 3 exceptions are one
   seed (48) at one CIO step and are a drop of one handover.
2. **With the same CIO on every pair, only CIO minus hysteresis matters.** In Eq. 1 a
   common Ocn and Hys enter as Ocn - Hys, so CIO +3 dB with Hys 3 dB must give the same
   run as CIO 0 with Hys 0. It does: all 260 groups of runs with the same CIO - Hys,
   time-to-trigger and seed give identical results. This is a direct check that the
   simulator applies Eq. 1 as written.
3. **Too high and too low are both visible.** The dB gap to the strongest cell is smallest
   where CIO - Hys = 0 and grows on both sides. A negative CIO - Hys keeps users on a
   weaker cell for longer (the direction of too-late handovers); a positive one hands
   them over to cells that are not the strongest, with many ping-pongs (the direction of
   too-early handovers). The real failure labels in Phase 2 will tell which side causes
   link failures.
4. **Time-to-trigger damps the effect of a positive CIO** (at CIO +6 dB without hysteresis,
   297 handovers instead of 901) and never adds handovers: in all 390 pairs of all-pairs runs that
   differ only in time-to-trigger, TTT 2 gives at most as many as TTT 0.

### CIO on cell pair 0 -> 2 only (means over 10 seeds)

| CIO on 0 -> 2 (dB) | -6 | -3 | 0 | +3 | +6 |
|---|---|---|---|---|---|
| Handovers 0 -> 2, Hys 0, TTT 0 | 3.6 | 4.1 | 4.9 | 37.3 | 65.2 |
| Handovers 2 -> 0, Hys 0, TTT 0 | 4.3 | 4.4 | 4.5 | 35.9 | 63.4 |
| Handovers 0 -> 2, Hys 3, TTT 0 | 3.3 | 3.5 | 4.0 | 4.9 | 6.7 |
| Handovers 2 -> 0, Hys 3, TTT 0 | 3.6 | 3.6 | 3.7 | 3.8 | 4.6 |
| Handovers 0 -> 2, Hys 6, TTT 0 | 3.0 | 3.5 | 3.6 | 4.0 | 4.9 |
| Handovers 2 -> 0, Hys 6, TTT 0 | 3.1 | 3.1 | 3.1 | 3.2 | 3.3 |
| All handovers, Hys 3, TTT 0 | 38.2 | 38.2 | 38.8 | 39.7 | 42.3 |

![](results/sweep_pair_handovers.png)
![](results/sweep_pair_reverse.png)

What this shows:

1. **The CIO of one directed pair controls that pair.** Handovers from 0 to 2 rise with
   its CIO for every hysteresis and time-to-trigger (the means never go down from one
   step to the next).
2. **The reverse direction follows only when there is no hysteresis.** Without hysteresis,
   a user pushed to cell 2 early comes straight back as soon as cell 0 is stronger, so
   2 -> 0 rises together with 0 -> 2 and most of the extra handovers are ping-pongs (117
   per run at +6 dB, against 1.2 at 0 dB). With hysteresis 3 or 6 dB the reverse
   direction barely moves and ping-pongs stay at 0.2 or fewer per run. This is the
   directed behaviour the proposal relies on: the CIO of i -> j acts on i -> j.
3. **One pair is a small part of the network.** With hysteresis 3 dB the total
   handover count moves from 38.2 to 42.3 over the whole range, because only users near
   the 0-2 border are affected.

The study meets the proposal's first evaluation criterion ("the CIO must clearly
change the handover behavior in the sensitivity study"). The failure-type shares the
proposal also asks for need the Phase 2 labels; the sweep is set up to be re-run then.

## `phase2_sweep.py`: the CIO study again, with the Phase 2 channel and failure labels (Weeks 5-7)

```bash
uv run python experiments/phase2_sweep.py               # 1,320 runs; about 10 minutes on 4 cores (564 s on 20.10.2026)
uv run python experiments/phase2_sweep.py --plots-only  # redraw from results/phase2/*.csv
```

Run times are from the cloud machine. Since 20.10.2026 the simulator moves the users
itself (`mro.simulator.advance`) instead of calling mobile-env's `env.step`, which
spent about two thirds of the run time building observations nothing uses. Both
sweeps re-run with the faster code gave identical CSVs (Milestone 1: 1,560 of 1,560
rows; Phase 2: 1,040 and 810 rows), and `tests/test_phase2_regression.py` re-checks
three Phase 2 runs.

The Milestone 1 study could not record "the share of each failure type", because the
simulator had no radio link failures. This sweep repeats it with everything Phase 2
adds (`mro/`):

| Part | Setting | Basis |
|---|---|---|
| Path loss | mobile-env's Hata formula with the distance in km, at least 1 m (`hata-km`) | Proposal (mobile-env path loss); km fix chosen on 20.10.2026; see `docs/mobile_env.md` |
| Shadowing | 6 dB, 50 m decorrelation, one fixed map per cell and seed | Proposal; TR 38.901 UMa NLOS (cross-checked in Sionna's TR 38.901 tables) |
| A3 metric | SINR under full load | Proposal, Eq. 4 |
| L3 filter | k = 4 | Proposal, Eq. 3; fc4 is the TS 36.331 default (srsRAN ASN.1) |
| Movement | whole layout; half the users at 30 km/h, half at 1.5 m/s | the author (20.10.2026); proposal's two speed groups; 30 km/h is my choice |
| Step | 200 ms; 400 steps (80 s) | the author (20.10.2026); reasoning in `docs/mobile_env.md` |
| Radio link failure | serving SINR below -8 dB for 5 steps (1 s) | Provisional; checked below |
| Too-early / wrong-cell window | 5 steps (1 s) | Provisional; checked below |
| Ping-pong | return within 15 steps (3 s) | The Milestone 1 window of 3 steps of (inferred) 1 s |

Grid: large layout, seeds 42-51, common CIO from -6 to +6 dB on all pairs and then on
the busiest pair, hysteresis 3 and 6 dB, time-to-trigger 0 and 600 ms (3 steps, the
whole number of steps closest to the standard 640 ms). 1,040 runs. The busiest pair at
zero CIO is now 4 -> 5 (107 handovers over the 10 seeds; 90 in reverse), since users
reach the whole map. Every run is in `results/phase2/runs.csv`; means, minima and
maxima are in `all_pairs.csv` and `single_pair.csv`.

"Failure rate" below is mobility failures (too-late + too-early + wrong-cell) per
handover attempt, where a too-late failure counts as an attempt that should have
happened: f / (handovers + too-late).

### Same CIO on all pairs (means over 10 seeds)

| CIO (dB) | -6 | -4 | -2 | 0 | +2 | +4 | +6 |
|---|---|---|---|---|---|---|---|
| Too-late, Hys 3, TTT 0 | 19.5 | 8.0 | 1.5 | 0.1 | 0 | 0 | 0 |
| Ping-pongs, Hys 3, TTT 0 | 3.3 | 6.0 | 10.6 | 24.0 | 59.2 | 593.0 | 1,798.4 |
| Handovers, Hys 3, TTT 0 | 147.9 | 171.2 | 198.0 | 230.3 | 292.1 | 869.0 | 2,123.9 |
| Too-late, Hys 3, TTT 600 ms | 52.9 | 31.3 | 12.0 | 2.0 | 0 | 0 | 0 |
| Ping-pongs, Hys 3, TTT 600 ms | 1.5 | 3.4 | 6.2 | 11.1 | 24.7 | 91.5 | 270.7 |
| Too-late, Hys 6, TTT 600 ms | 86.0 | 62.5 | 41.3 | 20.1 | 5.5 | 0.8 | 0 |
| Failure rate, Hys 3, TTT 0 | 0.12 | 0.04 | 0.01 | 0.00 | 0 | 0 | 0 |
| Failure rate, Hys 6, TTT 600 ms | 0.56 | 0.40 | 0.25 | 0.11 | 0.03 | 0.00 | 0 |

![](results/phase2/all_tradeoff.png)
![](results/phase2/all_failure_rate.png)

What this shows:

1. **The CIO moves the failures in the direction Eq. 1 predicts.** A lower CIO keeps
   users longer on a fading cell, and too-late failures rise; a higher CIO hands them
   over earlier, and too-late failures fall to zero. This holds for every hysteresis
   and TTT.
2. **Only CIO - Hys matters, again.** All 200 groups of runs with the same CIO - Hys,
   TTT and seed give identical results (as in Milestone 1); for example Hys 6 / CIO 0
   equals Hys 3 / CIO -3. TTT is not interchangeable with either. Once the CIO is
   above the hysteresis, A3 holds in both directions whenever two cells are within
   CIO - Hys of each other, so users bounce between them; that is the
   jump to hundreds of ping-pongs at CIO +4 and +6 dB with Hys 3 dB and no TTT.
3. **Too-early failures do not occur.** There are 0 too-early failures and 7 wrong-cell
   failures in all 1,040 runs. A high CIO instead produces ping-pongs: the user is
   handed over early, the old cell is still almost as good, and A3 hands it back before
   the new cell's SINR stays below -8 dB for 1 s. So in this model the CIO trades
   too-late failures against ping-pongs, not against too-early failures. The threshold
   check below shows this does not depend on the RLF thresholds. [Inference on the
   cause: real too-early failures come from a target cell that fades quickly after the
   handover; this model has no fast fading.]
4. **A3 on SINR is more sensitive than A3 on power.** At a border dominated by two
   cells, the SINR gap between them is close to twice the power gap, so hysteresis and
   CIO act more strongly than on power. Measured with `analysis/sinr_gap.py` (seeds 42
   and 43, zero CIO, Hys 3 dB): where the two best cells are within 6 dB, the median
   SINR gap is 1.5 to 1.6 times the power gap, and 1.9 times where the third cell is
   at least 10 dB below the best. Ping-pongs at zero CIO are 24 per run
   with Hys 3 dB and no TTT.

### CIO on pair 4 -> 5 only (means over 10 seeds)

| CIO on 4 -> 5 (dB) | -6 | -3 | 0 | +3 | +6 |
|---|---|---|---|---|---|
| Handovers 4 -> 5, Hys 3, TTT 0 | 6.9 | 8.0 | 10.7 | 14.2 | 21.8 |
| Handovers 5 -> 4, Hys 3, TTT 0 | 7.9 | 8.1 | 9.0 | 10.6 | 15.9 |
| Handovers 4 -> 5, Hys 6, TTT 600 ms | 4.4 | 5.3 | 6.2 | 7.5 | 9.5 |
| Handovers 5 -> 4, Hys 6, TTT 600 ms | 3.6 | 3.7 | 3.8 | 4.1 | 4.6 |
| Too-late on 4 -> 5, Hys 6, TTT 600 ms | 1.1 | 0.6 | 0.2 | 0.1 | 0 |

![](results/phase2/pair_handovers.png)
![](results/phase2/pair_failure_types_hys6_ttt3.png)

The CIO of 4 -> 5 raises the handovers on 4 -> 5 and removes its too-late failures.
The reverse direction rises less, and with Hys 6 dB and TTT 600 ms it barely moves
(3.6 to 4.6), as in Milestone 1. Failures on one edge are rare (about 1 per run at
most), which is the data sparsity Phase 3's GNN has to cope with.

### Threshold sensitivity (Hys 3 dB, TTT 0, means over 10 seeds)

The proposal asks for "a short sensitivity check" of the RLF thresholds. Qout -10, -8
and -6 dB; RLF after 3, 5 or 10 steps (0.6, 1, 2 s); window 3, 5 or 10 steps.
`results/phase2/threshold_sensitivity.csv` has every combination.

| CIO (dB) | Qout (dB) | RLF after | Too-late per run | Too-early per run | Wrong-cell per run |
|---|---|---|---|---|---|
| -6 | -10 | 1 s | 4.3 | 0 | 0 |
| -6 | -8 | 0.6 s / 1 s / 2 s | 40.8 / 19.5 / 5.2 | 0 | 0.1 / 0 / 0 |
| -6 | -6 | 1 s | 53.5 | 0 | 0 |
| 0 | -8 | 1 s | 0.1 | 0 | 0 |
| 0 | -6 | 0.6 s | 14.7 | 0.1 | 0.3 |
| +6 | any | any | 0 | 0 | 0 |

(Window 1 s; with a 0.6 s or 2 s window the too-early and wrong-cell means stay at or
below 0.6 and 1.5 per run.) The too-late count depends strongly on Qout and the RLF
duration, so both need a stated basis in the report; the direction of the CIO effect
and the absence of too-early failures do not depend on them.

## `closed_loop.py`: Eq. 2 as written against Eq. 2 split by failure type (20.10.2026)

```bash
uv run python experiments/closed_loop.py                       # about 25 minutes on 4 cores
uv run python experiments/closed_loop.py --methods split_nc    # rerun one method, merge into the saved results
```

The proposal's baseline (c), the empirical risk rule, in a closed loop: 10 iterations
on seeds 42-51 with the Phase 2 setting, each one update step from the observed
per-edge counts, then the final CIO matrix run on the unseen seeds 52-61. Rules
(`mro/cio_update.py`):

- **Eq. 2 as written:** one risk r = (too-late + too-early + wrong-cell) per attempt;
  dCIO = -eta (r - row mean).
- **Split, centred:** s = r_late - r_early, where "early" is too-early + wrong-cell +
  ping-pong; dCIO = +eta (s - row mean).
- **Split per edge (not centred):** dCIO = +eta s, each edge moved only by its own
  failures.

eta = 5 dB per unit of risk and the neighbour set (edges with an attempt or ping-pong
at zero CIO) are my choices, stated in the script. Each loop ran with the proposal's
safety gate (step halved, at most twice, if handovers fall below 90% of zero CIO or
the failure rate rises) and without it.

Unseen seeds, means per run (`results/closed_loop/test_summary.csv`):

| Hys 6 dB, TTT 600 ms | Handovers | Too-late | Ping-pongs | Failure rate |
|---|---|---|---|---|
| Zero CIO | 150.2 | 19.3 | 2.7 | 0.114 |
| Eq. 2 as written (gate or not) | 309.8 | 4.1 | 84.3 | 0.013 |
| Split, centred, gate / no gate | 149.3 / 138.5 | 19.5 / 25.7 | 2.5 / 1.9 | 0.116 / 0.157 |
| Split per edge, gate / no gate | 167.7 / 170.1 | 10.0 / 9.5 | 4.6 / 5.2 | 0.056 / 0.053 |

| Hys 3 dB, TTT 0 | Handovers | Too-late | Ping-pongs | Failure rate |
|---|---|---|---|---|
| Zero CIO | 234.9 | 0 | 25.8 | 0 |
| Eq. 2 as written | 234.9 | 0 | 25.6 | 0 |
| Split, centred, no gate | 226.2 | 0.9 | 18.9 | 0.004 |
| Split per edge, no gate | 188.6 | 2.7 | 9.0 | 0.014 |

(With the gate, both split rules stay at zero CIO in this setting.) No too-early
failures occurred in any run; wrong-cell failures stayed at 0.1 per run or fewer.

![](results/closed_loop/trace.png)

What this shows:

1. **Eq. 2 as written lowers the failure rate by trading it for ping-pongs.** Its
   risk does not count ping-pongs, and its row centring gives the busy, low-risk edges
   of each row a higher CIO, so users hand over much earlier: too-late failures fall
   from 19.3 to 4.1 per run, ping-pongs rise from 2.7 to 84.3 and handovers double;
   the CIOs end between -24 and +12 dB. This measured result replaces the earlier
   inference that Eq. 2 would make too-late edges later overall.
2. **Changing the sign alone does not help; the row centring has to go too.** The
   centred split barely moves at Hys 6 / TTT 600 ms and gets worse without the gate.
   [Inference on the cause: edges with one or two attempts have a risk of 0 or 1 and
   set the row mean, so the busy edges are pushed the wrong way.] Without centring,
   the split halves too-late failures (19.3 to 9.5) for 2.5 more ping-pongs, and at
   Hys 3 / TTT 0 it cuts ping-pongs from 25.8 to 9.0 for 2.7 too-late failures. At
   Hys 3 / TTT 0 it has not settled after 10 iterations (ping-pongs still falling,
   too-late failures still rising; `trace.png`), so eta and the stopping rule need
   tuning in Phase 3.
3. **The success test and the safety gate have to count ping-pongs.** By the
   proposal's criterion 2 (failure rate at least 10% lower, at least 90% of the
   handovers kept) Eq. 2 as written would pass easily (-89%, twice the handovers),
   and the gate blocks every split step at Hys 3 / TTT 0, where removing ping-pongs
   costs a few too-late failures. Too-late failures plus ping-pongs per run (Hys 6 /
   Hys 3): zero CIO 22.0 / 25.8, Eq. 2 as written 88.4 / 25.6, split per edge without
   the gate 14.7 / 11.7.

## `failure_model.py`: TR 36.839's failure model, with and without fast fading (20-21.10.2026)

```bash
uv run python experiments/failure_model.py      # about 20 minutes on 4 cores
uv run python analysis/fading_check.py          # how strong the fast fading is
uv run python analysis/fading_by_group.py       # walkers and cars apart
```

Phase 2 had no too-early failures. TR 36.839 (3GPP's LTE mobility study) gives a
sourced value for each part the Phase 2 model had to choose, so this script runs the
same CIO sweep with these failure models:

- **phase2:** the Phase 2 sweep as run (SINR below -8 dB for 1 s is an RLF, handovers
  never fail, half of the users in cars, walkers at 1.5 m/s).
- **tr36839:** radio link failure with T310 (Qout -8 dB, Qin -6 dB, T310 1 s);
  handover failures during the procedure (state 2: T310 is running when the handover
  command arrives; state 3: the target's wideband SINR is below Qout at the end of the
  execution, 90 ms after the decision); ping-pong = back within 1 s; walkers at 3 km/h,
  cars at 30 km/h. 20% of the users are in cars: the proposal only says "two speed
  groups" and TR 36.839 gives no mix, so the share comes from TR 38.913 section 6.1.2
  (dense urban, "80% indoor (3km/h), 20% outdoor (30km/h)"). [Our walkers are
  outdoors; the simulator has no indoor loss.]
- **tr36839_ff:** the same with fast fading, as TR 36.839 includes it: the 3GPP EPA
  channel for walkers and EVA for cars (TS 36.101 Annex B.2), Rayleigh fading
  with the classical Doppler spectrum, sampled every 10 ms. Each 200 ms step averages
  its 20 samples; the state-3 check takes the one sample at the end of execution.
  Every value and choice is stated in `mro/fading.py` and `ChannelConfig.fast_fading`.
- **tr36839_ff_cars0, tr36839_ff_cars50:** tr36839_ff with no cars, or half of the
  users in cars, to show what the cars change.

How strong the fading is (`analysis/fading_check.py`, standard deviation of the
wideband gain): one 10 ms sample 3.5 dB for walkers and 2.2 dB for cars; one
200 ms step 1.7 dB and 0.6 dB. For comparison, the shadowing has 6 dB and the serving
SINR changes by about 1.4 dB from one step to the next without fading. So fading is
small on the 200 ms values that A3 and Qout use, and large only on the single
sample of the state-3 check.

Same CIO on all pairs, Hys 3 dB, A3 on SINR (means per run over seeds 42-51,
`results/failure_model/summary.csv`; phase2 has 50% cars, the others 20%):

| CIO (dB) | -6 | -3 | 0 | +3 | +6 |
|---|---|---|---|---|---|
| **TTT 0**, too-late: phase2 / tr36839 / tr36839_ff | 19.5 / 34.7 / 40.8 | 3.9 / 16.5 / 22.9 | 0.1 / 3.6 / 7.1 | 0 / 0.1 / 0.5 | 0 / 0 / 0 |
| too-early: phase2 / tr36839 / tr36839_ff | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 1.9 | 0 / 1.2 / 144.6 |
| ping-pongs: phase2 / tr36839 / tr36839_ff | 3.3 / 0 / 0 | 8.7 / 0 / 0.1 | 24.0 / 1.4 / 10.1 | 120.8 / 29.6 / 302.3 | 1,798 / 1,750 / 1,682 |
| **TTT 400 ms**, too-late: phase2 / tr36839 / tr36839_ff | 37.7 / 59.1 / 68.2 | 11.4 / 44.7 / 54.0 | 0.8 / 27.7 / 36.8 | 0 / 13.3 / 19.2 | 0 / 9.2 / 16.1 |
| too-early: phase2 / tr36839 / tr36839_ff | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 3.2 | 0 / 0.1 / 33.4 |
| ping-pongs: phase2 / tr36839 / tr36839_ff | 2.3 / 0 / 0 | 5.8 / 0 / 0 | 13.5 / 0.1 / 0.1 | 60.7 / 8.8 / 24.6 | 423 / 455 / 291 |

(The ping-pong window is 3 s in phase2 and 1 s in the TR 36.839 models, so ping-pongs
are not comparable across them.)

Share of cars, tr36839_ff, A3 on SINR, Hys 3 dB, TTT 400 ms:

| Cars | Too-late at CIO 0 | Too-early at CIO +6 | Ping-pongs at CIO +6 |
|---|---|---|---|
| 0% | 10.0 | 38.9 | 308.6 |
| 20% (main) | 36.8 | 33.4 | 290.6 |
| 50% | 75.8 | 28.7 | 261.6 |

What this shows:

1. **Too-early failures need fast fading.** Without it, even with handover failures
   during the procedure, there are at most 1.7 too-early failures per run (A3 on
   RSRP, CIO +6 dB, no TTT). With EPA/EVA fading they appear once the CIO is above
   the hysteresis: 1.9 at +3 dB and 144.6 at +6 dB with no TTT, 33.4 at +6 dB with TTT
   400 ms. Almost all of them (143.5 of 144.6) are state-3 handover failures that
   re-establish on the source cell. So the model now shows the whole trade-off MRO is
   about: too-late failures at a low CIO, too-early failures and ping-pongs at a high
   CIO. This was not tuned: the fading, the speeds, the share of cars and the
   thresholds all come from 3GPP documents.
2. **Fading is present but not dominant at sensible settings.** At CIO 0 with TTT
   400 ms it adds 9.1 too-late failures (27.7 to 36.8) and 2.6 state-3 failures per
   run. Where it matters is no TTT with CIO at or above the hysteresis: ping-pongs at
   +3 dB go from 29.6 to 302.3, because the 1.7 dB step-to-step fading is enough to
   cross a 0 dB margin back and forth. That is what TTT is for.
3. **Fading hits walkers, as TR 36.839 says** ("it may have a big impact to low speed
   UE's handover performance"); see `analysis/README.md` for walkers and cars apart.
   A walker's fades last tens of ms (Doppler 7 Hz), long enough to hit the 200 ms
   window; a car's EVA fades average out in it. The cars barely change too-early
   failures and ping-pongs (table above): those come from the walkers.
4. **Cars cause most too-late failures even as a 20% minority.** At CIO 0 with TTT
   400 ms, too-late failures are 10.0 per run with no cars, 36.8 with 20% and 75.8
   with 50%. A handover decided while T310 runs fails (state 2) and the user stays on
   the failing cell. [Inference on the cause, from the layout: neighbouring sites are
   27 to 70 m apart, so a car at 30 km/h crosses a cell in about 6 s, and TTT, the L3
   filter and 3 dB of hysteresis together are slow next to that. 3GPP's dense urban
   scenario has 200 m between macro sites (TR 38.913 section 6.1.2). mobile-env's
   large layout is as dense as a small-cell network, while the path loss (Hata) and
   the 30 dBm transmit power are macro values. This is a property of the layout, not
   a bug.]
5. **A3 on RSRP (TR 36.839) and on SINR (the proposal) give the same picture at
   different scales.** The SINR gap between two cells is about 1.5 to 2 times their
   power gap (finding 4 of the Phase 2 sweep), so a CIO of x dB on SINR moves the
   handover point by only about x/2 dB of received power. With fading and no TTT,
   SINR at CIO -6 dB is close to RSRP at -3 dB (too-late 40.8 and 45.7 per run), and
   at +6 dB SINR gives fewer too-early failures than RSRP (144.6 against 264.0).
6. **Consistency check:** tr36839_ff_cars50 gives exactly the numbers the first run of
   tr36839_ff gave with 50% cars (20.10.2026), so nothing else changed.

### The closed loop again, on the TR 36.839 model with fast fading (20-21.10.2026)

```bash
uv run python experiments/closed_loop.py --model tr36839_ff --metric sinr --methods eq2 split_nc --gates pingpong none
# about 1 hour on 4 cores; results/closed_loop_tr36839_ff_sinr/
```

Same loop as above (10 iterations on seeds 42-51, test on 52-61, eta 5 dB, A3 on SINR
as in the proposal), on the `tr36839_ff` model with 20% of the users in cars, with the
safety gate that counts ping-pongs and handover failures on the right target as
problems ("pingpong": the step is kept only if the problem rate does not rise and at
least 90% of the needed handovers, h - 2 x ping-pongs, remain) and without a gate.
Problem rate = (too-late + too-early + wrong-cell + ping-pongs + handover failures that
re-establish on their own target) per attempt; HOF rate = handover failures per
handover attempt (TR 36.839).

Unseen seeds, means per run (`test_summary.csv`), and the paired difference in
problems per run to zero CIO on the same seeds with a 95% confidence interval
(`test_paired.csv`):

| Hys 6 dB, TTT 600 ms | Handovers | Too-late | Too-early | Ping-pongs | HOFs | Problem rate | Problems per run vs zero CIO |
|---|---|---|---|---|---|---|---|
| Zero CIO | 23.6 | 59.0 | 0 | 0 | 57.9 | 0.718 | |
| Eq. 2 as written, no gate | 917.2 | 60.2 | 243.8 | 433.2 | 477.1 | 0.851 | +772.5 (+687.1 to +857.9) |
| Eq. 2 as written, gate | 54.0 | 50.9 | 0.6 | 1.0 | 58.3 | 0.523 | -4.4 (-6.2 to -2.6) |
| Split per edge, no gate | 206.3 | 30.8 | 10.3 | 26.2 | 80.8 | 0.349 | +23.4 (+12.7 to +34.1) |
| Split per edge, gate | 117.6 | 33.8 | 1.5 | 4.6 | 59.9 | 0.314 | -11.8 (-17.8 to -5.8) |

| Hys 3 dB, TTT 0 | Handovers | Too-late | Too-early | Ping-pongs | HOFs | Problem rate | Problems per run vs zero CIO |
|---|---|---|---|---|---|---|---|
| Zero CIO | 159.5 | 6.4 | 0 | 10.2 | 20.3 | 0.160 | |
| Eq. 2 as written, no gate | 1,438.6 | 3.3 | 78.1 | 1,037.8 | 209.5 | 0.858 | +1,210.7 (+1,052.2 to +1,369.2) |
| Eq. 2 as written, gate | 159.5 | 6.4 | 0 | 10.2 | 20.3 | 0.160 | 0 (no step accepted) |
| Split per edge, no gate | 155.6 | 6.9 | 0 | 10.1 | 21.8 | 0.159 | -0.7 (-4.4 to +3.0) |
| Split per edge, gate | 152.9 | 7.5 | 0 | 8.6 | 21.9 | 0.153 | -1.9 (-5.5 to +1.7) |

What this shows:

1. **Eq. 2 as written fails worse once too-early failures exist.** Without a gate it
   raises the CIO of the busy edges until users ping-pong: at Hys 3 / TTT 0 ping-pongs
   go from 10.2 to 1,037.8 per run and too-early failures from 0 to 78.1; at Hys 6 /
   TTT 600 ms too-early goes from 0 to 243.8. In the Phase 2 model this showed only as
   ping-pongs; with fading the same early handovers also fail.
2. **The split per edge with the ping-pong gate is the best rule in the too-late-heavy
   setting.** At Hys 6 / TTT 600 ms it cuts too-late failures from 59.0 to 33.8 per
   run and problems by 11.8 per run (-17.8 to -5.8), for 1.5 too-early failures and
   4.6 ping-pongs; the problem rate falls from 0.718 to 0.314. Eq. 2 as written with
   the same gate gains less (-4.4 problems, rate 0.523). The gate stopped the split
   after 2 iterations. Without the gate the split goes on: the problem rate still
   halves (0.349), but more handovers bring more problems in total (+23.4 per run),
   mostly ping-pongs and handover failures.
3. **Where zero CIO is already good, no rule helps, and none harms with the gate.** At
   Hys 3 / TTT 0 no difference to zero CIO is significant. With 50% cars (the first
   run, 20.10.2026) the split's accepted steps made the test seeds slightly worse
   (+6.2 problems per run, +1.9 to +10.5). The split's final CIOs sit at -5 and +5 dB
   on many edges: an edge with a single failure has a risk of 1 and moves by the full
   eta. [Inference: steps driven by edges with one or two events follow noise in the
   training seeds; Phase 3 should require a minimum number of events per edge, or
   shrink the risk of rare edges.]
4. **The Hys 6 / TTT 600 ms setting is extreme in this model.** At zero CIO 71% of
   handover attempts fail (HOF rate 0.713), nearly all in state 2: by the time A3 has
   held 6 dB for 600 ms and the L3 filter has followed, T310 is already running. This
   comes from the layout's scale (finding 4 of `failure_model.py`).

The first run of this loop (20.10.2026, 50% cars) gave the same ranking: split per
edge with the gate -20.1 problems per run (-30.7 to -9.5), Eq. 2 as written with the
gate -3.6 (-11.9 to +4.7).

### The closed loop with A3 on RSRP (8.11.2026)

```bash
uv run python experiments/closed_loop.py --model tr36839_ff --metric power --methods eq2 split_nc --gates pingpong none
# about 1 hour on 4 cores; results/closed_loop_tr36839_ff_power/
```

Prof. Aravanis suggested A3 on RSRP for now (30.10.2026), so the loop above was repeated
with `--metric power`, everything else unchanged (unseen seeds 52-61, means per run,
`test_summary.csv` and `test_paired.csv`). Problems per run against zero CIO, with the
95% confidence interval:

| Setting | Proposal's rule, gate | Split per edge, gate | Split per edge, no gate |
|---|---|---|---|
| Hys 6 dB, TTT 600 ms | +38.7 (+20.4 to +57.0) | -8.9 (-16.7 to -1.1) | +54.2 (+36.7 to +71.7) |
| Hys 3 dB, TTT 0 | -0.1 (-0.6 to +0.4) | +4.8 (+0.7 to +8.9) | +11.8 (+9.0 to +14.6) |

At Hys 6 dB / TTT 600 ms zero CIO has 72.4 too-late failures and 3.4 handovers per run;
the split rule with the gate gives 31.0 too-late failures and 164.4 handovers. The order
of the methods is the same as with SINR, but at Hys 3 dB / TTT 0 the gated split rule is
slightly worse than zero CIO on RSRP (4.6 more ping-pongs per run), where on SINR it was
not significantly different from zero CIO (-1.9, -5.5 to +1.7; on SINR it is the proposal's
rule that the gate kept at zero CIO). Phase 3 has to tune eta and the stopping rule.

The gated proposal's rule is worse than zero CIO on unseen seeds at Hys 6 dB / TTT 600 ms
(+38.7) because the gate compares problems per handover attempt on the training seeds: there
the rule raised handovers from 4.1 to 107.0 per run, so the rate fell from 0.95 to 0.76
while ping-pongs rose from 0 to 50.3 (`trace.csv`).

## Phase 3, revised plan (17.11.2026): label fixes, tuned common baseline, headroom test

The 17.11.2026 review changed the order of Phase 3: fix the labels, separate the
network from the traffic, tune a common baseline, and test whether a per-edge
CIO has any room over it before training an estimator (go/no-go gate). The code
is in `experiments/phase3/`, the results in `experiments/results/phase3/`.

**Model "phase3"** (`experiments/failure_model.py`): the TR 36.839 model with fast
fading (`tr36839_ff`), A3 on RSRP, 20% cars at 30 km/h, 80% walkers at 3 km/h,
200 ms steps, with two label fixes:

- the TR 36.839 state-3 handover failure is checked on the mean of the 20 samples
  (200 ms) of the target's SINR ending at the end of execution, TR 36.839's
  "filtered average", instead of one 10 ms sample (`HandoverExecution.state3_samples`,
  default 20; the older models keep 1 and still reproduce their saved runs,
  `tests/test_phase3_labels.py`);
- the too-early / wrong-cell window is 3 s instead of 1 s. With 1 s, equal to T310,
  an RLF could only be too-early if T310 started on the step of the handover.
  3GPP gives no value (TS 38.300 15.5.2.2.2: a "UE reported timer" against a
  configured threshold); 2 s and 5 s are run as a check.

**Network and traffic seeds** (`simulate(..., network_seed=...)`): the network is the
shadowing map; the traffic seed draws the users, who drives and the fading. Test
networks 100-109, training networks 200-239; every network has its own traffic
seeds (`experiments/phase3/common.py`). Earlier results used one seed for both, so
their training and test seeds were different networks.

**Score.** Problems per user-minute: too-late + too-early + wrong-cell + ping-pong
(counted 1) + handover failures that re-establish on the target. With the same
traffic the user-minutes do not depend on the setting, so this ranks settings as
problems per run does (about 40 user-minutes per 80 s run of the large layout).

### Fixed labels on the old Table 3 runs (`failure_model.py --models phase3`)

See `results/failure_model/summary.csv`, model `phase3`, next to `tr36839_ff` (same
seeds 42-51, so the same networks and traffic). A3 on RSRP, Hys 3 dB, means per run,
first implementation -> fixed labels:

| Common CIO, TTT | Too-late | Too-early | Wrong-cell | HOF on target | Ping-pongs |
|---|---|---|---|---|---|
| 0 dB, 0 ms | 11.1 -> 10.2 | 0 -> 0 | 0.2 -> 1.0 | 3.3 -> 0.1 | 0.7 -> 0.7 |
| +3 dB, 0 ms | 0.3 -> 0.0 | 0.1 -> 0.2 | 3.5 -> 0.9 | 62.3 -> 3.7 | 300.8 -> 301.8 |
| 0 dB, 400 ms | 46.9 -> 45.6 | 0 -> 0.4 | 0.2 -> 0.8 | 0.7 -> 0.0 | 0 -> 0 |
| +3 dB, 400 ms | 18.6 -> 14.1 | 3.2 -> 2.1 | 1.9 -> 3.7 | 8.8 -> 0.4 | 21.8 -> 22.9 |
| +6 dB, 400 ms | 20.2 -> 4.1 | 64.8 -> 31.6 | 5.3 -> 9.5 | 35.1 -> 1.5 | 516.1 -> 555.5 |

Most "HOF on target" problems were single deep 10 ms fades. Too-late failures at a high
CIO were mostly returns to the source shortly after a handover, now too-early or
wrong-cell. The trade-off (too-late at a low CIO, too-early and ping-pong at a high
one) holds.

### Tuned common baseline (`experiments/phase3/baseline.py`)

With one CIO on all pairs only Hys - CIO matters; the script checks this once on the
full model (identical counts and failures). Grid: effective hysteresis 1 to 4 dB in
0.5 dB steps x TTT 0, 200, 400 ms (extended at the edges if the best lies there).

| Networks | Runs per setting | Best (Hys_eff, TTT) |
|---|---|---|
| test 100-109 | 20 training traffic runs | 2.5 dB, 0 ms on all 10 |
| training 200-209 | 10 | 2.5 dB, 0 ms on 8; 3.0 dB on 200; 2.0 dB on 207 |

Mean problem rate over the training networks (problems per user-minute):

| Hys_eff | TTT 0 | 200 ms | 400 ms |
|---|---|---|---|
| 1.0 dB | 1.558 | 0.624 | 0.771 |
| 1.5 dB | 0.711 | 0.571 | 0.854 |
| 2.0 dB | 0.380 | 0.642 | 0.980 |
| 2.5 dB | **0.318** | 0.764 | 1.106 |
| 3.0 dB | 0.357 | 0.916 | 1.240 |
| 3.5 dB | 0.445 | 1.083 | 1.376 |
| 4.0 dB | 0.578 | 1.247 | 1.496 |

The layout-wide setting (best mean over 200-209) is the same 2.5 dB / TTT 0, so on the
test networks the layout-wide and the network-tuned baselines are identical.

### Headroom test, the go/no-go gate (`experiments/phase3/headroom.py`)

For each test network, from its tuned common setting, the direction rule
(`mro/cio_update.py`: one Q-OffsetRange step up where the lateness balance
d = (L - E) / A > 1%, down where d < -1%, on edges with at least 5 late or early
events) runs on counts pooled over 20 training traffic runs, with the acceptance
check on the same runs (problem rate must not rise, useful handovers at least 90%
of the start) and a stop at the first rejected step. The final matrix and the common
setting are then run on 10 new traffic runs of the same network. This is a ceiling:
an estimator that drives the same rule from a short observation can at best reach it.

Gate, fixed before the run (from the review): GO if the network-level 95% CI of
(per-edge - common) is below 0 and the pooled relative reduction is at least 10%.

**Result: NO-GO.** Per test run (10 networks x 10 runs):

| Setting | Too-late | Too-early | Wrong-cell | Ping-pong | HOF on target | Problems | Handovers |
|---|---|---|---|---|---|---|---|
| Common (Hys_eff 2.5 dB, TTT 0) | 5.61 | 0.34 | 0.93 | 2.32 | 0.08 | 9.28 | 123.8 |
| Per-edge (ceiling) | 5.24 | 0.42 | 0.90 | 2.81 | 0.08 | 9.45 | 126.0 |

Problem rate 0.232 (common) and 0.236 (per-edge) per user-minute: per-edge is 1.8%
worse, network-level difference +0.0042 per user-minute (95% CI -0.0019 to +0.0104).
In 5 of the 10 networks no step passed the acceptance check; in the other 5 one
step did. The rule trades too-late failures for ping-pongs (-0.37 and +0.49 per run).

Robustness checks (`experiments/results/phase3/headroom_summary.csv`; each is a
separate run of the rule; the common rival is always the tuned common setting):

| Variant | Per-edge vs common | 95% CI of the difference (per user-minute) | Gate |
|---|---|---|---|
| main (ping-pong weight 1 in the rule, tau 1%, n_min 5, window 3 s) | -1.8% | -0.0019 to +0.0104 | no-go |
| Alizadeh et al. weights in the rule (ping-pong 0.1) | -1.1% | -0.0004 to +0.0054 | no-go |
| tau 2% (the review pilot's value) | -1.2% | -0.0048 to +0.0103 | no-go |
| n_min 10 | +1.6% | -0.0131 to +0.0056 | no-go |
| window 2 s in the rule's counts | -0.8% | -0.0016 to +0.0051 | no-go |
| window 5 s | -2.5% | -0.0019 to +0.0134 | no-go |
| rule centred on the row's balance (Eq. 2 centring) | -0.2% | -0.0031 to +0.0041 | no-go |
| rule centred on the network's balance | -1.2% | -0.0109 to +0.0164 | no-go |
| rule started from Hys_eff 3.0 dB (0.5 dB off the tuned value) | 0.0% | -0.0254 to +0.0254 | no-go |
| rule started from Hys_eff 2.0 dB | -20.2% | +0.0234 to +0.0701 | no-go |

The ping-pong weight in the score at 0.1 or 2 instead of 1 gives +3.8% and -5.7% for
the main matrix (no CI excludes 0). The window does not change the score at all: it
only moves a failure between too-early, wrong-cell and too-late, which all count 1.

**Why the review's pilot found 13%.** Started 0.5 dB off the tuned value (Hys_eff
3.0 dB, the pilot's 1 dB grid chose 3 dB on two of its networks), the rule cuts the
problem rate by 14% against that start (95% CI of the difference -0.055 to -0.021
per user-minute) and ends exactly where the tuned common setting is. From 2.0 dB
it gains 6% against its start and stays 20% worse than the tuned setting. So the
gain of per-edge tuning over a coarsely tuned common setting is a global shift in
disguise; over a common setting tuned in 0.5 dB steps there is none.

**What is in the edges** (`experiments/phase3/edge_signal.py`, the 30 runs at the
common setting per network): 251 directed edges have at least 5 late or early
events; on 72 of them the balance is above +1% with a bootstrap CI that excludes the
dead band, and on 5 below -1%. At the tuned setting the network-wide balance is
+0.6% to +3.6% (late events are 58-74% of late and early events): the problem rate
is lowest where late failures still outnumber premature handovers, because going
0.5 dB further (Hys_eff 2.0 dB) adds 5.3 ping-pongs per run and removes only 2.3
too-late failures (test networks, training runs, `baseline/grid_test_networks.csv`). The direction
rule aims at L = E, which is not that optimum. 72 edges also differ from their
row's balance beyond the dead band, but the centred rules, which move only those,
gain nothing either: in this layout the edges differ in their counts, not in what
a CIO step does to them (inference from the centred runs).

### Re-run under the fixed definitions (`--model phase3_v2`, 9.12.2026)

After the 7.12.2026 definition fixes the baseline, the headroom test and its variants were re-run with
`--model phase3_v2` (each Phase 3 script takes `--model`; the default `phase3` keeps the historical definitions, so
the tables above stay reproducible). Results are in `results/phase3_v2/`; the outcome is run R83 in the development records.

### Steps 5-7 (not run)

`estimators.py`, `offline.py`, `closedloop.py` and `transfer.py` implement the
offline estimator comparison (raw f/h, empirical Bayes, MLP, cell GNN, edge-centred
directed GNN on the line graph and its direction-removed ablation), the closed loop
with the share of headroom recovered, and the 13 -> 7 cell transfer. They are unit
tested (`tests/test_phase3_estimators.py`) but were not run: with no headroom over
the tuned common setting, the share of headroom recovered has no denominator, as
the plan says.

## `dirgnn/`: the Dir-GNN draft experiment (2-10.12.2026)

Models (`failure_model.py`, listed in `dirgnn/data.py`) are pedestrian scenarios on one cell type; each runs the
same protocol from the repository root:

```bash
experiments/dirgnn/protocol.sh MODEL [load|flow] [screen|dirgnn|all]   # FEATURES=rsrq adds the crossing-SINR feature
uv run python experiments/dirgnn/summarize.py MODEL                     # table: problems and handovers per run
```

`screen.py` (calibration against TR 36.839, common sweep, directed gate), `asymmetry.py` (direction difference of
the crossing SINR), `train.py` and `loop.py` (Dir-GNN training and closed loop), `front.py` (distance to the flat
front), `per_cell.py` and `direct_search.py` (per-cell and direct per-edge rivals), `diagnose.py` (does the predictor
rank the gate's grid), `backtest.py` (cached runs reproduce after a code change), `room_map.py` (report figure).

Scripts added for the later runs (each names its run register row in its first lines):

| Script | What it does |
|---|---|
| `data.py` | Networks, graphs, offset matrices W and samples of the draft experiment. |
| `checks.py` | Is there direction asymmetry to learn, how much of the labels is learnable, does the model's response to an offset match the simulator's. |
| `kpi.py`, `hocost.py`, `scores.py`, `sparse_edges.py` | Side KPIs of a finished loop, handover cost, score sensitivity (R54), sparse and worst edges (R52). |
| `stats.py` | Statistics table over every stored paired test (R65, R66). |
| `arm_contrasts.py`, `direction_ablation.py` | Directed against undirected and no-message-passing twins (R89); direction removed from the final offsets (R86). |
| `fresh_traffic.py`, `r93_analysis.py` | Frozen offsets on traffic seeds never used before, and their analysis (R93). |
| `layout_features.py`, `transfer_analysis.py` | 13 -> 7 cell transfer: feature scale check (R53) and the transfer test in both directions (R95). |
| `room_diagnostic.py` | Why there is (no) room for a directed correction, over scenarios (R85). |
| `backtest_plan.py`, `backtest_run.sh`, `backtest_table.py` | Re-run of every earlier result after a definition fix (R82, R83) and its table. |
| `identity_check.py` | An option added with its default off must give the stored results again (`docs/identity/`). |

The final report, the final paper and the earlier paper with its guide are in `docs/final/`.

