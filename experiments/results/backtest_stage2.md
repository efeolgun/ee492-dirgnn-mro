Old = git tag defs-v1 (da2c926); new = the result files in the working tree, run under defs-v2 (tag 532162f); table written at commit 603bc72. Each new file's run commit is in the run register (R82 row) and the backtest progress log.

| result | quantity | old | new | class old -> new | held |
|---|---|---|---|---|---|
| dirgnn_pc3/asymmetry.json | share > 3 dB | 0.00 | 0.00 |  |  |
| dirgnn_pc3/asymmetry.json | mean abs gap dB | 1.17 | 1.17 |  |  |
| dirgnn_pc3/asymmetry.json | signed gap dB | -0.40 [-0.78, -0.02] | -0.40 [-0.78, -0.02] | below -> below | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 3.42 | 4.51 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 1.68 | 1.50 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | 0.04 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 58.21 | 65.22 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | +0.07 [+0.05, +0.10] | +0.09 [+0.06, +0.12] | above -> above | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | +0.07 [+0.05, +0.10] | +0.09 [+0.06, +0.12] | above -> above | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (problem rate) | +0.07 [+0.05, +0.10] | +0.09 [+0.06, +0.12] | above -> above | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus flat front at equal HO | +2.21 [+1.23, +3.20] | +3.04 [+2.27, +3.81] | above -> above | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 2 s) | +0.07 [+0.05, +0.10] | +0.09 [+0.06, +0.12] | above -> above | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 5 s) | +0.07 [+0.05, +0.10] | +0.09 [+0.06, +0.12] | above -> above | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 0.1) | +0.03 [+0.02, +0.05] | +0.03 [+0.02, +0.05] | above -> above | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 2) | +0.11 [+0.06, +0.17] | +0.15 [+0.09, +0.21] | above -> above | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 0.56 | 0.86 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 0.42 | 0.64 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | 0.04 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 58.08 | 58.83 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -0.05 [-0.15, +0.05] | -0.08 [-0.19, +0.03] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | -0.00 [-0.01, -0.00] | +0.00 [-0.00, +0.01] | below -> n.s. | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.00, +0.01] | -0.01 [-0.02, -0.00] | n.s. -> below | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 0.59 | 0.92 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.59 | 0.85 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.05 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 56.93 | 56.46 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.00] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [+0.00, +0.00] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.00 [+0.00, +0.00] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus flat front at equal HO | -0.02 [-0.04, -0.01] | -0.04 [-0.07, -0.01] | below -> below | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.00 [+0.00, +0.00] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.00 [+0.00, +0.00] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [+0.00, +0.00] | +0.01 [+0.00, +0.02] | n.s. -> above | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [+0.00, +0.00] | -0.01 [-0.03, -0.00] | n.s. -> below | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 0.88 | 1.32 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 0.86 | 1.14 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.08 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 51.65 | 53.96 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | +0.01 [-0.00, +0.02] | +0.01 [+0.00, +0.02] | n.s. -> above | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | +0.01 [-0.00, +0.02] | +0.01 [+0.00, +0.02] | n.s. -> above | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.01 [-0.00, +0.02] | +0.01 [-0.00, +0.02] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -0.01 [-0.22, +0.19] | +0.17 [-0.08, +0.43] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.01 [-0.00, +0.02] | +0.01 [-0.00, +0.02] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.01 [-0.00, +0.02] | +0.01 [-0.00, +0.02] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.00, +0.02] | +0.02 [+0.01, +0.02] | n.s. -> above | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.00, +0.02] | -0.00 [-0.02, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 0.64 | 0.78 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 0.53 | 0.64 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | 0.03 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 57.00 | 56.10 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | +0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.00] | -0.01 [-0.01, -0.00] | n.s. -> below | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | +0.01 [-0.05, +0.08] | -0.26 [-0.53, +0.02] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.00] | -0.01 [-0.01, -0.00] | n.s. -> below | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.00] | -0.01 [-0.01, -0.00] | n.s. -> below | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | -0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [+0.00, +0.01] | -0.02 [-0.03, -0.01] | above -> below | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 0.69 | 0.98 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.59 | 0.90 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.04 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 57.25 | 55.16 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [-0.00, +0.01] | +0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.01] | +0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus flat front at equal HO | +0.06 [-0.07, +0.20] | -0.12 [-0.34, +0.11] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.00, +0.00] | +0.01 [+0.00, +0.02] | n.s. -> above | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.00, +0.01] | -0.01 [-0.02, -0.00] | n.s. -> below | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 0.77 | 1.27 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 0.71 | 1.16 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.04 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 51.92 | 51.59 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | +0.00 [-0.00, +0.01] | +0.01 [+0.00, +0.01] | n.s. -> above | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.01] | +0.01 [+0.00, +0.01] | n.s. -> above | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | +0.01 [-0.00, +0.02] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -0.04 [-0.22, +0.13] | +0.04 [-0.18, +0.26] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | +0.01 [-0.00, +0.02] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | +0.01 [-0.00, +0.02] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.00, +0.01] | +0.02 [+0.01, +0.02] | n.s. -> above | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [+0.00, +0.01] | -0.00 [-0.02, +0.01] | above -> n.s. | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 0.56 | 0.83 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 0.55 | 0.67 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | 0.05 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 57.89 | 59.25 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -0.03 [-0.10, +0.04] | -0.08 [-0.26, +0.10] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | -0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.00, +0.00] | -0.01 [-0.03, -0.00] | n.s. -> below | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 0.59 | 0.92 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.59 | 0.85 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.05 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 57.43 | 56.97 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.00 [+0.00, +0.00] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus flat front at equal HO | +0.00 [+0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.00 [+0.00, +0.00] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.00 [+0.00, +0.00] | -0.00 [-0.01, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [+0.00, +0.00] | +0.01 [+0.00, +0.01] | n.s. -> above | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [+0.00, +0.00] | -0.01 [-0.03, -0.00] | n.s. -> below | NO |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 0.96 | 1.50 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 0.93 | 1.41 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.04 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 53.82 | 54.18 |  |  |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | +0.01 [+0.00, +0.01] | +0.01 [+0.01, +0.02] | above -> above | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | +0.01 [+0.00, +0.01] | +0.01 [+0.01, +0.02] | above -> above | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.01 [+0.00, +0.01] | +0.01 [+0.00, +0.02] | above -> above | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | +0.21 [+0.07, +0.35] | +0.32 [+0.10, +0.53] | above -> above | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.01 [+0.00, +0.01] | +0.01 [+0.00, +0.02] | above -> above | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.01 [+0.00, +0.01] | +0.01 [+0.00, +0.02] | above -> above | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.00, +0.01] | +0.02 [+0.01, +0.03] | above -> above | yes |
| dirgnn_pc3/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [+0.01, +0.01] | +0.00 [-0.01, +0.02] | above -> n.s. | NO |
| dirgnn_pc3/screen.json | calibration ratio, hotspot Set 2 | 3.30 | 4.41 |  |  |
| dirgnn_pc3/screen.json | calibration ratio, macro-only Set 3 | 5.00 | 6.69 |  |  |
| dirgnn_pc3/screen.json | best flat Hys_eff | 1.00 | 1.00 |  |  |
| dirgnn_pc3/screen.json | best flat problems/run | 0.59 | 0.92 |  |  |
| dirgnn_pc3/screen.json | best flat HO/run | 57.43 | 57.03 |  |  |
| dirgnn_pc3/screen.json | best flat too-late/run | 0.59 | 0.85 |  |  |
| dirgnn_pc3/screen.json | best flat too-early/run | 0.00 | 0.05 |  |  |
| dirgnn_pc3/screen.json | gate (directed - common) | +0.12 [-0.06, +0.30] | +0.00 [-0.31, +0.31] | n.s. -> n.s. | yes |
| dirgnn_pc3/screen.json | per-edge headroom | +0.28 [+0.05, +0.51] | +0.28 [+0.02, +0.54] | above -> above | yes |
| dirgnn_pc_load70/asymmetry.json | share > 3 dB | 0.41 | 0.41 |  |  |
| dirgnn_pc_load70/asymmetry.json | mean abs gap dB | 2.75 | 2.75 |  |  |
| dirgnn_pc_load70/asymmetry.json | signed gap dB | -1.99 [-2.79, -1.20] | -1.99 [-2.79, -1.20] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 9.43 | 10.44 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 6.81 | 8.30 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.03 | 0.16 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 54.36 | 51.41 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | +0.02 [-0.02, +0.05] | -0.03 [-0.08, +0.02] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | +0.02 [-0.02, +0.05] | -0.03 [-0.08, +0.02] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (problem rate) | +0.05 [+0.02, +0.08] | +0.02 [-0.02, +0.07] | above -> n.s. | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus flat front at equal HO | +0.22 [-1.65, +2.09] | -1.16 [-2.97, +0.66] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 2 s) | +0.05 [+0.02, +0.08] | +0.02 [-0.02, +0.07] | above -> n.s. | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 5 s) | +0.05 [+0.02, +0.08] | +0.02 [-0.02, +0.07] | above -> n.s. | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 0.1) | +0.02 [-0.01, +0.04] | -0.00 [-0.05, +0.05] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 2) | +0.09 [+0.04, +0.14] | +0.05 [-0.00, +0.11] | above -> n.s. | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 5.66 | 7.20 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 4.77 | 6.03 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.04 | 0.31 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 57.46 | 56.68 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.08 [-0.11, -0.05] | -0.11 [-0.14, -0.09] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.08 [-0.11, -0.05] | -0.11 [-0.14, -0.09] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | -0.04 [-0.07, -0.01] | -0.06 [-0.08, -0.03] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -2.63 [-3.66, -1.61] | -3.53 [-4.47, -2.60] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | -0.04 [-0.07, -0.01] | -0.06 [-0.08, -0.03] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | -0.04 [-0.07, -0.01] | -0.06 [-0.08, -0.03] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | -0.04 [-0.08, -0.01] | -0.06 [-0.10, -0.03] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | -0.04 [-0.07, -0.01] | -0.05 [-0.07, -0.03] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 6.80 | 7.96 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 5.92 | 6.62 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.04 | 0.28 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 54.29 | 55.08 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.05 [-0.11, +0.01] | -0.09 [-0.15, -0.03] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.05 [-0.11, +0.01] | -0.09 [-0.15, -0.03] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | -0.01 [-0.08, +0.05] | -0.04 [-0.09, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus flat front at equal HO | -2.19 [-3.39, -0.98] | -3.14 [-4.39, -1.89] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | -0.01 [-0.08, +0.05] | -0.04 [-0.09, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | -0.01 [-0.08, +0.05] | -0.04 [-0.09, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | -0.02 [-0.08, +0.05] | -0.05 [-0.11, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.01 [-0.07, +0.05] | -0.03 [-0.07, +0.02] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 6.15 | 7.50 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 5.84 | 7.06 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.16 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 48.73 | 47.20 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.06 [-0.09, -0.04] | -0.10 [-0.14, -0.07] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.06 [-0.09, -0.04] | -0.10 [-0.14, -0.07] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | -0.03 [-0.06, -0.00] | -0.05 [-0.08, -0.02] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -3.30 [-4.17, -2.42] | -4.53 [-5.40, -3.66] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | -0.03 [-0.06, -0.00] | -0.05 [-0.08, -0.02] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | -0.03 [-0.06, -0.00] | -0.05 [-0.08, -0.02] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | -0.02 [-0.06, +0.01] | -0.04 [-0.08, -0.01] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | -0.03 [-0.06, -0.01] | -0.06 [-0.09, -0.02] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 5.93 | 7.34 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 5.04 | 6.45 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.03 | 0.23 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 54.05 | 50.46 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.07 [-0.10, -0.05] | -0.11 [-0.14, -0.08] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.07 [-0.10, -0.05] | -0.11 [-0.14, -0.08] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | -0.03 [-0.06, -0.01] | -0.05 [-0.08, -0.02] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -3.06 [-3.80, -2.32] | -4.19 [-4.99, -3.40] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | -0.03 [-0.06, -0.01] | -0.05 [-0.08, -0.02] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | -0.03 [-0.06, -0.01] | -0.05 [-0.08, -0.02] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | -0.04 [-0.07, -0.01] | -0.06 [-0.10, -0.02] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | -0.03 [-0.05, -0.01] | -0.05 [-0.07, -0.03] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 6.02 | 8.77 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 5.81 | 8.39 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.16 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 45.47 | 41.63 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.07 [-0.11, -0.03] | -0.07 [-0.13, -0.01] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.07 [-0.11, -0.03] | -0.07 [-0.13, -0.01] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | -0.03 [-0.07, +0.01] | -0.02 [-0.07, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -4.45 [-5.46, -3.44] | -4.51 [-6.00, -3.02] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | -0.03 [-0.07, +0.01] | -0.02 [-0.07, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | -0.03 [-0.07, +0.01] | -0.02 [-0.07, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | -0.03 [-0.07, +0.01] | -0.01 [-0.07, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | -0.04 [-0.08, +0.00] | -0.02 [-0.08, +0.03] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 6.08 | 8.06 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 5.08 | 6.96 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.01 | 0.22 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 54.93 | 51.10 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.10 [-0.13, -0.08] | -0.14 [-0.16, -0.11] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.10 [-0.13, -0.08] | -0.14 [-0.16, -0.11] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | -0.05 [-0.07, -0.04] | -0.07 [-0.09, -0.05] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -4.09 [-5.16, -3.01] | -5.21 [-6.30, -4.13] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | -0.05 [-0.07, -0.04] | -0.07 [-0.09, -0.05] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | -0.05 [-0.07, -0.04] | -0.07 [-0.09, -0.05] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | -0.06 [-0.08, -0.04] | -0.08 [-0.10, -0.06] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | -0.05 [-0.07, -0.02] | -0.07 [-0.09, -0.04] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 7.78 | 9.81 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 7.29 | 9.32 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.01 | 0.17 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 45.41 | 42.00 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.06 [-0.09, -0.03] | -0.09 [-0.13, -0.06] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.06 [-0.09, -0.03] | -0.09 [-0.13, -0.06] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | -0.01 [-0.03, +0.01] | -0.03 [-0.06, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -4.26 [-5.38, -3.15] | -4.97 [-6.21, -3.74] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | -0.01 [-0.03, +0.01] | -0.03 [-0.06, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | -0.01 [-0.03, +0.01] | -0.03 [-0.06, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | -0.01 [-0.03, +0.01] | -0.02 [-0.05, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | -0.01 [-0.04, +0.01] | -0.03 [-0.06, -0.01] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 7.28 | 8.49 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 6.36 | 7.29 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.01 | 0.28 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 54.53 | 50.50 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.07 [-0.11, -0.04] | -0.13 [-0.15, -0.10] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.07 [-0.11, -0.04] | -0.13 [-0.15, -0.10] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | -0.02 [-0.05, +0.00] | -0.06 [-0.08, -0.04] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -2.92 [-3.81, -2.04] | -4.83 [-5.76, -3.90] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | -0.02 [-0.05, +0.00] | -0.06 [-0.08, -0.04] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | -0.02 [-0.05, +0.00] | -0.06 [-0.08, -0.04] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | -0.03 [-0.06, -0.00] | -0.06 [-0.09, -0.04] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | -0.02 [-0.05, +0.01] | -0.06 [-0.08, -0.04] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 9.07 | 10.24 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 8.86 | 9.71 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.17 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 42.30 | 41.10 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.03 [-0.05, -0.01] | -0.08 [-0.11, -0.06] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.03 [-0.05, -0.01] | -0.08 [-0.11, -0.06] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.02 [+0.00, +0.04] | -0.02 [-0.04, +0.00] | above -> n.s. | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -4.07 [-4.81, -3.32] | -5.04 [-6.15, -3.93] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.02 [+0.00, +0.04] | -0.02 [-0.04, +0.00] | above -> n.s. | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.02 [+0.00, +0.04] | -0.02 [-0.04, +0.00] | above -> n.s. | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.03 [+0.01, +0.05] | -0.01 [-0.03, +0.01] | above -> n.s. | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_nets110-129_no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.01, +0.03] | -0.02 [-0.04, -0.00] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 7.99 | 8.73 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 7.33 | 7.92 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.01 | 0.22 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 48.40 | 47.80 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.02 [-0.09, +0.06] | -0.07 [-0.13, -0.01] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.02 [-0.09, +0.06] | -0.07 [-0.13, -0.01] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.02 [-0.06, +0.09] | -0.02 [-0.08, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -2.17 [-3.26, -1.07] | -3.24 [-4.40, -2.07] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.02 [-0.06, +0.09] | -0.02 [-0.08, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.02 [-0.06, +0.09] | -0.02 [-0.08, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.02 [-0.06, +0.09] | -0.02 [-0.08, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.02 [-0.06, +0.09] | -0.02 [-0.08, +0.03] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 8.02 | 9.24 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 7.62 | 8.85 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.03 | 0.06 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 43.21 | 41.59 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.02 [-0.05, +0.01] | -0.06 [-0.10, -0.02] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.02 [-0.05, +0.01] | -0.06 [-0.10, -0.02] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.02 [-0.02, +0.05] | -0.01 [-0.05, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -2.97 [-3.97, -1.98] | -4.36 [-5.36, -3.35] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.02 [-0.02, +0.05] | -0.01 [-0.05, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.02 [-0.02, +0.05] | -0.01 [-0.05, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.02 [-0.01, +0.06] | -0.00 [-0.05, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.02, +0.04] | -0.01 [-0.05, +0.03] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 7.78 | 8.25 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 6.71 | 7.41 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.02 | 0.24 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 55.77 | 49.81 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.02 [-0.08, +0.04] | -0.09 [-0.12, -0.05] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.02 [-0.08, +0.04] | -0.09 [-0.12, -0.05] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.01 [-0.05, +0.07] | -0.03 [-0.06, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -1.06 [-2.12, +0.01] | -3.48 [-4.20, -2.75] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.01 [-0.05, +0.07] | -0.03 [-0.06, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.01 [-0.05, +0.07] | -0.03 [-0.06, +0.00] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.06, +0.07] | -0.03 [-0.07, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.02 [-0.03, +0.07] | -0.03 [-0.06, -0.00] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 8.92 | 10.16 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 8.51 | 9.96 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.09 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 41.79 | 38.54 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | +0.00 [-0.04, +0.05] | -0.04 [-0.09, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | +0.00 [-0.04, +0.05] | -0.04 [-0.09, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.04 [-0.01, +0.09] | +0.02 [-0.03, +0.07] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -2.58 [-3.89, -1.28] | -4.14 [-5.52, -2.76] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.04 [-0.01, +0.09] | +0.02 [-0.03, +0.07] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.04 [-0.01, +0.09] | +0.02 [-0.03, +0.07] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.04 [-0.01, +0.09] | +0.02 [-0.02, +0.07] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/from_dirgnn_pc_undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.04 [-0.01, +0.08] | +0.01 [-0.04, +0.06] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 8.04 | 8.90 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 7.35 | 8.08 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | 0.29 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 48.72 | 47.19 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.02 [-0.09, +0.06] | -0.07 [-0.13, -0.01] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.02 [-0.09, +0.06] | -0.07 [-0.13, -0.01] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.02 [-0.06, +0.09] | -0.01 [-0.07, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -2.07 [-3.23, -0.90] | -3.29 [-4.39, -2.18] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.02 [-0.06, +0.09] | -0.01 [-0.07, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.02 [-0.06, +0.09] | -0.01 [-0.07, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.02 [-0.06, +0.10] | -0.01 [-0.07, +0.05] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.02 [-0.05, +0.09] | -0.02 [-0.08, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 9.28 | 10.93 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 8.77 | 10.15 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.18 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 45.74 | 41.68 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.01 [-0.05, +0.07] | -0.02 [-0.08, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.01 [-0.05, +0.07] | -0.02 [-0.08, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.05 [-0.01, +0.11] | +0.04 [-0.03, +0.10] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus flat front at equal HO | -1.13 [-1.70, -0.57] | -2.61 [-3.78, -1.44] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.05 [-0.01, +0.11] | +0.04 [-0.03, +0.10] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.05 [-0.01, +0.11] | +0.04 [-0.03, +0.10] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.05 [-0.01, +0.12] | +0.04 [-0.03, +0.11] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.05 [-0.01, +0.10] | +0.03 [-0.02, +0.09] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 7.52 | 9.72 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 7.23 | 9.41 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.02 | 0.13 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 44.39 | 39.70 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.03 [-0.08, +0.01] | -0.05 [-0.09, -0.01] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.03 [-0.08, +0.01] | -0.05 [-0.09, -0.01] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.00 [-0.04, +0.05] | +0.01 [-0.03, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -3.32 [-4.40, -2.24] | -4.45 [-5.59, -3.31] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.00 [-0.04, +0.05] | +0.01 [-0.03, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.00 [-0.04, +0.05] | +0.01 [-0.03, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.03, +0.05] | +0.01 [-0.02, +0.05] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.04, +0.04] | -0.00 [-0.04, +0.03] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 8.13 | 8.53 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 6.58 | 7.36 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.02 | 0.27 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 56.59 | 55.41 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.02 [-0.07, +0.04] | -0.08 [-0.11, -0.04] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.02 [-0.07, +0.04] | -0.08 [-0.11, -0.04] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.02 [-0.03, +0.07] | -0.02 [-0.06, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -0.79 [-1.94, +0.35] | -2.36 [-3.50, -1.22] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.02 [-0.03, +0.07] | -0.02 [-0.06, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.02 [-0.03, +0.07] | -0.02 [-0.06, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.06, +0.07] | -0.03 [-0.07, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.04 [-0.01, +0.09] | -0.02 [-0.04, +0.01] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 9.77 | 10.25 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 9.27 | 8.96 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.32 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 47.23 | 48.34 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.03 [-0.03, +0.08] | -0.04 [-0.10, +0.03] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.03 [-0.03, +0.08] | -0.04 [-0.10, +0.03] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.06 [+0.01, +0.12] | +0.02 [-0.05, +0.08] | above -> n.s. | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus flat front at equal HO | -0.58 [-1.11, -0.05] | -2.05 [-3.39, -0.70] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.06 [+0.01, +0.12] | +0.02 [-0.05, +0.08] | above -> n.s. | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.06 [+0.01, +0.12] | +0.02 [-0.05, +0.08] | above -> n.s. | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.07 [+0.01, +0.12] | +0.02 [-0.06, +0.09] | above -> n.s. | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.06 [-0.00, +0.11] | +0.02 [-0.04, +0.08] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 7.89 | 9.49 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 7.29 | 8.99 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.02 | 0.22 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 46.17 | 42.15 |  |  |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.02 [-0.07, +0.03] | -0.05 [-0.10, -0.00] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.02 [-0.07, +0.03] | -0.05 [-0.10, -0.00] | n.s. -> below | NO |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.01 [-0.03, +0.06] | +0.00 [-0.05, +0.05] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -2.30 [-3.17, -1.43] | -3.69 [-4.87, -2.51] | below -> below | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.01 [-0.03, +0.06] | +0.00 [-0.05, +0.05] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.01 [-0.03, +0.06] | +0.00 [-0.05, +0.05] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.04, +0.07] | +0.00 [-0.04, +0.05] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.03, +0.06] | -0.01 [-0.05, +0.04] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/per_cell_column.json | minus common (problems) | -1.64 [-3.10, -0.18] | -2.20 [-3.65, -0.75] | below -> below | yes |
| dirgnn_pc_load70/per_cell_column.json | minus own front | -1.42 [-2.88, +0.04] | -1.40 [-2.71, -0.10] | n.s. -> below | NO |
| dirgnn_pc_load70/per_cell_column.json | minus common (ping_pong) | +0.44 [-0.21, +1.09] | +0.82 [+0.05, +1.59] | n.s. -> above | NO |
| dirgnn_pc_load70/per_cell_column.json | minus common (handovers) | +5.22 [+0.84, +9.60] | +8.16 [+2.91, +13.41] | above -> above | yes |
| dirgnn_pc_load70/per_cell_row.json | minus common (problems) | +0.72 [-1.23, +2.67] | +0.36 [-1.41, +2.13] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/per_cell_row.json | minus own front | +0.99 [-0.87, +2.86] | +1.03 [-0.94, +3.00] | n.s. -> n.s. | yes |
| dirgnn_pc_load70/per_cell_row.json | minus common (ping_pong) | +0.30 [+0.12, +0.48] | +0.86 [+0.06, +1.66] | above -> above | yes |
| dirgnn_pc_load70/per_cell_row.json | minus common (handovers) | +3.56 [+1.15, +5.97] | +5.94 [+0.42, +11.46] | above -> above | yes |
| dirgnn_pc_load70/screen.json | calibration ratio, hotspot Set 2 | 3.45 | 3.94 |  |  |
| dirgnn_pc_load70/screen.json | calibration ratio, macro-only Set 3 | 5.23 | 5.97 |  |  |
| dirgnn_pc_load70/screen.json | best flat Hys_eff | 1.00 | 1.00 |  |  |
| dirgnn_pc_load70/screen.json | best flat problems/run | 8.74 | 11.66 |  |  |
| dirgnn_pc_load70/screen.json | best flat HO/run | 51.34 | 48.07 |  |  |
| dirgnn_pc_load70/screen.json | best flat too-late/run | 8.50 | 10.80 |  |  |
| dirgnn_pc_load70/screen.json | best flat too-early/run | 0.00 | 0.49 |  |  |
| dirgnn_pc_load70/screen.json | gate (directed - common) | -1.70 [-3.41, +0.01] | -3.56 [-5.51, -1.61] | n.s. -> below | NO |
| dirgnn_pc_load70/screen.json | per-edge headroom | -0.52 [-1.44, +0.40] | -1.02 [-2.14, +0.10] | n.s. -> n.s. | yes |
