# How this project uses mobile-env

Checked against the source of mobile-env 2.1.0 (the version pinned in
`uv.lock`) on 20.10.2026. The proposal keeps mobile-env "only for user movement
and path loss" (Phase 1); everything else is the project's own code in `mro/`.

## What is used

| Part of mobile-env | How `mro/simulator.py` uses it |
|---|---|
| Scenarios `mobile-{small,medium,large}-central-v0` | Site positions and the map size. Created and seeded exactly as the prototype does (`config={"seed": s, "reset_rng_episode": True}`, then `reset(seed=s)`). |
| `env.step(actions)` | Called with action 0 for every user. Action 0 is `NOOP_ACTION` (`core/base.py`), so no connection is made or released; the step only moves the users (`movement.move`) and advances time. |
| Random-waypoint movement | User positions. Each user walks in a straight line to a random waypoint, `velocity` map units per step, then draws a new one. |
| Arrival pattern `NoDeparture` | All 30 users (large layout) are active from step 0 to the end of the episode. |
| `OkumuraHata.power_loss` | Path loss with `pathloss="mobile-env"` (Phase 1). With `pathloss="hata-km"` the same formula is computed in `mro/radio.py` with the distance in km. |
| Site and user attributes | Transmit power 30 dBm, 2500 MHz, 50 m masts, user height 1.5 m, noise 10^-9 mW (-90 dBm). |

Users are measured at their position at step t, then `env.step` moves them.

## What is not used

mobile-env's connections, its connect/disconnect actions, the scheduler, data
rates, utilities, rewards, observations and its SNR connection threshold
(2e-8, -77 dB). The serving cell, A3, TTT, hysteresis, L3 filter, shadowing,
SINR and failure labels are all in `mro/`.

## Problems found and how they are handled

| Problem in mobile-env | Effect | Handling |
|---|---|---|
| The Hata distance term expects km; mobile-env passes the distance in map units (metres, an inference: heights are in m and the default speed of 1.5 is a walking speed). | Every link loses 3 x (44.9 - 6.55 log10 50) = 101.3 dB too much; noise dominates everything (median SNR -63 dB). | `pathloss="hata-km"`. The offset is the same on every link, so A3 decisions do not change (tested); only absolute levels do. |
| `BaseStation.point` and `UserEquipment.point` truncate positions to whole numbers before the distance is computed. | Distances are off by up to about 1.4 m. A user in the same 1 m square as a site gets distance 0, and log10(0 + 1e-16) gives a path loss of about -405 dB (received power about +435 dBm). This happened on 5 of 312,000 user-site links in the Phase 1 runs (seeds 42-51). | `hata-km` uses at least 1 m. Effect on Phase 1: see below. |
| The movement area is built from the default 200 x 200 size, before the scenario sets the map size. | In the large (300 x 300) and medium (200 x 300) layouts users never reach part of the map; in the large layout 8 of 13 sites are outside their area. | `whole_map=True` passes the map size to the movement. |
| No time unit. | TTT, the L3 filter, the RLF timer and speeds have no stated duration. | `step_s` sets a duration; speeds are given in m/s. |
| Every site is identical (30 dBm, 50 m) and the SNR has no interference. | Symmetric cell borders; no SINR. | Correlated shadowing (`mro/shadowing.py`) and full-load SINR (Eq. 4, `mro/radio.py`). |
| Okumura-Hata is defined for 150-1500 MHz and 1-20 km; mobile-env uses 2500 MHz and sites 27-70 m apart. | The slope of the path loss is outside the model's validated range. | Kept, because the proposal uses mobile-env's path loss; reported as a fidelity limit (proposal, Section 5). |

## Effect of the distance-0 case on Phase 1

None found. In the Milestone 1 runs (large layout, 80 steps, seeds 42-51, the
default movement area) distance 0 happens at 5 user-steps: seed 43 step 58
(user 16, site 0), seed 44 step 3 (user 16, site 2), seed 46 step 57 (user 4,
site 2), seed 48 step 43 (user 27, site 2) and seed 51 step 64 (user 11,
site 2). At each of them:

- with the 1 m minimum, the site is 59.2 dB above every other cell, more than
  the largest offset in the sweep can bridge (CIO -6 to +6 dB, Hys up to 6 dB:
  12 dB), so no A3 condition can come out differently than with the singular
  value;
- the user was already served by that site at that step and the step before,
  in every Milestone 1 setting (all 156 settings re-run for each of the five
  seeds concerned, 780 runs; `analysis/dist0_check.py`, output in
  `analysis/README.md`).

So the singular value changed no handover and no lateness measure in
Milestone 1.

## Why one step is 200 ms

mobile-env has no clock, so until Phase 2 every timing value was a step count.
the author set one step to 200 ms on 20.10.2026 (`ChannelConfig.step_s = 0.2`). The
reasons:

1. **The L3 filter is defined for 200 ms samples.** TS 36.331, 5.5.3.2: the UE
   adapts the filter "observing that the filterCoefficient k assumes a sample
   rate equal to 200 ms" (checked on itecspec.com, Rel-19 text, 20.10.2026). At
   one measurement per 200 ms step, k = 4 in Eq. 3 means what it means in the
   standard; at 1 s per step the same k would smooth over five times as long.
2. **Standard time-to-trigger values are mostly below 1 s.** TS 36.331 allows
   0, 40, 64, 80, 100, 128, 160, 256, 320, 480, 512, 640, 1024, 1280, 2560 and
   5120 ms (checked in srsRAN's ASN.1 tables). With 1 s steps everything below
   1024 ms becomes 0 or one step; with 200 ms steps TTT can be 0, 200, 400,
   600 ms (closest to 640 ms) and so on, still a whole number of steps as the
   proposal requires.
3. **A radio link failure needs a duration.** "SINR below Qout for a while"
   becomes 1 s = 5 steps instead of a single sample.
4. **Vehicles cross borders in several measurements.** At 30 km/h a user moves
   1.7 m per step instead of 8.3 m, so TTT and the failure labels see each
   border crossing over several steps.

The cost is five times as many steps for the same simulated time. 160 ms steps
would hit 160, 320, 480 and 640 ms TTT exactly but no longer match the filter's
200 ms sample rate, so 200 ms was kept.
