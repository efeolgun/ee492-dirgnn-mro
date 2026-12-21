Old = git tag defs-v1 (da2c926); new = the result files in the working tree, run under defs-v2 (tag 532162f); table written at commit f93ef60. Each new file's run commit is in the run register (R82 row) and the backtest progress log.

| result | quantity | old | new | class old -> new | held |
|---|---|---|---|---|---|
| dirgnn_umi_meas_load70_disperse/asymmetry.json | share > 3 dB | 0.14 | 0.14 |  |  |
| dirgnn_umi_meas_load70_disperse/asymmetry.json | mean abs gap dB | 1.39 | 1.40 |  |  |
| dirgnn_umi_meas_load70_disperse/asymmetry.json | signed gap dB | -0.93 [-1.17, -0.69] | -0.93 [-1.17, -0.69] | below -> below | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 2.85 | 6.85 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 2.28 | 3.95 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | 0.27 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 161.05 | 171.75 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.01] | +0.04 [+0.01, +0.06] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.01] | +0.04 [+0.01, +0.06] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (problem rate) | +0.02 [+0.01, +0.03] | +0.04 [+0.01, +0.06] | above -> above | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus flat front at equal HO | +0.20 [-0.12, +0.53] | +0.56 [-0.16, +1.28] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 2 s) | +0.02 [+0.01, +0.03] | +0.04 [+0.01, +0.06] | above -> above | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 5 s) | +0.02 [+0.01, +0.03] | +0.04 [+0.01, +0.06] | above -> above | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 0.1) | +0.03 [+0.02, +0.04] | +0.04 [+0.01, +0.07] | above -> above | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 2) | +0.02 [-0.00, +0.04] | +0.03 [-0.03, +0.09] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 2.52 | 5.12 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 1.47 | 3.04 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | 0.27 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 173.99 | 175.80 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.01 [-0.02, -0.00] | -0.01 [-0.02, +0.01] | below -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.01 [-0.02, -0.00] | -0.01 [-0.02, +0.01] | below -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.01 [+0.00, +0.02] | -0.01 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | +0.37 [+0.02, +0.73] | -0.23 [-0.62, +0.15] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.01 [+0.00, +0.02] | -0.01 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.01 [+0.00, +0.02] | -0.01 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.00, +0.02] | +0.02 [+0.00, +0.03] | above -> above | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.02 [+0.00, +0.04] | -0.03 [-0.05, -0.01] | above -> below | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.63 | 5.06 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.94 | 3.05 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.23 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 164.15 | 175.86 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.01 [-0.01, +0.00] | -0.01 [-0.02, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.01 [-0.01, +0.00] | -0.01 [-0.02, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.02 [+0.01, +0.03] | -0.01 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus flat front at equal HO | +0.15 [-0.04, +0.34] | -0.34 [-0.78, +0.09] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.02 [+0.01, +0.03] | -0.01 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.02 [+0.01, +0.03] | -0.01 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.02 [+0.01, +0.03] | +0.02 [+0.00, +0.03] | above -> above | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.02 [-0.00, +0.03] | -0.03 [-0.06, -0.01] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 2.39 | 5.25 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 1.74 | 3.47 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.33 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 166.26 | 169.95 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.01 [-0.02, -0.00] | -0.00 [-0.02, +0.01] | below -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.01 [-0.02, -0.00] | -0.00 [-0.02, +0.01] | below -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.01 [+0.00, +0.02] | -0.00 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | +0.16 [-0.10, +0.43] | -0.28 [-0.62, +0.06] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.01 [+0.00, +0.02] | -0.00 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.01 [+0.00, +0.02] | -0.00 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.01, +0.02] | +0.03 [+0.02, +0.04] | above -> above | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.01, +0.02] | -0.04 [-0.06, -0.02] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 2.39 | 5.09 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 1.35 | 2.94 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | 0.31 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 174.61 | 177.59 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.01 [-0.02, +0.00] | -0.01 [-0.02, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.01 [-0.02, +0.00] | -0.01 [-0.02, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.01 [+0.00, +0.02] | -0.01 [-0.02, +0.00] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | +0.14 [-0.21, +0.48] | -0.14 [-0.46, +0.18] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.01 [+0.00, +0.02] | -0.01 [-0.02, +0.00] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.01 [+0.00, +0.02] | -0.01 [-0.02, +0.00] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.00, +0.02] | +0.02 [+0.01, +0.02] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.02 [+0.00, +0.03] | -0.03 [-0.05, -0.01] | above -> below | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.64 | 4.99 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 2.01 | 2.81 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.28 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 164.17 | 178.92 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.01 [-0.01, +0.00] | -0.01 [-0.02, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.01 [-0.01, +0.00] | -0.01 [-0.02, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.02 [+0.01, +0.03] | -0.01 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus flat front at equal HO | +0.15 [-0.05, +0.36] | -0.27 [-0.67, +0.13] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.02 [+0.01, +0.03] | -0.01 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.02 [+0.01, +0.03] | -0.01 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.02 [+0.01, +0.03] | +0.01 [+0.01, +0.02] | above -> above | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.01, +0.03] | -0.03 [-0.06, -0.01] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 2.38 | 5.51 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 1.73 | 3.67 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.26 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 164.94 | 170.59 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.01 [-0.03, +0.00] | +0.00 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.01 [-0.03, +0.00] | +0.00 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.01 [+0.00, +0.02] | +0.00 [-0.01, +0.02] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | +0.03 [-0.23, +0.29] | -0.25 [-0.63, +0.12] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.01 [+0.00, +0.02] | +0.00 [-0.01, +0.02] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.01 [+0.00, +0.02] | +0.00 [-0.01, +0.02] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.00, +0.02] | +0.03 [+0.01, +0.05] | above -> above | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.00, +0.02] | -0.03 [-0.05, -0.01] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 2.39 | 5.06 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 1.52 | 2.91 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | 0.22 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 170.51 | 178.52 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.01 [-0.02, -0.00] | -0.01 [-0.02, +0.01] | below -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.01 [-0.02, -0.00] | -0.01 [-0.02, +0.01] | below -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.01 [+0.00, +0.02] | -0.01 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | +0.23 [-0.07, +0.52] | -0.24 [-0.61, +0.13] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.01 [+0.00, +0.02] | -0.01 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.01 [+0.00, +0.02] | -0.01 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.00, +0.02] | +0.01 [+0.01, +0.02] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.00, +0.03] | -0.03 [-0.05, -0.01] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.47 | 5.10 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.66 | 2.90 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.27 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 169.55 | 177.57 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.01 [-0.02, +0.00] | -0.01 [-0.02, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.01 [-0.02, +0.00] | -0.01 [-0.02, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.01 [+0.01, +0.02] | -0.01 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus flat front at equal HO | +0.12 [-0.08, +0.32] | -0.27 [-0.69, +0.16] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.01 [+0.01, +0.02] | -0.01 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.01 [+0.01, +0.02] | -0.01 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.00, +0.02] | +0.01 [+0.00, +0.02] | above -> above | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.00, +0.03] | -0.03 [-0.06, -0.00] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 2.42 | 5.26 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 1.79 | 3.40 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.36 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 166.68 | 171.97 |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.01 [-0.03, +0.00] | -0.00 [-0.02, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.01 [-0.03, +0.00] | -0.00 [-0.02, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.01 [+0.00, +0.02] | -0.00 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | +0.16 [-0.12, +0.44] | -0.25 [-0.75, +0.24] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.01 [+0.00, +0.02] | -0.00 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.01 [+0.00, +0.02] | -0.00 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.02 [+0.01, +0.03] | +0.03 [+0.01, +0.04] | above -> above | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.01, +0.02] | -0.04 [-0.06, -0.01] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_disperse/screen.json | calibration ratio, hotspot Set 2 | 1.57 | 3.39 |  |  |
| dirgnn_umi_meas_load70_disperse/screen.json | calibration ratio, macro-only Set 3 | 2.38 | 5.14 |  |  |
| dirgnn_umi_meas_load70_disperse/screen.json | best flat Hys_eff | 3.00 | 2.00 |  |  |
| dirgnn_umi_meas_load70_disperse/screen.json | best flat problems/run | 2.86 | 5.36 |  |  |
| dirgnn_umi_meas_load70_disperse/screen.json | best flat HO/run | 155.27 | 194.07 |  |  |
| dirgnn_umi_meas_load70_disperse/screen.json | best flat too-late/run | 2.59 | 2.25 |  |  |
| dirgnn_umi_meas_load70_disperse/screen.json | best flat too-early/run | 0.00 | 0.27 |  |  |
| dirgnn_umi_meas_load70_disperse/screen.json | gate (directed - common) | -0.02 [-0.45, +0.41] | +0.62 [-0.97, +2.21] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/screen.json | per-edge headroom | +0.04 [-0.20, +0.28] | +0.84 [+0.18, +1.50] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_gather/asymmetry.json | share > 3 dB | 0.11 | 0.11 |  |  |
| dirgnn_umi_meas_load70_gather/asymmetry.json | mean abs gap dB | 1.43 | 1.44 |  |  |
| dirgnn_umi_meas_load70_gather/asymmetry.json | signed gap dB | -0.93 [-1.17, -0.69] | -0.93 [-1.17, -0.69] | below -> below | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 2.60 | 5.90 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 2.12 | 3.90 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | 0.22 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 145.44 | 153.29 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | +0.00 [-0.00, +0.01] | +0.02 [+0.00, +0.04] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.01] | +0.02 [+0.00, +0.04] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (problem rate) | +0.01 [+0.00, +0.02] | +0.02 [+0.00, +0.04] | above -> above | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus flat front at equal HO | +0.15 [-0.18, +0.47] | +0.18 [-0.21, +0.56] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 2 s) | +0.01 [+0.00, +0.02] | +0.02 [+0.00, +0.04] | above -> above | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 5 s) | +0.01 [+0.00, +0.02] | +0.02 [+0.00, +0.04] | above -> above | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 0.1) | +0.02 [+0.01, +0.03] | +0.05 [+0.02, +0.08] | above -> above | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.01, +0.02] | -0.01 [-0.03, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 2.33 | 5.25 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 1.50 | 3.36 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | 0.26 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 153.93 | 158.93 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.01 [-0.01, +0.00] | +0.00 [-0.02, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.01 [-0.01, +0.00] | +0.00 [-0.02, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.01 [-0.00, +0.01] | +0.00 [-0.02, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | +0.04 [-0.11, +0.18] | +0.03 [-0.47, +0.53] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.01 [-0.00, +0.01] | +0.00 [-0.02, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.01 [-0.00, +0.01] | +0.00 [-0.02, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.01, +0.02] | +0.03 [+0.01, +0.05] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.01, +0.02] | -0.03 [-0.05, -0.00] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.43 | 5.44 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.86 | 3.23 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.24 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 149.03 | 160.74 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.00] | +0.01 [-0.01, +0.03] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.00] | +0.01 [-0.01, +0.03] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.01 [+0.00, +0.01] | +0.01 [-0.01, +0.03] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus flat front at equal HO | +0.07 [-0.07, +0.20] | +0.22 [-0.31, +0.75] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.01 [+0.00, +0.01] | +0.01 [-0.01, +0.03] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.01 [+0.00, +0.01] | +0.01 [-0.01, +0.03] | above -> n.s. | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.00, +0.03] | +0.03 [+0.01, +0.05] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.01, +0.02] | -0.02 [-0.04, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 2.27 | 5.47 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 1.68 | 3.73 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.26 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 151.53 | 153.49 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.01 [-0.02, +0.00] | +0.01 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.01 [-0.02, +0.00] | +0.01 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.00 [-0.01, +0.01] | +0.01 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -0.00 [-0.37, +0.36] | +0.20 [-0.21, +0.62] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.00 [-0.01, +0.01] | +0.01 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.00 [-0.01, +0.01] | +0.01 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.00, +0.02] | +0.04 [+0.03, +0.06] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.01, +0.01] | -0.03 [-0.05, -0.01] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 2.21 | 4.69 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 1.34 | 2.82 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | 0.24 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 157.18 | 161.97 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.01 [-0.01, -0.00] | -0.01 [-0.02, +0.00] | below -> n.s. | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.01 [-0.01, -0.00] | -0.01 [-0.02, +0.00] | below -> n.s. | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | -0.01 [-0.02, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -0.05 [-0.24, +0.14] | -0.42 [-0.73, -0.11] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | -0.01 [-0.02, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | -0.01 [-0.02, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.01, +0.01] | +0.02 [+0.01, +0.02] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.01, +0.02] | -0.04 [-0.06, -0.02] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.28 | 4.78 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.60 | 2.57 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.21 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 152.43 | 166.08 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.01 [-0.01, +0.00] | -0.01 [-0.02, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.01 [-0.01, +0.00] | -0.01 [-0.02, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | -0.01 [-0.02, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus flat front at equal HO | -0.07 [-0.18, +0.05] | -0.32 [-0.67, +0.03] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | -0.01 [-0.02, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | -0.01 [-0.02, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.01, +0.02] | +0.01 [+0.00, +0.02] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.01, +0.01] | -0.03 [-0.05, -0.01] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 2.30 | 5.25 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 1.74 | 3.46 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.31 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 151.35 | 154.68 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.01 [-0.01, +0.00] | +0.00 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.01 [-0.01, +0.00] | +0.00 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | +0.00 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | +0.04 [-0.24, +0.31] | +0.01 [-0.42, +0.44] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | +0.00 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | +0.00 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.00, +0.02] | +0.04 [+0.02, +0.05] | above -> above | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.01, +0.01] | -0.03 [-0.05, -0.02] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 2.03 | 4.98 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 1.10 | 3.01 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | 0.20 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 159.40 | 162.21 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.01 [-0.02, -0.00] | -0.00 [-0.02, +0.01] | below -> n.s. | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.01 [-0.02, -0.00] | -0.00 [-0.02, +0.01] | below -> n.s. | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | -0.00 [-0.01, +0.01] | -0.00 [-0.02, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -0.21 [-0.54, +0.12] | -0.11 [-0.50, +0.28] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | -0.00 [-0.01, +0.01] | -0.00 [-0.02, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | -0.00 [-0.01, +0.01] | -0.00 [-0.02, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | -0.00 [-0.01, +0.00] | +0.02 [+0.01, +0.03] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.01, +0.01] | -0.03 [-0.05, -0.01] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.35 | 5.00 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.82 | 2.94 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.20 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 149.61 | 162.34 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.00] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.00] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.01 [-0.00, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus flat front at equal HO | -0.00 [-0.23, +0.22] | -0.10 [-0.46, +0.27] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.01 [-0.00, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.01 [-0.00, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.00, +0.03] | +0.02 [+0.01, +0.03] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.01, +0.01] | -0.03 [-0.05, -0.01] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 2.28 | 5.32 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 1.70 | 3.62 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.26 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 151.74 | 154.23 |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.01 [-0.01, +0.00] | +0.01 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.01 [-0.01, +0.00] | +0.01 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | +0.01 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | +0.02 [-0.31, +0.35] | +0.01 [-0.41, +0.43] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | +0.01 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | +0.01 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.00, +0.02] | +0.04 [+0.02, +0.06] | above -> above | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.01, +0.01] | -0.03 [-0.05, -0.02] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_gather/screen.json | calibration ratio, hotspot Set 2 | 1.65 | 3.26 |  |  |
| dirgnn_umi_meas_load70_gather/screen.json | calibration ratio, macro-only Set 3 | 2.50 | 4.94 |  |  |
| dirgnn_umi_meas_load70_gather/screen.json | best flat Hys_eff | 3.00 | 2.00 |  |  |
| dirgnn_umi_meas_load70_gather/screen.json | best flat problems/run | 2.53 | 5.11 |  |  |
| dirgnn_umi_meas_load70_gather/screen.json | best flat HO/run | 141.81 | 177.54 |  |  |
| dirgnn_umi_meas_load70_gather/screen.json | best flat too-late/run | 2.32 | 2.07 |  |  |
| dirgnn_umi_meas_load70_gather/screen.json | best flat too-early/run | 0.00 | 0.19 |  |  |
| dirgnn_umi_meas_load70_gather/screen.json | gate (directed - common) | -0.06 [-0.31, +0.19] | +0.20 [-0.25, +0.65] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_gather/screen.json | per-edge headroom | +0.46 [-0.04, +0.96] | +0.98 [+0.42, +1.54] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_hotspot/asymmetry.json | share > 3 dB | 0.13 | 0.13 |  |  |
| dirgnn_umi_meas_load70_hotspot/asymmetry.json | mean abs gap dB | 1.52 | 1.51 |  |  |
| dirgnn_umi_meas_load70_hotspot/asymmetry.json | signed gap dB | -1.12 [-1.38, -0.86] | -1.04 [-1.31, -0.78] | below -> below | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 2.27 | 6.69 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 1.90 | 4.86 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | 0.31 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 155.33 | 157.44 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.00] | +0.04 [+0.00, +0.08] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.00] | +0.04 [+0.00, +0.08] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (problem rate) | +0.00 [-0.01, +0.01] | +0.04 [+0.00, +0.08] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus flat front at equal HO | -0.08 [-0.18, +0.02] | +0.10 [-0.33, +0.53] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 2 s) | +0.00 [-0.01, +0.01] | +0.04 [+0.00, +0.08] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 5 s) | +0.00 [-0.01, +0.01] | +0.04 [+0.00, +0.08] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.00, +0.03] | +0.08 [+0.02, +0.13] | above -> above | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 2) | -0.01 [-0.02, +0.00] | -0.00 [-0.03, +0.03] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 2.27 | 4.85 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 1.40 | 2.71 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | 0.26 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 163.12 | 170.80 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.00 [-0.02, +0.01] | -0.01 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.00 [-0.02, +0.01] | -0.01 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | -0.01 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -0.11 [-0.38, +0.15] | -0.35 [-0.74, +0.04] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | -0.01 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | -0.01 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.01, +0.02] | +0.02 [+0.01, +0.03] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.01, +0.02] | -0.04 [-0.05, -0.02] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.26 | 5.07 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.73 | 2.89 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.24 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 157.09 | 170.01 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.01 [-0.01, +0.00] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.01 [-0.01, +0.00] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.00 [-0.01, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus flat front at equal HO | -0.14 [-0.38, +0.10] | -0.21 [-0.50, +0.08] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.00 [-0.01, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.00 [-0.01, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.00, +0.02] | +0.03 [+0.01, +0.04] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.01 [-0.03, +0.01] | -0.03 [-0.04, -0.02] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 2.28 | 5.08 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 1.54 | 3.00 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.31 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 159.62 | 168.41 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -0.24 [-0.54, +0.05] | -0.30 [-0.72, +0.12] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.01, +0.02] | +0.03 [+0.01, +0.05] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.01, +0.01] | -0.03 [-0.04, -0.02] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 2.13 | 5.00 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 1.50 | 2.93 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | 0.29 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 161.31 | 170.19 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.01 [-0.02, +0.01] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.01 [-0.02, +0.01] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | -0.00 [-0.01, +0.01] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -0.19 [-0.51, +0.12] | -0.25 [-0.64, +0.15] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | -0.00 [-0.01, +0.01] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | -0.00 [-0.01, +0.01] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.01, +0.02] | +0.03 [+0.02, +0.04] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | -0.01 [-0.02, +0.00] | -0.04 [-0.05, -0.02] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.26 | 5.39 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.76 | 3.28 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.31 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 157.34 | 167.96 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.01 [-0.01, +0.00] | +0.01 [-0.00, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.01 [-0.01, +0.00] | +0.01 [-0.00, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.00 [-0.01, +0.01] | +0.01 [-0.00, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus flat front at equal HO | -0.07 [-0.21, +0.08] | +0.01 [-0.33, +0.35] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.00 [-0.01, +0.01] | +0.01 [-0.00, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.00 [-0.01, +0.01] | +0.01 [-0.00, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.00, +0.02] | +0.04 [+0.02, +0.06] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.01 [-0.02, +0.01] | -0.03 [-0.04, -0.02] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 2.33 | 5.33 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 1.38 | 3.50 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.25 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 164.37 | 165.92 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.00 [-0.02, +0.01] | +0.01 [-0.02, +0.03] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.00 [-0.02, +0.01] | +0.01 [-0.02, +0.03] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.00 [-0.01, +0.01] | +0.01 [-0.02, +0.03] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | +0.09 [-0.32, +0.49] | -0.40 [-0.83, +0.04] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.00 [-0.01, +0.01] | +0.01 [-0.02, +0.03] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.00 [-0.01, +0.01] | +0.01 [-0.02, +0.03] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.01, +0.01] | +0.04 [+0.01, +0.07] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.01, +0.02] | -0.03 [-0.05, -0.01] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 2.46 | 4.64 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 1.47 | 2.47 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | 0.22 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 164.08 | 174.08 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | +0.00 [-0.01, +0.01] | -0.01 [-0.02, -0.00] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | +0.00 [-0.01, +0.01] | -0.01 [-0.02, -0.00] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.01 [-0.00, +0.02] | -0.01 [-0.02, -0.00] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | +0.06 [-0.32, +0.44] | -0.48 [-0.83, -0.14] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.01 [-0.00, +0.02] | -0.01 [-0.02, -0.00] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.01 [-0.00, +0.02] | -0.01 [-0.02, -0.00] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.01, +0.02] | +0.01 [+0.01, +0.02] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.01, +0.03] | -0.04 [-0.05, -0.02] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.31 | 4.73 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.63 | 2.41 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.21 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 159.19 | 175.07 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.00] | -0.01 [-0.02, -0.00] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.00] | -0.01 [-0.02, -0.00] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | -0.01 [-0.02, -0.00] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus flat front at equal HO | -0.08 [-0.21, +0.05] | -0.40 [-0.67, -0.12] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | -0.01 [-0.02, -0.00] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | -0.01 [-0.02, -0.00] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.01, +0.02] | +0.01 [+0.01, +0.02] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.02, +0.02] | -0.03 [-0.05, -0.02] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 2.43 | 5.05 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 1.44 | 2.97 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.28 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 164.15 | 168.95 |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.01 [-0.00, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -0.02 [-0.39, +0.36] | -0.36 [-0.62, -0.10] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.01 [-0.00, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.01 [-0.00, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.01, +0.02] | +0.03 [+0.01, +0.05] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.00, +0.02] | -0.03 [-0.04, -0.02] | n.s. -> below | NO |
| dirgnn_umi_meas_load70_hotspot/screen.json | calibration ratio, hotspot Set 2 | 1.65 | 3.47 |  |  |
| dirgnn_umi_meas_load70_hotspot/screen.json | calibration ratio, macro-only Set 3 | 2.49 | 5.25 |  |  |
| dirgnn_umi_meas_load70_hotspot/screen.json | best flat Hys_eff | 3.00 | 2.00 |  |  |
| dirgnn_umi_meas_load70_hotspot/screen.json | best flat problems/run | 2.46 | 5.09 |  |  |
| dirgnn_umi_meas_load70_hotspot/screen.json | best flat HO/run | 151.68 | 190.13 |  |  |
| dirgnn_umi_meas_load70_hotspot/screen.json | best flat too-late/run | 2.28 | 1.83 |  |  |
| dirgnn_umi_meas_load70_hotspot/screen.json | best flat too-early/run | 0.00 | 0.22 |  |  |
| dirgnn_umi_meas_load70_hotspot/screen.json | gate (directed - common) | -0.26 [-0.58, +0.06] | -0.52 [-1.41, +0.37] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/screen.json | per-edge headroom | +0.10 [-0.14, +0.34] | +0.58 [-0.37, +1.53] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/asymmetry.json | share > 3 dB | 0.01 | 0.01 |  |  |
| dirgnn_umi_meas_load70_sinr/asymmetry.json | mean abs gap dB | 0.69 | 0.69 |  |  |
| dirgnn_umi_meas_load70_sinr/asymmetry.json | signed gap dB | -0.24 [-0.36, -0.11] | -0.23 [-0.36, -0.11] | below -> below | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 1.24 | 2.92 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 0.75 | 1.56 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | 0.13 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 146.05 | 149.76 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (problem rate) | -0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 2 s) | -0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 5 s) | -0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 0.1) | -0.00 [-0.01, +0.00] | +0.01 [-0.00, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.00, +0.00] | -0.00 [-0.02, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 1.39 | 2.73 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 0.79 | 1.30 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | 0.07 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 146.52 | 153.28 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | +0.00 [-0.00, +0.01] | -0.01 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.01] | -0.01 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | -0.00 [-0.01, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.00, +0.02] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 1.32 | 2.90 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.82 | 1.48 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.06 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 145.36 | 151.97 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | -0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.00, +0.01] | +0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 1.32 | 3.01 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 0.92 | 2.03 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.13 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 141.23 | 143.40 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.00, +0.00] | +0.02 [+0.01, +0.02] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.01, +0.01] | -0.01 [-0.02, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 1.24 | 2.81 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.78 | 1.50 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.10 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 144.68 | 150.47 |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | -0.00 [-0.01, +0.00] | +0.00 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/screen.json | calibration ratio, hotspot Set 2 | 0.61 | 1.59 |  |  |
| dirgnn_umi_meas_load70_sinr/screen.json | calibration ratio, macro-only Set 3 | 0.92 | 2.41 |  |  |
| dirgnn_umi_meas_load70_sinr/screen.json | best flat Hys_eff | 3.00 | 3.00 |  |  |
| dirgnn_umi_meas_load70_sinr/screen.json | best flat problems/run | 1.27 | 3.00 |  |  |
| dirgnn_umi_meas_load70_sinr/screen.json | best flat HO/run | 144.02 | 141.94 |  |  |
| dirgnn_umi_meas_load70_sinr/screen.json | best flat too-late/run | 0.89 | 2.12 |  |  |
| dirgnn_umi_meas_load70_sinr/screen.json | best flat too-early/run | 0.00 | 0.13 |  |  |
| dirgnn_umi_meas_load70_sinr/screen.json | gate (directed - common) | -0.04 [-0.20, +0.12] | +0.16 [-0.20, +0.52] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/screen.json | per-edge headroom | +0.08 [-0.04, +0.20] | +0.24 [-0.14, +0.62] | n.s. -> n.s. | yes |
