# Identity check: ChannelConfig.interference_rest_db

, 10 Dec 2026, written 07:38Z (`date -u`). Option added by commit 7e08c2f (= 450f79e, R92), default 0.0:
every cell keeps interference weight 1 (mro.simulator.interference_weight), so no existing run should change.
This file is the o2 identity record of the registry entry (docs/parameter_registry.json options_added_off);
copy in the project files: the development records

## What was checked (rule o3)
- Code: commit ad6737a (branch tip 68160eb + the check script; contains 7e08c2f), simulator code digest ffb74e261a
  (the digest after 7e08c2f; the stored results were made at 1ad81cfddb or earlier). Clean detached worktree
  wt_id, no local changes.
- Empty cache: every unit simulated into its own new folder idcache/NN; identity_check.py asserts the folder
  does not exist or is empty before the first run (empty_cache), and the queue deletes it before and after the unit.
  The runs are keyed with the tag fresh-<model>-..., so no stored cache entry can be read.
- Reference: the stored raw files committed in the repository (not new code against new code).
- Units (56), one process each, from experiments/dirgnn/identity_check.py:
  - --loops FOLDER (18 folders, 161 test_runs.csv files): for every closed loop of the folder, the first and last
    network of its test_runs.csv x its 10 test traffic seeds (net*100+50..59), full length: row "zero" (W = 0, Hys 3,
    TTT 0) and row "dirgnn" (the loop's stored final offsets, summary.json finals). Every column of the stored file
    compared as text, as test_runs.csv writes it.
  - --phase3 phase3 / phase3_v2 (20 headroom*/test_runs.csv): nets 100 and 109, row "common" (W = 0 at the
    network-tuned setting of baseline/best.json) and row "per_edge" (final_cio.npz, from the variant's start Hys).
  - --screen MODEL (33 models with screen.json and no loop files): the W = 0 row of the common sweep (Hys_eff 3 dB),
    all 12 fields, over all 10 test networks x 10 seeds (100 runs).
  - --asym MODEL (3 models with only asymmetry.json): all 8 fields (one W = 0 run per test network).
- Command: docs/identity/interference_rest_db_runs/id_queue.sh (units in id_units.txt); per-unit outputs NN.json,
  log progress.txt (06:35:48Z-07:34:30Z), copies in the development records
- Criterion: 0 differing cells.

## Result: 0 differing cells
| unit | kind | folder / model | stored files | cells compared | differing cells | runs simulated (empty cache) | exit code | code digest |
|---|---|---|---|---|---|---|---|---|
| 01 | loops | dirgnn | 14 | 13440 | 0 | 230 | 0 | ffb74e261a |
| 02 | loops | dirgnn/graph_crossings | 2 | 1920 | 0 | 60 | 0 | ffb74e261a |
| 03 | loops | dirgnn/graph_full | 4 | 3840 | 0 | 100 | 0 | ffb74e261a |
| 04 | loops | dirgnn_cars/graph_full | 3 | 2880 | 0 | 80 | 0 | ffb74e261a |
| 05 | loops | dirgnn_fading | 3 | 2880 | 0 | 60 | 0 | ffb74e261a |
| 06 | loops | dirgnn_pc/graph_full | 8 | 7680 | 0 | 140 | 0 | ffb74e261a |
| 07 | loops | dirgnn_pc/graph_full/features_rsrq | 20 | 19200 | 0 | 420 | 0 | ffb74e261a |
| 08 | loops | dirgnn_pc/graph_full/features_rsrq/layout_medium | 6 | 5760 | 0 | 100 | 0 | ffb74e261a |
| 09 | loops | dirgnn_pc3/graph_full/features_rsrq | 10 | 9600 | 0 | 170 | 0 | ffb74e261a |
| 10 | loops | dirgnn_pc_fading/graph_full/features_rsrq | 11 | 10560 | 0 | 230 | 0 | ffb74e261a |
| 11 | loops | dirgnn_pc_load70/graph_full/features_rsrq | 20 | 19200 | 0 | 410 | 0 | ffb74e261a |
| 12 | loops | dirgnn_umi_meas/graph_full | 5 | 4800 | 0 | 60 | 0 | ffb74e261a |
| 13 | loops | dirgnn_umi_meas/graph_full/features_rsrq | 10 | 9600 | 0 | 100 | 0 | ffb74e261a |
| 14 | loops | dirgnn_umi_meas_fading/graph_full/features_rsrq | 10 | 9600 | 0 | 130 | 0 | ffb74e261a |
| 15 | loops | dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq | 10 | 9600 | 0 | 190 | 0 | ffb74e261a |
| 16 | loops | dirgnn_umi_meas_load70_gather/graph_full/features_rsrq | 10 | 9600 | 0 | 200 | 0 | ffb74e261a |
| 17 | loops | dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq | 10 | 9600 | 0 | 170 | 0 | ffb74e261a |
| 18 | loops | dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq | 5 | 4800 | 0 | 80 | 0 | ffb74e261a |
| 19 | phase3 | phase3 | 10 | 9600 | 0 | 100 | 0 | ffb74e261a |
| 20 | phase3 | phase3_v2 | 10 | 9600 | 0 | 40 | 0 | ffb74e261a |
| 21 | screen | dirgnn_fading_2rx | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 22 | screen | dirgnn_fading_epa | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 23 | screen | dirgnn_fading_lognormal | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 24 | screen | dirgnn_hotspot | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 25 | screen | dirgnn_hotspot_admission | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 26 | screen | dirgnn_umi | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 27 | screen | dirgnn_umi_load70 | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 28 | screen | dirgnn_meas | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 29 | screen | dirgnn_flow | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 30 | screen | dirgnn_bounce | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 31 | screen | dirgnn_umi_meas_bounce | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 32 | screen | dirgnn_umi_meas_load70 | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 33 | screen | dirgnn_umi_meas_load70_flow50 | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 34 | screen | dirgnn_umi_meas_speeds | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 35 | screen | dirgnn_umi_meas_load70_speeds | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 36 | screen | dirgnn_umi_meas_load70_hotspot1 | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 37 | screen | dirgnn_umi_meas_load70_power | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 38 | screen | dirgnn_umi_meas_load50 | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 39 | screen | dirgnn_umi_meas_load90 | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 40 | screen | dirgnn_umi_meas_load90_hotspot1 | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 41 | screen | dirgnn_umi_meas_load90_gather | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 42 | screen | dirgnn_umi_meas_sinr | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 43 | screen | dirgnn_umi_meas_los | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 44 | screen | dirgnn_umi_meas_fading_2rx | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 45 | screen | dirgnn_umi_meas_manhattan | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 46 | screen | dirgnn_umi_meas_pa3 | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 47 | screen | dirgnn_umi_meas_pa3m3 | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 48 | screen | dirgnn_umi_meas_pc6 | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 49 | screen | dirgnn_umi_meas_pa0m6 | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 50 | screen | dirgnn_umi_meas_pa3r3 | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 51 | screen | dirgnn_pa0m6 | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 52 | screen | dirgnn_pa3r3 | - | 12 | 0 | 100 | 0 | ffb74e261a |
| 53 | asym | dirgnn_umi_meas_sitecorr | - | 8 | 0 | 10 | 0 | ffb74e261a |
| 54 | asym | dirgnn_pc_sitecorr | - | 8 | 0 | 10 | 0 | ffb74e261a |
| 55 | asym | dirgnn_umi_meas_legacy | - | 8 | 0 | 10 | 0 | ffb74e261a |
| 56 | screen | dirgnn_admission | - | 12 | 0 | 100 | 0 | ffb74e261a |

TOTAL: {'units': 56, 'files': 181, 'cells': 174180, 'diffs': 0, 'extra': 0, 'runs': 6400}

Columns: "cells compared" = stored cells (rows x columns) of the selected rows; "differing cells" counts a stored cell
whose new value is missing or not identical; no unit produced a row or key that the stored file lacks.

## o3-b: models without stored raw results (added 10 Dec 2026 08:07:36Z, date -u)
- Models: the 9 below (no stored raw result in the repository, only empty cache folders). dirgnn_tdl first (ledger L53).
- Method: W = 0 (Hys 3 dB, TTT 0), first and last test network (100, 109) x 10 test traffic seeds, full length,
  simulated twice: OLD tree 30de3d8 (parent of 7e08c2f, digest 1ad81cfddb) and NEW tree f04bfd9 (digest ffb74e261a),
  clean detached worktrees wt_old and wt_id, each run set into its own empty cache (asserted
  empty before the run, deleted after). Every C.totals field of every run compared (13 fields + net + traffic = 15
  cells per run).
- Script: docs/identity/interference_rest_db_o3b/o3b_totals.py (run with `python -I` from each tree root),
  o3b_compare.py; command o3b_queue.sh; log progress.txt (08:01:50Z-08:06:40Z); outputs MODEL.old.json,
  MODEL.new.json, MODEL.compare.json (copies in the development records).
- Criterion: 0 differing cells.

| model | old digest (30de3d8) | new digest (f04bfd9) | runs | cells compared | differing cells | runs simulated old / new |
|---|---|---|---|---|---|---|
| dirgnn_tdl | 1ad81cfddb | ffb74e261a | 20 | 300 | 0 | 20 / 20 |
| dirgnn_power | 1ad81cfddb | ffb74e261a | 20 | 300 | 0 | 20 / 20 |
| dirgnn_load50 | 1ad81cfddb | ffb74e261a | 20 | 300 | 0 | 20 / 20 |
| dirgnn_load70 | 1ad81cfddb | ffb74e261a | 20 | 300 | 0 | 20 / 20 |
| dirgnn_umi_meas_isd200 | 1ad81cfddb | ffb74e261a | 20 | 300 | 0 | 20 / 20 |
| dirgnn_umi_meas_load70_legacy | 1ad81cfddb | ffb74e261a | 20 | 300 | 0 | 20 / 20 |
| dirgnn_umi_meas_pa1c | 1ad81cfddb | ffb74e261a | 20 | 300 | 0 | 20 / 20 |
| dirgnn_umi_meas_pa2c | 1ad81cfddb | ffb74e261a | 20 | 300 | 0 | 20 / 20 |
| dirgnn_umi_meas_pa3c | 1ad81cfddb | ffb74e261a | 20 | 300 | 0 | 20 / 20 |

TOTAL cells 2700, differing 0

## Not covered, and why
- experiments/results/dirgnn_admission/v1_superseded/: superseded results of cache version 1 (capacity-refusal
  labels changed 05.12.2026); dirgnn_admission's current screen.json is checked (unit 56). Accepted by the review (A105).
- experiments/results/closed_loop*, phase2/: Phase 2 (models phase2, tr36839_ff), other scripts; no claims-ledger row.
  Accepted by the review (A105).
- Rows other than W = 0 and the learned / per-edge finals (common, rule, random, ...) are not part of o3.
- Coverage limit: where a loop's finals are all zero on the two networks, its "dirgnn" row repeats the W = 0 path.

## Earlier check (does not meet o3)
9 Dec 2026: the development records, 3 models x 1 run x 60 steps, old tree 96d7f1d vs new tree 76c2adb, equal.
