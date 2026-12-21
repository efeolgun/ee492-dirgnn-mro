Old = git tag defs-v1 (da2c926); new = the result files in the working tree, run under defs-v2 (tag 532162f); table written at commit 32b7d9a. Each new file's run commit is in the run register (R82 row) and the backtest progress log.

| result | quantity | old | new | class old -> new | held |
|---|---|---|---|---|---|
| dirgnn_pc/asymmetry.json | share > 3 dB | 0.41 | 0.41 |  |  |
| dirgnn_pc/asymmetry.json | mean abs gap dB | 2.23 | 2.23 |  |  |
| dirgnn_pc/asymmetry.json | signed gap dB | -1.23 [-1.96, -0.51] | -1.23 [-1.96, -0.51] | below -> below | yes |
| dirgnn_pc/direct_search.json | minus common (problems) | -4.38 [-5.86, -2.89] | -6.60 [-8.93, -4.27] | below -> below | yes |
| dirgnn_pc/direct_search.json | minus own front | -3.16 [-5.22, -1.09] | -4.88 [-8.36, -1.40] | below -> below | yes |
| dirgnn_pc/direct_search.json | minus common (ping_pong) | +0.62 [+0.24, +1.01] | +0.95 [+0.24, +1.66] | above -> above | yes |
| dirgnn_pc/direct_search.json | minus common (handovers) | +12.75 [+9.53, +15.97] | +15.87 [+11.42, +20.33] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 18.83 | 20.43 |  |  |
| dirgnn_pc/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 11.92 | 15.28 |  |  |
| dirgnn_pc/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.04 | 0.39 |  |  |
| dirgnn_pc/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 65.88 | 51.79 |  |  |
| dirgnn_pc/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | +0.14 [+0.10, +0.19] | +0.09 [+0.05, +0.14] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | +0.14 [+0.10, +0.19] | +0.09 [+0.05, +0.14] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (problem rate) | +0.19 [+0.16, +0.23] | +0.16 [+0.11, +0.21] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus flat front at equal HO | +1.08 [+0.31, +1.85] | +1.21 [+0.22, +2.20] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 2 s) | +0.19 [+0.16, +0.23] | +0.16 [+0.11, +0.21] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 5 s) | +0.19 [+0.16, +0.23] | +0.16 [+0.11, +0.21] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 0.1) | +0.07 [-0.01, +0.16] | +0.08 [+0.01, +0.16] | n.s. -> above | NO |
| dirgnn_pc/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 2) | +0.33 [+0.26, +0.40] | +0.25 [+0.15, +0.34] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 12.84 | 14.77 |  |  |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 11.22 | 12.94 |  |  |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.01 | 0.61 |  |  |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 54.51 | 52.90 |  |  |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.01 [-0.02, +0.01] | -0.05 [-0.08, -0.01] | n.s. -> below | NO |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.01 [-0.02, +0.01] | -0.05 [-0.08, -0.01] | n.s. -> below | NO |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.04 [+0.02, +0.07] | +0.02 [-0.02, +0.06] | above -> n.s. | NO |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | +0.43 [-0.66, +1.53] | -0.68 [-1.31, -0.05] | n.s. -> below | NO |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.04 [+0.02, +0.07] | +0.02 [-0.02, +0.06] | above -> n.s. | NO |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.04 [+0.02, +0.07] | +0.02 [-0.02, +0.06] | above -> n.s. | NO |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.02 [-0.01, +0.06] | +0.02 [-0.03, +0.06] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.07 [+0.02, +0.11] | +0.03 [-0.00, +0.06] | above -> n.s. | NO |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 13.83 | 16.79 |  |  |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 13.37 | 15.47 |  |  |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.01 | 0.47 |  |  |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 46.14 | 44.86 |  |  |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.02 [-0.03, +0.07] | +0.00 [-0.05, +0.06] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.02 [-0.03, +0.07] | +0.00 [-0.05, +0.06] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.07 [+0.02, +0.12] | +0.07 [+0.01, +0.13] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus flat front at equal HO | -0.12 [-0.47, +0.24] | -0.32 [-0.78, +0.14] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.07 [+0.02, +0.12] | +0.07 [+0.01, +0.13] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.07 [+0.02, +0.12] | +0.07 [+0.01, +0.13] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.07 [+0.02, +0.13] | +0.07 [-0.00, +0.14] | above -> n.s. | NO |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.07 [+0.01, +0.12] | +0.07 [+0.02, +0.13] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 14.11 | 17.84 |  |  |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 13.77 | 17.24 |  |  |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.35 |  |  |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 45.42 | 37.14 |  |  |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | +0.03 [-0.03, +0.08] | +0.03 [-0.04, +0.10] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | +0.03 [-0.03, +0.08] | +0.03 [-0.04, +0.10] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.08 [+0.02, +0.13] | +0.10 [+0.03, +0.17] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -0.34 [-0.86, +0.17] | -0.91 [-2.01, +0.19] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.08 [+0.02, +0.13] | +0.10 [+0.03, +0.17] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.08 [+0.02, +0.13] | +0.10 [+0.03, +0.17] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.08 [+0.02, +0.14] | +0.10 [+0.03, +0.18] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.07 [+0.01, +0.13] | +0.09 [+0.02, +0.16] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 13.25 | 13.82 |  |  |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 11.73 | 12.20 |  |  |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.01 | 0.48 |  |  |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 51.71 | 53.15 |  |  |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | +0.00 [-0.05, +0.06] | -0.07 [-0.12, -0.03] | n.s. -> below | NO |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | +0.00 [-0.05, +0.06] | -0.07 [-0.12, -0.03] | n.s. -> below | NO |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.05 [-0.00, +0.11] | -0.00 [-0.05, +0.05] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | +0.01 [-0.47, +0.49] | -1.47 [-2.94, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.05 [-0.00, +0.11] | -0.00 [-0.05, +0.05] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.05 [-0.00, +0.11] | -0.00 [-0.05, +0.05] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.03 [-0.04, +0.11] | -0.01 [-0.07, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.08 [+0.02, +0.13] | +0.01 [-0.04, +0.06] | above -> n.s. | NO |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 13.60 | 16.52 |  |  |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 13.28 | 15.51 |  |  |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.01 | 0.39 |  |  |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 45.07 | 43.31 |  |  |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.01 [-0.04, +0.07] | -0.00 [-0.06, +0.06] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.01 [-0.04, +0.07] | -0.00 [-0.06, +0.06] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.06 [+0.01, +0.12] | +0.06 [-0.00, +0.13] | above -> n.s. | NO |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus flat front at equal HO | -0.45 [-0.78, -0.13] | -0.81 [-1.72, +0.10] | below -> n.s. | NO |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.06 [+0.01, +0.12] | +0.06 [-0.00, +0.13] | above -> n.s. | NO |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.06 [+0.01, +0.12] | +0.06 [-0.00, +0.13] | above -> n.s. | NO |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.07 [+0.01, +0.13] | +0.06 [-0.01, +0.14] | above -> n.s. | NO |
| dirgnn_pc/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.06 [+0.00, +0.11] | +0.07 [+0.00, +0.13] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 13.15 | 16.14 |  |  |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 12.65 | 13.24 |  |  |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | 0.70 |  |  |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 49.17 | 53.83 |  |  |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | +0.00 [-0.00, +0.00] | -0.01 [-0.06, +0.03] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | -0.01 [-0.06, +0.03] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.05 [+0.04, +0.07] | +0.05 [-0.00, +0.11] | above -> n.s. | NO |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | +0.05 [-0.27, +0.37] | -0.38 [-1.35, +0.60] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.05 [+0.04, +0.07] | +0.05 [-0.00, +0.11] | above -> n.s. | NO |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.05 [+0.04, +0.07] | +0.05 [-0.00, +0.11] | above -> n.s. | NO |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.05 [+0.03, +0.08] | +0.03 [-0.04, +0.10] | above -> n.s. | NO |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.05 [+0.03, +0.07] | +0.09 [+0.03, +0.14] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 13.93 | 17.75 |  |  |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 13.76 | 16.31 |  |  |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.59 |  |  |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 45.33 | 42.25 |  |  |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.02 [-0.03, +0.07] | +0.03 [-0.01, +0.06] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.02 [-0.03, +0.07] | +0.03 [-0.01, +0.06] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.07 [+0.02, +0.12] | +0.10 [+0.05, +0.14] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus flat front at equal HO | +0.00 [+0.00, +0.00] | -0.12 [-0.42, +0.18] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.07 [+0.02, +0.12] | +0.10 [+0.05, +0.14] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.07 [+0.02, +0.12] | +0.10 [+0.05, +0.14] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.08 [+0.03, +0.13] | +0.09 [+0.04, +0.15] | above -> above | yes |
| dirgnn_pc/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.06 [+0.01, +0.12] | +0.10 [+0.05, +0.14] | above -> above | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 13.18 | 15.94 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 9.06 | 11.13 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.01 | 0.40 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 60.89 | 58.50 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | +0.00 [-0.03, +0.03] | -0.02 [-0.07, +0.03] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | +0.00 [-0.03, +0.03] | -0.02 [-0.07, +0.03] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (problem rate) | +0.05 [+0.02, +0.08] | +0.05 [-0.00, +0.10] | above -> n.s. | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus flat front at equal HO | +1.15 [+0.25, +2.06] | +0.64 [-1.44, +2.73] | above -> n.s. | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 2 s) | +0.05 [+0.02, +0.08] | +0.05 [-0.00, +0.10] | above -> n.s. | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 5 s) | +0.05 [+0.02, +0.08] | +0.05 [-0.00, +0.10] | above -> n.s. | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 0.1) | -0.01 [-0.04, +0.01] | -0.02 [-0.05, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 2) | +0.12 [+0.07, +0.18] | +0.13 [+0.04, +0.22] | above -> above | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 9.51 | 10.89 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 7.56 | 9.53 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.01 | 0.30 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 61.37 | 55.57 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.09 [-0.12, -0.06] | -0.15 [-0.17, -0.12] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.09 [-0.12, -0.06] | -0.15 [-0.17, -0.12] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | -0.04 [-0.06, -0.02] | -0.08 [-0.10, -0.05] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -2.57 [-3.42, -1.72] | -4.27 [-5.26, -3.29] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | -0.04 [-0.06, -0.02] | -0.08 [-0.10, -0.05] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | -0.04 [-0.06, -0.02] | -0.08 [-0.10, -0.05] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | -0.06 [-0.09, -0.04] | -0.09 [-0.12, -0.05] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | -0.01 [-0.05, +0.03] | -0.06 [-0.09, -0.04] | n.s. -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 11.48 | 12.40 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 10.74 | 11.11 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.27 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 51.42 | 51.49 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.04 [-0.11, +0.03] | -0.11 [-0.17, -0.05] | n.s. -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.04 [-0.11, +0.03] | -0.11 [-0.17, -0.05] | n.s. -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.01 [-0.06, +0.08] | -0.04 [-0.11, +0.03] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus flat front at equal HO | -1.52 [-2.35, -0.68] | -3.49 [-4.55, -2.43] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.01 [-0.06, +0.08] | -0.04 [-0.11, +0.03] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.01 [-0.06, +0.08] | -0.04 [-0.11, +0.03] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.07, +0.08] | -0.05 [-0.12, +0.03] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.02 [-0.05, +0.08] | -0.03 [-0.09, +0.03] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 9.30 | 11.55 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 8.70 | 10.87 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.02 | 0.27 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 50.52 | 46.15 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.09 [-0.12, -0.07] | -0.13 [-0.15, -0.10] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.09 [-0.12, -0.07] | -0.13 [-0.15, -0.10] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | -0.04 [-0.08, -0.01] | -0.06 [-0.09, -0.03] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -3.51 [-4.59, -2.43] | -4.81 [-5.52, -4.11] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | -0.04 [-0.08, -0.01] | -0.06 [-0.09, -0.03] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | -0.04 [-0.08, -0.01] | -0.06 [-0.09, -0.03] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | -0.05 [-0.08, -0.01] | -0.06 [-0.09, -0.03] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | -0.04 [-0.08, -0.01] | -0.06 [-0.09, -0.04] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 10.99 | 13.59 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 9.16 | 11.95 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.06 | 0.36 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 61.09 | 53.20 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.12 [-0.14, -0.09] | -0.15 [-0.18, -0.11] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.12 [-0.14, -0.09] | -0.15 [-0.18, -0.11] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | -0.06 [-0.07, -0.04] | -0.08 [-0.12, -0.04] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -3.38 [-4.25, -2.50] | -4.75 [-5.72, -3.78] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | -0.06 [-0.07, -0.04] | -0.08 [-0.12, -0.04] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | -0.06 [-0.07, -0.04] | -0.08 [-0.12, -0.04] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | -0.08 [-0.10, -0.06] | -0.09 [-0.13, -0.05] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | -0.03 [-0.05, -0.01] | -0.06 [-0.10, -0.03] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 11.45 | 14.41 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 10.36 | 13.44 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.02 | 0.23 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 53.17 | 44.97 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.11 [-0.13, -0.08] | -0.13 [-0.16, -0.09] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.11 [-0.13, -0.08] | -0.13 [-0.16, -0.09] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | -0.05 [-0.06, -0.03] | -0.06 [-0.09, -0.03] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -3.64 [-4.65, -2.62] | -4.93 [-6.13, -3.72] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | -0.05 [-0.06, -0.03] | -0.06 [-0.09, -0.03] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | -0.05 [-0.06, -0.03] | -0.06 [-0.09, -0.03] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | -0.06 [-0.07, -0.04] | -0.06 [-0.09, -0.03] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | -0.03 [-0.06, -0.01] | -0.05 [-0.09, -0.02] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 11.77 | 14.88 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 10.01 | 13.37 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.02 | 0.32 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 57.43 | 48.74 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.10 [-0.13, -0.07] | -0.11 [-0.16, -0.07] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.10 [-0.13, -0.07] | -0.11 [-0.16, -0.07] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | -0.04 [-0.05, -0.02] | -0.05 [-0.09, -0.01] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -2.72 [-3.47, -1.98] | -3.87 [-5.00, -2.74] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | -0.04 [-0.05, -0.02] | -0.05 [-0.09, -0.01] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | -0.04 [-0.05, -0.02] | -0.05 [-0.09, -0.01] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | -0.06 [-0.07, -0.04] | -0.05 [-0.10, -0.01] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | -0.02 [-0.04, +0.00] | -0.04 [-0.08, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 13.08 | 15.81 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 12.70 | 15.10 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.01 | 0.25 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 44.63 | 40.70 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.07 [-0.09, -0.04] | -0.09 [-0.12, -0.06] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.07 [-0.09, -0.04] | -0.09 [-0.12, -0.06] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | -0.01 [-0.03, +0.02] | -0.02 [-0.05, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -3.98 [-4.81, -3.15] | -4.36 [-5.48, -3.25] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | -0.01 [-0.03, +0.02] | -0.02 [-0.05, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | -0.01 [-0.03, +0.02] | -0.02 [-0.05, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | -0.00 [-0.02, +0.02] | -0.02 [-0.05, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | -0.01 [-0.03, +0.01] | -0.03 [-0.06, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 14.46 | 15.05 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 10.96 | 13.58 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.03 | 0.31 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 63.91 | 48.93 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.03 [-0.07, +0.00] | -0.11 [-0.15, -0.07] | n.s. -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.03 [-0.07, +0.00] | -0.11 [-0.15, -0.07] | n.s. -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.03 [-0.00, +0.06] | -0.04 [-0.08, -0.01] | n.s. -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -0.58 [-1.19, +0.02] | -3.57 [-4.60, -2.53] | n.s. -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.03 [-0.00, +0.06] | -0.04 [-0.08, -0.01] | n.s. -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.03 [-0.00, +0.06] | -0.04 [-0.08, -0.01] | n.s. -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | -0.01 [-0.05, +0.02] | -0.05 [-0.09, -0.01] | n.s. -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.08 [+0.04, +0.12] | -0.03 [-0.07, +0.00] | above -> n.s. | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 14.00 | 16.89 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 13.18 | 16.23 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.01 | 0.20 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 47.24 | 38.74 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.04 [-0.08, -0.00] | -0.06 [-0.10, -0.03] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.04 [-0.08, -0.00] | -0.06 [-0.10, -0.03] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.02 [-0.02, +0.06] | +0.00 [-0.03, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -2.43 [-3.29, -1.56] | -3.60 [-4.87, -2.33] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.02 [-0.02, +0.06] | +0.00 [-0.03, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.02 [-0.02, +0.06] | +0.00 [-0.03, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.03, +0.06] | +0.01 [-0.03, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/nets110-129_undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.02 [-0.02, +0.06] | +0.00 [-0.04, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 10.02 | 11.50 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 8.17 | 9.82 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.04 | 0.44 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 59.40 | 52.68 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.08 [-0.10, -0.06] | -0.13 [-0.16, -0.10] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.08 [-0.10, -0.06] | -0.13 [-0.16, -0.10] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | -0.03 [-0.04, -0.01] | -0.06 [-0.09, -0.03] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -1.87 [-2.53, -1.21] | -3.75 [-4.63, -2.87] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | -0.03 [-0.04, -0.01] | -0.06 [-0.09, -0.03] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | -0.03 [-0.04, -0.01] | -0.06 [-0.09, -0.03] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | -0.05 [-0.06, -0.03] | -0.07 [-0.10, -0.04] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.03, +0.02] | -0.05 [-0.08, -0.02] | n.s. -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 12.43 | 14.60 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 11.04 | 13.68 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.04 | 0.38 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 50.69 | 42.99 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.02 [-0.08, +0.04] | -0.05 [-0.13, +0.02] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.02 [-0.08, +0.04] | -0.05 [-0.13, +0.02] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.03 [-0.03, +0.10] | +0.02 [-0.07, +0.10] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus flat front at equal HO | -1.31 [-2.00, -0.62] | -2.74 [-4.28, -1.19] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.03 [-0.03, +0.10] | +0.02 [-0.07, +0.10] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.03 [-0.03, +0.10] | +0.02 [-0.07, +0.10] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.02 [-0.05, +0.10] | +0.02 [-0.07, +0.11] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.05 [-0.01, +0.10] | +0.01 [-0.07, +0.09] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 11.06 | 13.62 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 10.58 | 12.80 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.02 | 0.27 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 44.49 | 41.29 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.05 [-0.08, -0.02] | -0.08 [-0.11, -0.04] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.05 [-0.08, -0.02] | -0.08 [-0.11, -0.04] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | -0.00 [-0.04, +0.04] | -0.01 [-0.05, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -3.27 [-3.95, -2.59] | -4.19 [-4.98, -3.41] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | -0.00 [-0.04, +0.04] | -0.01 [-0.05, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | -0.00 [-0.04, +0.04] | -0.01 [-0.05, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.04, +0.04] | -0.01 [-0.06, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.04, +0.04] | -0.01 [-0.05, +0.03] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 12.32 | 11.21 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 8.47 | 9.40 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.03 | 0.37 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 67.44 | 56.21 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.02 [-0.05, +0.01] | -0.14 [-0.16, -0.11] | n.s. -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.02 [-0.05, +0.01] | -0.14 [-0.16, -0.11] | n.s. -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.03 [-0.01, +0.08] | -0.07 [-0.10, -0.04] | n.s. -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -0.34 [-1.76, +1.07] | -3.57 [-4.72, -2.42] | n.s. -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.03 [-0.01, +0.08] | -0.07 [-0.10, -0.04] | n.s. -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.03 [-0.01, +0.08] | -0.07 [-0.10, -0.04] | n.s. -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | -0.03 [-0.06, +0.00] | -0.08 [-0.11, -0.05] | n.s. -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.10 [+0.02, +0.17] | -0.05 [-0.08, -0.02] | above -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 13.94 | 15.15 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 12.87 | 14.05 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.01 | 0.31 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 48.74 | 43.68 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.02 [-0.03, +0.07] | -0.04 [-0.11, +0.03] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.02 [-0.03, +0.07] | -0.04 [-0.11, +0.03] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.07 [+0.02, +0.13] | +0.03 [-0.05, +0.11] | above -> n.s. | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus flat front at equal HO | +0.06 [-0.40, +0.52] | -2.20 [-3.67, -0.72] | n.s. -> below | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.07 [+0.02, +0.13] | +0.03 [-0.05, +0.11] | above -> n.s. | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.07 [+0.02, +0.13] | +0.03 [-0.05, +0.11] | above -> n.s. | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.06 [+0.00, +0.12] | +0.03 [-0.06, +0.12] | above -> n.s. | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.08 [+0.02, +0.14] | +0.03 [-0.04, +0.11] | above -> n.s. | NO |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 11.83 | 14.33 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 10.34 | 13.87 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.02 | 0.17 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 50.08 | 40.65 |  |  |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.03 [-0.06, -0.00] | -0.06 [-0.09, -0.03] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.03 [-0.06, -0.00] | -0.06 [-0.09, -0.03] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.02 [-0.01, +0.05] | +0.01 [-0.03, +0.05] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -1.66 [-2.61, -0.70] | -3.62 [-4.38, -2.86] | below -> below | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.02 [-0.01, +0.05] | +0.01 [-0.03, +0.05] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.02 [-0.01, +0.05] | +0.01 [-0.03, +0.05] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.04, +0.05] | +0.01 [-0.03, +0.06] | n.s. -> n.s. | yes |
| dirgnn_pc/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.03 [+0.00, +0.06] | +0.01 [-0.03, +0.04] | above -> n.s. | NO |
| dirgnn_pc/per_cell_column.json | minus common (problems) | -3.78 [-5.47, -2.09] | -4.00 [-5.49, -2.51] | below -> below | yes |
| dirgnn_pc/per_cell_column.json | minus own front | -2.98 [-4.68, -1.27] | -2.25 [-3.60, -0.90] | below -> below | yes |
| dirgnn_pc/per_cell_column.json | minus common (ping_pong) | +0.42 [+0.06, +0.78] | +0.32 [-1.48, +2.12] | above -> n.s. | NO |
| dirgnn_pc/per_cell_column.json | minus common (handovers) | +9.10 [+4.38, +13.82] | +9.34 [-0.28, +18.96] | above -> n.s. | NO |
| dirgnn_pc/per_cell_row.json | minus common (problems) | +0.64 [-1.53, +2.81] | -0.30 [-3.02, +2.42] | n.s. -> n.s. | yes |
| dirgnn_pc/per_cell_row.json | minus own front | +1.48 [-0.58, +3.54] | +1.08 [-1.57, +3.72] | n.s. -> n.s. | yes |
| dirgnn_pc/per_cell_row.json | minus common (ping_pong) | +0.70 [+0.27, +1.13] | +0.08 [-1.30, +1.46] | above -> n.s. | NO |
| dirgnn_pc/per_cell_row.json | minus common (handovers) | +8.00 [+4.40, +11.60] | +4.76 [-4.49, +14.01] | above -> n.s. | NO |
| dirgnn_pc/screen.json | calibration ratio, hotspot Set 2 | 4.11 | 4.73 |  |  |
| dirgnn_pc/screen.json | calibration ratio, macro-only Set 3 | 6.22 | 7.17 |  |  |
| dirgnn_pc/screen.json | best flat Hys_eff | 1.00 | 1.00 |  |  |
| dirgnn_pc/screen.json | best flat problems/run | 13.09 | 16.69 |  |  |
| dirgnn_pc/screen.json | best flat HO/run | 47.91 | 44.03 |  |  |
| dirgnn_pc/screen.json | best flat too-late/run | 12.91 | 15.66 |  |  |
| dirgnn_pc/screen.json | best flat too-early/run | 0.00 | 0.67 |  |  |
| dirgnn_pc/screen.json | gate (directed - common) | -2.48 [-4.44, -0.52] | -3.80 [-5.57, -2.03] | below -> below | yes |
| dirgnn_pc/screen.json | per-edge headroom | -0.98 [-1.82, -0.14] | -2.82 [-4.18, -1.46] | below -> below | yes |
| dirgnn_umi_meas/asymmetry.json | share > 3 dB | 0.00 | 0.00 |  |  |
| dirgnn_umi_meas/asymmetry.json | mean abs gap dB | 0.60 | 0.60 |  |  |
| dirgnn_umi_meas/asymmetry.json | signed gap dB | -0.03 [-0.13, +0.07] | -0.03 [-0.13, +0.07] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/direct_search.json | minus common (problems) | +1.30 [+0.76, +1.84] | +1.35 [+0.60, +2.10] | above -> above | yes |
| dirgnn_umi_meas/direct_search.json | minus own front | +0.88 [+0.45, +1.32] | +0.99 [+0.21, +1.77] | above -> above | yes |
| dirgnn_umi_meas/direct_search.json | minus common (ping_pong) | +0.95 [+0.29, +1.61] | +1.35 [+0.67, +2.03] | above -> above | yes |
| dirgnn_umi_meas/direct_search.json | minus common (handovers) | +1.95 [-0.75, +4.65] | +3.97 [+1.01, +6.94] | n.s. -> above | NO |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 7.03 | 14.68 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 6.83 | 13.10 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | 0.43 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 133.70 | 124.53 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | +0.05 [+0.04, +0.07] | +0.13 [+0.11, +0.16] | above -> above | yes |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | +0.05 [+0.04, +0.07] | +0.13 [+0.11, +0.16] | above -> above | yes |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (problem rate) | pending | +0.13 [+0.11, +0.16] | None -> above |  |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 2 s) | pending | +0.13 [+0.11, +0.16] | None -> above |  |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 5 s) | pending | +0.13 [+0.11, +0.16] | None -> above |  |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.18 [+0.15, +0.21] | None -> above |  |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.08 [+0.06, +0.10] | None -> above |  |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 5.03 | 9.37 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 2.94 | 5.51 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.50 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 169.21 | 168.04 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [-0.01, +0.02] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.01, +0.02] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.00 [-0.01, +0.02] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus flat front at equal HO | pending | +0.00 [-0.01, +0.02] | None -> n.s. |  |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.00 [-0.01, +0.02] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.00 [-0.01, +0.02] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.01, +0.03] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.01, +0.00] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 4.80 | 9.84 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 3.12 | 6.28 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.56 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 163.60 | 163.01 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.01] | +0.01 [+0.01, +0.02] | n.s. -> above | NO |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.01] | +0.01 [+0.01, +0.02] | n.s. -> above | NO |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | -0.00 [-0.01, +0.01] | +0.01 [+0.01, +0.02] | n.s. -> above | NO |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | pending | +0.17 [-0.05, +0.38] | None -> n.s. |  |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | -0.00 [-0.01, +0.01] | +0.01 [+0.01, +0.02] | n.s. -> above | NO |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | -0.00 [-0.01, +0.01] | +0.01 [+0.01, +0.02] | n.s. -> above | NO |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.01, +0.02] | +0.02 [+0.01, +0.03] | above -> above | yes |
| dirgnn_umi_meas/graph_full/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | -0.02 [-0.03, -0.00] | +0.00 [-0.00, +0.01] | below -> n.s. | NO |
| dirgnn_umi_meas/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 5.00 | 9.36 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 2.95 | 5.48 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.49 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 167.85 | 168.34 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [-0.01, +0.02] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.01, +0.02] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.00 [-0.01, +0.02] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus flat front at equal HO | pending | +0.01 [-0.01, +0.03] | None -> n.s. |  |
| dirgnn_umi_meas/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.00 [-0.01, +0.02] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.00 [-0.01, +0.02] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.01, +0.03] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.01, +0.01] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 4.99 | 9.35 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 2.91 | 5.46 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.49 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 169.01 | 168.39 |  |  |
| dirgnn_umi_meas/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [-0.01, +0.02] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.01, +0.02] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.00 [-0.01, +0.02] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus flat front at equal HO | pending | +0.00 [+0.00, +0.00] | None -> n.s. |  |
| dirgnn_umi_meas/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.00 [-0.01, +0.02] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.00 [-0.01, +0.02] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.01, +0.03] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.01, +0.01] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 7.03 | 14.68 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 6.83 | 13.10 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | 0.43 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 133.70 | 124.53 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | +0.05 [+0.04, +0.07] | +0.13 [+0.11, +0.16] | above -> above | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | +0.05 [+0.04, +0.07] | +0.13 [+0.11, +0.16] | above -> above | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (problem rate) | +0.05 [+0.04, +0.07] | +0.13 [+0.11, +0.16] | above -> above | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus flat front at equal HO | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 2 s) | +0.05 [+0.04, +0.07] | +0.13 [+0.11, +0.16] | above -> above | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 5 s) | +0.05 [+0.04, +0.07] | +0.13 [+0.11, +0.16] | above -> above | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 0.1) | +0.10 [+0.08, +0.12] | +0.18 [+0.15, +0.21] | above -> above | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.02, +0.02] | +0.08 [+0.06, +0.10] | n.s. -> above | NO |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 4.84 | 9.34 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 2.58 | 5.46 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | 0.49 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 172.18 | 168.32 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.01] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.01] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | -0.00 [-0.01, +0.01] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -0.08 [-0.30, +0.14] | -0.01 [-0.04, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | -0.00 [-0.01, +0.01] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | -0.00 [-0.01, +0.01] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.01, +0.01] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.02, +0.01] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 5.13 | 9.30 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 2.90 | 5.44 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.49 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 170.11 | 168.50 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.01 [-0.01, +0.02] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.01 [-0.01, +0.02] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.01 [-0.01, +0.02] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus flat front at equal HO | +0.00 [-0.17, +0.17] | -0.07 [-0.18, +0.05] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.01 [-0.01, +0.02] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.01 [-0.01, +0.02] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.01, +0.03] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.01, +0.02] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 4.76 | 9.75 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 3.02 | 6.26 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.57 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 164.94 | 162.64 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.01] | +0.01 [-0.00, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.01] | +0.01 [-0.00, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | -0.00 [-0.01, +0.01] | +0.01 [-0.00, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -0.11 [-0.42, +0.20] | +0.06 [-0.36, +0.48] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | -0.00 [-0.01, +0.01] | +0.01 [-0.00, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | -0.00 [-0.01, +0.01] | +0.01 [-0.00, +0.02] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.00, +0.02] | +0.02 [+0.01, +0.03] | above -> above | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | -0.02 [-0.04, -0.00] | -0.00 [-0.02, +0.02] | below -> n.s. | NO |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 4.80 | 9.37 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 2.62 | 5.50 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | 0.50 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 170.04 | 167.90 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -0.06 [-0.25, +0.12] | -0.01 [-0.12, +0.09] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | -0.01 [-0.02, +0.00] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 4.90 | 9.35 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 2.88 | 5.49 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.50 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 167.97 | 167.74 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [-0.01, +0.01] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.01, +0.01] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.00 [-0.01, +0.01] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus flat front at equal HO | -0.15 [-0.30, +0.01] | -0.04 [-0.15, +0.07] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.00 [-0.01, +0.01] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.00 [-0.01, +0.01] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.01, +0.03] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.01 [-0.02, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 4.82 | 9.58 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 2.98 | 5.97 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.56 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 166.62 | 163.69 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.01] | +0.01 [-0.00, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.01] | +0.01 [-0.00, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | -0.00 [-0.01, +0.01] | +0.01 [-0.00, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -0.04 [-0.28, +0.20] | -0.02 [-0.36, +0.31] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | -0.00 [-0.01, +0.01] | +0.01 [-0.00, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | -0.00 [-0.01, +0.01] | +0.01 [-0.00, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.00, +0.02] | +0.01 [+0.01, +0.02] | above -> above | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | -0.01 [-0.03, +0.00] | -0.00 [-0.02, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 4.89 | 9.37 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 2.58 | 5.49 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | 0.51 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 171.12 | 168.24 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -0.06 [-0.26, +0.14] | +0.01 [-0.01, +0.03] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.01, +0.01] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.01, +0.01] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 5.00 | 9.37 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 2.93 | 5.49 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.51 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 168.57 | 168.24 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [-0.01, +0.02] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.01, +0.02] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.00 [-0.01, +0.02] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus flat front at equal HO | -0.04 [-0.22, +0.13] | +0.01 [-0.01, +0.03] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.00 [-0.01, +0.02] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.00 [-0.01, +0.02] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.01, +0.03] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.01, +0.00] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 4.80 | 9.69 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 3.02 | 6.11 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.56 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 165.42 | 163.62 |  |  |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.01] | +0.01 [+0.00, +0.01] | n.s. -> above | NO |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.01] | +0.01 [+0.00, +0.01] | n.s. -> above | NO |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | -0.00 [-0.01, +0.01] | +0.01 [+0.00, +0.01] | n.s. -> above | NO |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -0.05 [-0.35, +0.25] | +0.03 [-0.15, +0.20] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | -0.00 [-0.01, +0.01] | +0.01 [+0.00, +0.01] | n.s. -> above | NO |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | -0.00 [-0.01, +0.01] | +0.01 [+0.00, +0.01] | n.s. -> above | NO |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.01, +0.02] | +0.02 [+0.01, +0.03] | above -> above | yes |
| dirgnn_umi_meas/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | -0.02 [-0.04, +0.00] | +0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/per_cell_column.json | minus common (problems) | +0.10 [-0.39, +0.59] | +0.64 [-0.08, +1.36] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/per_cell_column.json | minus own front | +0.04 [-0.42, +0.50] | +0.28 [-0.36, +0.91] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/per_cell_column.json | minus common (ping_pong) | -0.58 [-0.93, -0.23] | -0.18 [-0.63, +0.27] | below -> n.s. | NO |
| dirgnn_umi_meas/per_cell_column.json | minus common (handovers) | -7.44 [-11.15, -3.73] | -4.30 [-7.84, -0.76] | below -> below | yes |
| dirgnn_umi_meas/per_cell_row.json | minus common (problems) | +0.14 [-0.24, +0.52] | +0.74 [+0.23, +1.25] | n.s. -> above | NO |
| dirgnn_umi_meas/per_cell_row.json | minus own front | +0.16 [-0.05, +0.37] | +0.32 [+0.08, +0.56] | n.s. -> above | NO |
| dirgnn_umi_meas/per_cell_row.json | minus common (ping_pong) | -0.68 [-1.06, -0.30] | -0.32 [-0.72, +0.08] | below -> n.s. | NO |
| dirgnn_umi_meas/per_cell_row.json | minus common (handovers) | -10.80 [-13.76, -7.84] | -5.90 [-10.17, -1.63] | below -> below | yes |
| dirgnn_umi_meas/screen.json | calibration ratio, hotspot Set 2 | 3.59 | 6.17 |  |  |
| dirgnn_umi_meas/screen.json | calibration ratio, macro-only Set 3 | 5.43 | 9.35 |  |  |
| dirgnn_umi_meas/screen.json | best flat Hys_eff | 2.00 | 2.00 |  |  |
| dirgnn_umi_meas/screen.json | best flat problems/run | 4.86 | 9.35 |  |  |
| dirgnn_umi_meas/screen.json | best flat HO/run | 174.29 | 168.39 |  |  |
| dirgnn_umi_meas/screen.json | best flat too-late/run | 2.49 | 5.46 |  |  |
| dirgnn_umi_meas/screen.json | best flat too-early/run | 0.00 | 0.49 |  |  |
| dirgnn_umi_meas/screen.json | gate (directed - common) | +0.34 [-0.20, +0.88] | +0.20 [-0.25, +0.65] | n.s. -> n.s. | yes |
| dirgnn_umi_meas/screen.json | per-edge headroom | +1.22 [+0.81, +1.63] | +1.70 [+0.87, +2.53] | above -> above | yes |
