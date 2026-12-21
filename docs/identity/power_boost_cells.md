# Identity check: ChannelConfig.power_boost_cells

Written 19 Dec 2026. Option added by commit c6c15f4 (R98), default 0: the power plan draws half of the cells,
rounded down, as before (mro.simulator.power_plan_db: `count = channel.power_boost_cells or num_stations // 2`).
So no existing run should change. This file is the o2 identity record of the registry entry
(docs/parameter_registry.json, ChannelConfig.power_boost_cells).

## What was checked
- Code: branch hetnet-tests at 6c4375f (contains c6c15f4), simulator code digest 5b5a79e038. Result files of R98
  were not yet committed; no code file had local changes.
- Empty cache: each unit simulated into its own new folder (identity_check.py `--cache`, asserted empty before the
  first run); the runs carry the tag fresh-<model>-..., so no stored cache entry can be read.
- Reference: the stored raw files committed in the repository.
- Units (experiments/dirgnn/identity_check.py), chosen to cover the changed code path and the main result:
  - `--screen dirgnn_umi_meas_load70_power`: the only stored model with a power plan at the default cell count,
    so the one model that runs through the changed line. W = 0 row of the common sweep, 10 test networks x 10 seeds.
  - `--screen dirgnn_umi_meas`: a model without a power plan, same rows.
  - `--loops dirgnn_pc/graph_full/features_rsrq`: all 20 closed loops of the PC main result, first and last network
    x 10 test seeds, rows "zero" and "dirgnn", every column.
- Criterion: 0 differing cells.

## Result: 0 differing cells
| unit | kind | model / folder | stored files | cells compared | differing cells | exit code | code digest |
|---|---|---|---|---|---|---|---|
| id_screen_load70_power | screen | dirgnn_umi_meas_load70_power | - | 12 | 0 | 0 | 5b5a79e038 |
| id_screen_umi_meas | screen | dirgnn_umi_meas | - | 12 | 0 | 0 | 5b5a79e038 |
| id_loops_pc_rsrq | loops | dirgnn_pc/graph_full/features_rsrq | 20 | 19200 | 0 | 0 | 5b5a79e038 |

Per-unit outputs: power_boost_cells_runs/*.json. Run times (UTC, queue log): 23:23:03Z-23:26:16Z.
