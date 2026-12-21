# Analysis scripts

Checks that the proposal, the meeting plan and the result write-ups rely on. The
prototype checks import `prototype/` unchanged and only wrap its functions to record
extra data; the later checks use the project's own simulator in `mro/`.

## `bs0_check.py`: why 99% of the prototype's handovers involve BS 0

```bash
uv run python analysis/bs0_check.py
```

It runs the prototype's baseline simulation (iteration 0, all-zero CIO) with the
large-environment settings from `prototype/README.md` and compares every logged handover
with the user's real serving cell and with the action the prototype chose.

Output on 12.10.2026:

| Quantity | Value |
|---|---|
| Logged handovers | 812 (same as the prototype's own count), 145 failures |
| Handovers involving BS 0 | 806 of 812 (99.3%): 401 to BS 0, 405 from BS 0 |
| User-steps with no connection | 1,235 of 2,400 (51.5%) |
| ...of which BS 0 was out of reach but another cell was in reach | 868 |
| Users never connected during the 80 steps | 5 of 30 |
| Handovers that are only a logging effect (user lost every connection and was logged as "BS 0") | 13 of 812 (1.6%) |
| Handovers to BS 0 at a step where the action switched the serving cell off | 345 of 401 |
| Handovers from BS 0 at a step where the action picked an A3 target | 347 of 405 |
| Handovers X to BS 0 whose previous handover for that user was BS 0 to X | 401 of 401 |

How the code produces this (`build_a3_action_for_ue` in
`prototype/recursive_gnn_cio_optimization.py`, and `apply_action` in mobile-env 2.1.0,
where an action connects the user if it is not connected and disconnects it if it is):

1. A user with no connection always gets action 1, which means "connect to BS 0". If BS 0
   is out of reach, nothing happens and the user stays unconnected, even when another
   cell is in reach.
2. A connected user whose serving cell has no neighbour passing the A3 test gets the
   serving cell's own index as its action, which disconnects it from that cell.
3. An A3 handover only adds a connection to the target, so the user keeps its BS 0
   connection while BS 0 stays in reach (418 user-steps had more than one connection).
   The result is a cycle: BS 0 to cell X by A3, then back to BS 0 when step 2 switches
   X off.

So the BS 0 handovers are real changes of the serving cell, but the connect/disconnect
action logic causes them; they are not handover decisions. Only 1.6% come from the way
an unconnected user is logged. This is why Phase 1 replaces the action logic with an
explicit serving cell per user.

## `risk_check.py`: how the prototype's edge risk becomes CIO values

```bash
uv run python analysis/risk_check.py          # prototype unchanged
uv run python analysis/risk_check.py --flip   # sign of the CIO step reversed before the safety gate
```

Runs the prototype with the large-environment settings from `prototype/README.md` and
records each iteration's candidate CIO matrix and the matrix the safety gate accepted.
About 4 minutes per run.

Output on 13.10.2026, prototype unchanged:

| Quantity | Value |
|---|---|
| Handovers and failure rate, baseline / after 5 iterations | 812, 17.9% / 773, 25.5% (same as the README) |
| Edge-step rows with a handover | 1,445 of 62,400 (2.32%) |
| Rows where the target equals (handover_count - normal_handovers) / handover_count, two of the model's input features | 1,445 of 1,445 |
| Directed edges with a handover, per iteration | 8, 9, 9, 9, 9 (of 156) |
| Edges with a handover in the last step's graph, which the CIO update uses | 3, 3, 2, 2, 3 |
| Standard deviation of the predicted risk over the edges | 0.0020, 0.0039, 0.0042, 0.0081, 0.0068 |
| Correlation of predicted risk with the observed failures / handovers, per iteration | -0.26, -0.10, +0.24, +0.25, +0.21 |
| CIO entries changed by each candidate step | 48 |
| Largest candidate step (the step is clipped to 2 before the row is centred again) | 3.667 |
| Share of the candidate step the safety gate accepted | 0.1, 0.01, 0, 0.02, 0.001 |
| Final CIO | 60 nonzero entries, from -0.180 to 0.367 |

With the update sign flipped, the failure rate still rises: 774 handovers, 22.6%. So the
direction of the update alone does not explain why the prototype's failure rate went up.

## `dist0_check.py`: did mobile-env's distance-0 path loss change Milestone 1?

```bash
uv run python analysis/dist0_check.py   # about 4 minutes on 4 cores
```

mobile-env truncates positions to whole metres, so a user in the same 1 m square as a
site gets distance 0 and a path loss of about -405 dB (see `docs/mobile_env.md`). The
script finds those user-steps in the Milestone 1 runs and re-runs every Milestone 1
setting for the seeds concerned.

Output on 20.10.2026:

| Quantity | Value |
|---|---|
| User-steps with distance 0 | 5 (seeds 43, 44, 46, 48, 51) |
| Lead of that site over every other cell with a 1 m minimum distance | 59.2 dB at all 5 (the sweep can bridge at most 12 dB) |
| Settings re-run | 780: all 156 sweep settings for each of the 5 seeds |
| Cases where the user was not already on that site at that step and the step before | 0 |

So the singular value changed no handover and no lateness measure in Milestone 1.

## `sinr_gap.py`: how much stronger hysteresis and CIO act on SINR than on power

```bash
uv run python analysis/sinr_gap.py
```

Records the received power and SINR of every user-step in the Phase 2 setting (zero
CIO, Hys 3 dB, TTT 0, seeds 42 and 43) and compares the gap between the two strongest
cells in SINR with the gap in power.

Output on 20.10.2026 (median of SINR gap / power gap):

| Power gap between the two best cells | All user-steps | Third cell at least 10 dB below the best |
|---|---|---|
| 0-1 dB | 1.47 (2,388) | 1.91 (413) |
| 1-3 dB | 1.55 (4,177) | 1.89 (1,098) |
| 3-6 dB | 1.64 (4,793) | 1.88 (1,891) |

User-step counts in brackets. With only two cells in play the ratio approaches 2
(each cell is the other's interferer); other cells pull it down.

## `too_early_check.py`: why the Phase 2 runs have no too-early failures

```bash
uv run python analysis/too_early_check.py   # about 2 minutes on 4 cores
```

Output on 20.10.2026 (Phase 2 setting, seeds 42-51, Hys 3 dB):

1. The new cell after a handover (TTT 0), over the 5 steps (1 s) that follow:

| CIO on all pairs | Handovers | Left the new cell again within 1 s | Lowest SINR of those that stayed: median / 1st percentile / minimum | Below Qout (-8 dB) at any step |
|---|---|---|---|---|
| 0 dB | 2,303 | 7.6% | 0.2 / -6.4 / -9.5 dB | 0.91% |
| +6 dB | 21,239 | 88.9% | 0.8 / -3.7 / -5.7 dB | 0% |

2. Failures per run when the TTT is as long as the failure timer or longer:

| CIO | TTT | Handovers | Too-late | Too-early | Wrong-cell |
|---|---|---|---|---|---|
| 0 dB | 600 ms / 1 s / 1.2 s / 2.6 s | 202 / 156 / 125 / 36 | 2.0 / 31.0 / 58.2 / 124.6 | 0 / 0 / 0 / 0 | 0 / 0.7 / 0.4 / 0 |
| +3 dB | same | 271 / 228 / 196 / 69 | 0 / 6.5 / 26.2 / 108.3 | 0 / 0.1 / 0 / 0 | 0 / 3.3 / 3.1 / 0.7 |
| +6 dB | same | 539 / 391 / 336 / 129 | 0 / 0.1 / 9.3 / 90.9 | 0 / 1.0 / 0.7 / 0.1 | 0 / 4.8 / 5.3 / 4.9 |

What it shows: A3 hands the user to a cell whose SINR is close to the old cell's,
around 0 dB at a border, which is 8 dB above Qout. The shadowing map is fixed and
the users move smoothly, so the new cell's SINR changes by a few dB per second at
most, and only 0.9% of handovers see it touch -8 dB at all (a failure needs 5 steps
in a row). When the new cell does get worse, the old one is better again and A3
hands the user back before the failure timer runs out: that is a ping-pong, not a
too-early failure. Even with a TTT of 1 s or more, which stops that quick return,
too-early failures stay at 1 per run or fewer; too-late failures grow instead.

So too-early failures need something the model does not have [Inference]: a target
cell that collapses within a second (fast fading, blockage), or a handover that
takes time and can fail while it runs. TS 36.300 22.4.2.2 counts that case too: a
too-early handover is an RLF "shortly after a successful handover" "or a handover
failure ... during the handover procedure", with re-establishment in the source cell
(checked on itecspec.com, Rel-19 text, 20.10.2026). The simulator's handovers are
instantaneous and always succeed, so only the first half can happen.

## `fading_check.py`: how strong the EPA/EVA fast fading is

```bash
uv run python analysis/fading_check.py
```

Standard deviation (and 1st percentile) of the wideband power gain of `mro/fading.py`,
60 users x 13 cells x 400 steps each, on 20.10.2026:

| | One 10 ms sample | 200 ms step, mean in dB | 200 ms step, RSRP |
|---|---|---|---|
| Walker, EPA, 3 km/h | 3.47 dB (-10.6 dB) | 1.75 dB (-5.6 dB) | 1.74 dB (-4.7 dB) |
| Vehicle, EVA, 30 km/h | 2.19 dB (-6.0 dB) | 0.58 dB (-1.9 dB) | 0.58 dB (-1.4 dB) |

For comparison: the shadowing has a standard deviation of 6 dB, and without fading
the serving SINR changes by 0.94 dB (standard deviation) from one step to the next
(TR 36.839 model with 20% cars, seed 42; 1.36 dB with 50% cars). The mean of the gain in dB is below 0 (-1.2 dB for a
walker's sample), because the mean of a logarithm is below the logarithm of the mean;
the linear mean is 1 (checked in `tests/test_execution.py`). A fading-averaged SINR
in dB is therefore about 1 dB lower than without fading, a real cost of fading on a
CQI-like measure, not a bias of the model. One run takes about 5 to 8 s with fading
against 1 s without.

## `fading_by_group.py`: walkers and vehicles apart

```bash
uv run python analysis/fading_by_group.py
```

TR 36.839 models, zero CIO, Hys 3 dB, A3 on RSRP, seeds 42-51, means per run, on
21.10.2026 (20% of the 30 users are cars: 6 cars, 24 walkers):

| | Walkers: handovers / state-2 / state-3 / too-late | Cars: handovers / state-2 / state-3 / too-late |
|---|---|---|
| TTT 0, no fading | 29.6 / 0.6 / 0 / 0.7 | 60.8 / 5.1 / 0 / 5.1 |
| TTT 0, fading | 49.1 / 9.2 / 3.4 / 3.3 | 58.2 / 8.4 / 0.1 / 7.8 |
| TTT 400 ms, no fading | 28.2 / 1.8 / 0 / 1.9 | 22.2 / 37.5 / 0 / 35.2 |
| TTT 400 ms, fading | 24.9 / 21.5 / 0.7 / 10.6 | 20.5 / 39.8 / 0.2 / 36.3 |

Fading changes the walkers' results and hardly the cars', as TR 36.839 expects
for low-speed users. With TTT 400 ms the 6 cars cause 36.3 of the 46.9 too-late
failures per run. [Inference: the cars' too-late failures come from the layout's
scale (sites 27 to 70 m apart, a cell crossed in about 6 s at 30 km/h), with or
without fading.]
