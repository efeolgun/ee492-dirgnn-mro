Old = git tag defs-v1 (da2c926); new = the result files in the working tree, run under defs-v2 (tag 532162f); table written at commit 1c88849. Each new file's run commit is in the run register (R82 row) and the backtest progress log.

| result | quantity | old | new | class old -> new | held |
|---|---|---|---|---|---|
| dirgnn/asymmetry.json | share > 3 dB | 0.00 | 0.00 |  |  |
| dirgnn/asymmetry.json | mean abs gap dB | 0.30 | 0.30 |  |  |
| dirgnn/asymmetry.json | signed gap dB | -0.03 [-0.14, +0.07] | -0.03 [-0.14, +0.07] | n.s. -> n.s. | yes |
| dirgnn/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 0.19 | 0.27 |  |  |
| dirgnn/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 0.18 | 0.24 |  |  |
| dirgnn/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | 0.01 |  |  |
| dirgnn/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 46.68 | 48.70 |  |  |
| dirgnn/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.01] | +0.01 [+0.00, +0.01] | above -> above | yes |
| dirgnn/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.01] | above -> above | yes |
| dirgnn/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (problem rate) | pending | +0.01 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 2 s) | pending | +0.01 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 5 s) | pending | +0.01 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.01 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.01 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_eq8_eta30_lam1 | Dir-GNN problems/run | 0.56 | 0.65 |  |  |
| dirgnn/closed_loop/directed_iid_eq8_eta30_lam1 | Dir-GNN too_late/run | 0.56 | 0.63 |  |  |
| dirgnn/closed_loop/directed_iid_eq8_eta30_lam1 | Dir-GNN too_early/run | 0.00 | 0.01 |  |  |
| dirgnn/closed_loop/directed_iid_eq8_eta30_lam1 | Dir-GNN handovers/run | 38.50 | 40.00 |  |  |
| dirgnn/closed_loop/directed_iid_eq8_eta30_lam1 | minus common (problem rate) | +0.01 [+0.01, +0.02] | +0.02 [+0.01, +0.02] | above -> above | yes |
| dirgnn/closed_loop/directed_iid_eq8_eta30_lam1 | minus common_graph (problem rate) | +0.01 [+0.01, +0.02] | +0.01 [+0.01, +0.02] | above -> above | yes |
| dirgnn/closed_loop/directed_iid_eq8_eta30_lam1 | minus common_fine (problem rate) | pending | +0.02 [+0.01, +0.02] | None -> above |  |
| dirgnn/closed_loop/directed_iid_eq8_eta30_lam1 | minus common_fine (window 2 s) | pending | +0.02 [+0.01, +0.02] | None -> above |  |
| dirgnn/closed_loop/directed_iid_eq8_eta30_lam1 | minus common_fine (window 5 s) | pending | +0.02 [+0.01, +0.02] | None -> above |  |
| dirgnn/closed_loop/directed_iid_eq8_eta30_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.02 [+0.01, +0.02] | None -> above |  |
| dirgnn/closed_loop/directed_iid_eq8_eta30_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.02 [+0.01, +0.02] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam0.5 | Dir-GNN problems/run | 0.13 | 0.15 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam0.5 | Dir-GNN too_late/run | 0.12 | 0.15 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam0.5 | Dir-GNN too_early/run | 0.00 | 0.00 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam0.5 | Dir-GNN handovers/run | 51.56 | 53.95 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam0.5 | minus common (problem rate) | +0.00 [+0.00, +0.01] | +0.00 [+0.00, +0.01] | above -> above | yes |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam0.5 | minus common_graph (problem rate) | +0.00 [+0.00, +0.00] | +0.00 [-0.00, +0.00] | above -> n.s. | NO |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam0.5 | minus common_fine (problem rate) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam0.5 | minus common_fine (window 2 s) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam0.5 | minus common_fine (window 5 s) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam0.5 | minus common_fine (ping-pong weight 0.1) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam0.5 | minus common_fine (ping-pong weight 2) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 0.11 | 0.14 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.10 | 0.14 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.00 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 52.82 | 54.73 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.01] | +0.00 [+0.00, +0.01] | above -> above | yes |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam2 | Dir-GNN problems/run | 0.09 | 0.14 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam2 | Dir-GNN too_late/run | 0.09 | 0.14 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam2 | Dir-GNN too_early/run | 0.00 | 0.00 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam2 | Dir-GNN handovers/run | 54.46 | 54.26 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam2 | minus common (problem rate) | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.01] | above -> above | yes |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam2 | minus common_graph (problem rate) | +0.00 [+0.00, +0.00] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam2 | minus common_fine (problem rate) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam2 | minus common_fine (window 2 s) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam2 | minus common_fine (window 5 s) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam2 | minus common_fine (ping-pong weight 0.1) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam2 | minus common_fine (ping-pong weight 2) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 0.15 | 0.17 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 0.14 | 0.17 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.00 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 53.53 | 53.19 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.01] | +0.00 [+0.00, +0.01] | above -> above | yes |
| dirgnn/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | +0.00 [+0.00, +0.00] | +0.00 [-0.00, +0.00] | above -> n.s. | NO |
| dirgnn/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta2_lam1 | Dir-GNN problems/run | 0.16 | 0.27 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta2_lam1 | Dir-GNN too_late/run | 0.16 | 0.26 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta2_lam1 | Dir-GNN too_early/run | 0.00 | 0.01 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta2_lam1 | Dir-GNN handovers/run | 48.84 | 52.13 |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta2_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.01] | +0.01 [+0.00, +0.01] | above -> above | yes |
| dirgnn/closed_loop/directed_iid_greedy_delta2_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.01] | n.s. -> n.s. | yes |
| dirgnn/closed_loop/directed_iid_greedy_delta2_lam1 | minus common_fine (problem rate) | pending | +0.01 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta2_lam1 | minus common_fine (window 2 s) | pending | +0.01 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta2_lam1 | minus common_fine (window 5 s) | pending | +0.01 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta2_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.01 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_iid_greedy_delta2_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.01 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_shift_greedy_delta1_lam1 | Dir-GNN problems/run | 0.16 | 0.14 |  |  |
| dirgnn/closed_loop/directed_shift_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.16 | 0.14 |  |  |
| dirgnn/closed_loop/directed_shift_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.00 |  |  |
| dirgnn/closed_loop/directed_shift_greedy_delta1_lam1 | Dir-GNN handovers/run | 50.41 | 51.98 |  |  |
| dirgnn/closed_loop/directed_shift_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.01] | +0.00 [+0.00, +0.01] | above -> above | yes |
| dirgnn/closed_loop/directed_shift_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn/closed_loop/directed_shift_greedy_delta1_lam1 | minus common_fine (problem rate) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_shift_greedy_delta1_lam1 | minus common_fine (window 2 s) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_shift_greedy_delta1_lam1 | minus common_fine (window 5 s) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_shift_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/directed_shift_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.00 [+0.00, +0.01] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 0.44 | 0.79 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 0.44 | 0.74 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | 0.00 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 46.90 | 47.15 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta100_lam1 | minus common (problem rate) | +0.01 [+0.00, +0.01] | +0.02 [+0.01, +0.02] | above -> above | yes |
| dirgnn/closed_loop/val_directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | pending | +0.01 [+0.00, +0.02] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta100_lam1 | minus common_fine (problem rate) | pending | +0.02 [+0.01, +0.02] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta100_lam1 | minus common_fine (window 2 s) | pending | +0.02 [+0.01, +0.02] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta100_lam1 | minus common_fine (window 5 s) | pending | +0.02 [+0.01, +0.02] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.02 [+0.01, +0.02] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.02 [+0.01, +0.02] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta10_lam1 | Dir-GNN problems/run | 1.69 | 2.41 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta10_lam1 | Dir-GNN too_late/run | 1.69 | 2.41 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta10_lam1 | Dir-GNN too_early/run | 0.00 | 0.00 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta10_lam1 | Dir-GNN handovers/run | 35.05 | 34.27 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta10_lam1 | minus common (problem rate) | +0.04 [+0.03, +0.05] | +0.06 [+0.04, +0.08] | above -> above | yes |
| dirgnn/closed_loop/val_directed_iid_eq8_eta10_lam1 | minus common_graph (problem rate) | pending | +0.05 [+0.04, +0.07] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta10_lam1 | minus common_fine (problem rate) | pending | +0.06 [+0.04, +0.08] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta10_lam1 | minus common_fine (window 2 s) | pending | +0.06 [+0.04, +0.08] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta10_lam1 | minus common_fine (window 5 s) | pending | +0.06 [+0.04, +0.08] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta10_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.06 [+0.04, +0.08] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta10_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.06 [+0.04, +0.08] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta1_lam1 | Dir-GNN problems/run | 1.69 | 2.42 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta1_lam1 | Dir-GNN too_late/run | 1.69 | 2.42 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.00 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta1_lam1 | Dir-GNN handovers/run | 35.05 | 34.26 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta1_lam1 | minus common (problem rate) | +0.04 [+0.03, +0.05] | +0.06 [+0.04, +0.08] | above -> above | yes |
| dirgnn/closed_loop/val_directed_iid_eq8_eta1_lam1 | minus common_graph (problem rate) | pending | +0.05 [+0.04, +0.07] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta1_lam1 | minus common_fine (problem rate) | pending | +0.06 [+0.04, +0.08] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta1_lam1 | minus common_fine (window 2 s) | pending | +0.06 [+0.04, +0.08] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta1_lam1 | minus common_fine (window 5 s) | pending | +0.06 [+0.04, +0.08] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta1_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.06 [+0.04, +0.08] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta1_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.06 [+0.04, +0.08] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta300_lam1 | Dir-GNN problems/run | 1.59 | 2.14 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta300_lam1 | Dir-GNN too_late/run | 0.88 | 1.26 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta300_lam1 | Dir-GNN too_early/run | 0.00 | 0.00 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta300_lam1 | Dir-GNN handovers/run | 48.73 | 48.20 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta300_lam1 | minus common (problem rate) | +0.04 [+0.02, +0.05] | +0.05 [+0.03, +0.07] | above -> above | yes |
| dirgnn/closed_loop/val_directed_iid_eq8_eta300_lam1 | minus common_graph (problem rate) | pending | +0.05 [+0.03, +0.07] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta300_lam1 | minus common_fine (problem rate) | pending | +0.05 [+0.03, +0.07] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta300_lam1 | minus common_fine (window 2 s) | pending | +0.05 [+0.03, +0.07] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta300_lam1 | minus common_fine (window 5 s) | pending | +0.05 [+0.03, +0.07] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta300_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.03 [+0.02, +0.05] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta300_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.07 [+0.03, +0.12] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta30_lam1 | Dir-GNN problems/run | 1.20 | 1.41 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta30_lam1 | Dir-GNN too_late/run | 1.20 | 1.40 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta30_lam1 | Dir-GNN too_early/run | 0.00 | 0.00 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta30_lam1 | Dir-GNN handovers/run | 37.73 | 39.40 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta30_lam1 | minus common (problem rate) | +0.03 [+0.02, +0.04] | +0.03 [+0.02, +0.04] | above -> above | yes |
| dirgnn/closed_loop/val_directed_iid_eq8_eta30_lam1 | minus common_graph (problem rate) | pending | +0.03 [+0.02, +0.04] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta30_lam1 | minus common_fine (problem rate) | pending | +0.03 [+0.02, +0.04] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta30_lam1 | minus common_fine (window 2 s) | pending | +0.03 [+0.02, +0.04] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta30_lam1 | minus common_fine (window 5 s) | pending | +0.03 [+0.02, +0.04] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta30_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.03 [+0.02, +0.04] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta30_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.03 [+0.02, +0.04] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta3_lam1 | Dir-GNN problems/run | 1.69 | 2.42 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta3_lam1 | Dir-GNN too_late/run | 1.69 | 2.42 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta3_lam1 | Dir-GNN too_early/run | 0.00 | 0.00 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta3_lam1 | Dir-GNN handovers/run | 35.05 | 34.26 |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta3_lam1 | minus common (problem rate) | +0.04 [+0.03, +0.05] | +0.06 [+0.04, +0.08] | above -> above | yes |
| dirgnn/closed_loop/val_directed_iid_eq8_eta3_lam1 | minus common_graph (problem rate) | pending | +0.05 [+0.04, +0.07] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta3_lam1 | minus common_fine (problem rate) | pending | +0.06 [+0.04, +0.08] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta3_lam1 | minus common_fine (window 2 s) | pending | +0.06 [+0.04, +0.08] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta3_lam1 | minus common_fine (window 5 s) | pending | +0.06 [+0.04, +0.08] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta3_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.06 [+0.04, +0.08] | None -> above |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta3_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.06 [+0.04, +0.08] | None -> above |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 0.11 | 0.37 |  |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 0.11 | 0.33 |  |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | 0.00 |  |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 47.29 | 46.97 |  |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.00] | +0.01 [+0.00, +0.02] | above -> above | yes |
| dirgnn/graph_crossings/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | +0.01 [+0.00, +0.01] | n.s. -> above | NO |
| dirgnn/graph_crossings/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (problem rate) | pending | +0.01 [+0.00, +0.02] | None -> above |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 2 s) | pending | +0.01 [+0.00, +0.02] | None -> above |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 5 s) | pending | +0.01 [+0.00, +0.02] | None -> above |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.01 [+0.00, +0.02] | None -> above |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.01 [+0.00, +0.02] | None -> above |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 0.11 | 0.10 |  |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.09 | 0.09 |  |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.00 |  |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 51.58 | 53.27 |  |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.00] | +0.00 [-0.00, +0.00] | above -> n.s. | NO |
| dirgnn/graph_crossings/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn/graph_crossings/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | pending | +0.00 [-0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | pending | +0.00 [-0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | pending | +0.00 [-0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.00 [-0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.00 [-0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 0.36 | 0.69 |  |  |
| dirgnn/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 0.34 | 0.52 |  |  |
| dirgnn/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | 0.00 |  |  |
| dirgnn/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 45.42 | 47.49 |  |  |
| dirgnn/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | +0.01 [+0.00, +0.01] | +0.02 [+0.01, +0.03] | above -> above | yes |
| dirgnn/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | +0.01 [+0.00, +0.01] | +0.02 [+0.01, +0.03] | above -> above | yes |
| dirgnn/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (problem rate) | pending | +0.02 [+0.01, +0.03] | None -> above |  |
| dirgnn/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 2 s) | pending | +0.02 [+0.01, +0.03] | None -> above |  |
| dirgnn/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 5 s) | pending | +0.02 [+0.01, +0.03] | None -> above |  |
| dirgnn/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.01 [+0.00, +0.02] | None -> above |  |
| dirgnn/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.02 [+0.01, +0.03] | None -> above |  |
| dirgnn/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 0.00 | 0.02 |  |  |
| dirgnn/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.00 | 0.01 |  |  |
| dirgnn/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.00 |  |  |
| dirgnn/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 57.72 | 57.78 |  |  |
| dirgnn/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus flat front at equal HO | pending | +0.00 [+0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | pending | +0.00 [+0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | pending | +0.00 [+0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | pending | +0.00 [+0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.00 [+0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.00 [+0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 0.05 | 0.07 |  |  |
| dirgnn/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.02 | 0.06 |  |  |
| dirgnn/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.00 |  |  |
| dirgnn/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 53.55 | 53.61 |  |  |
| dirgnn/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | pending | +0.00 [-0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | pending | +0.00 [-0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | pending | +0.00 [-0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.00 [-0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.00 [-0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 0.05 | 0.05 |  |  |
| dirgnn/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.02 | 0.04 |  |  |
| dirgnn/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.00 |  |  |
| dirgnn/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 56.16 | 56.41 |  |  |
| dirgnn/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | pending | +0.00 [-0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | pending | +0.00 [-0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | pending | +0.00 [-0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.00 [-0.00, +0.00] | None -> n.s. |  |
| dirgnn/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.00 [-0.00, +0.00] | None -> n.s. |  |
| dirgnn/screen.json | calibration ratio, hotspot Set 2 | 0.86 | 1.24 |  |  |
| dirgnn/screen.json | calibration ratio, macro-only Set 3 | 1.30 | 1.87 |  |  |
| dirgnn/screen.json | best flat Hys_eff | 1.00 | 1.00 |  |  |
| dirgnn/screen.json | best flat problems/run | 0.00 | 0.02 |  |  |
| dirgnn/screen.json | best flat HO/run | 58.01 | 57.99 |  |  |
| dirgnn/screen.json | best flat too-late/run | 0.00 | 0.01 |  |  |
| dirgnn/screen.json | best flat too-early/run | 0.00 | 0.00 |  |  |
| dirgnn/screen.json | gate (directed - common) | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn/screen.json | per-edge headroom | +0.00 [+0.00, +0.00] | +0.04 [-0.05, +0.13] | n.s. -> n.s. | yes |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.66 | 10.46 |  |  |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.52 | 4.75 |  |  |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.50 |  |  |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 105.65 | 120.47 |  |  |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.00] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [+0.00, +0.00] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | -0.01 [-0.02, +0.00] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus flat front at equal HO | pending | -0.08 [-0.21, +0.04] | None -> n.s. |  |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | -0.01 [-0.02, +0.00] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | -0.01 [-0.02, +0.00] | -0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.02 [+0.01, +0.02] | +0.00 [-0.00, +0.00] | above -> n.s. | NO |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.03 [-0.05, -0.02] | -0.00 [-0.01, +0.00] | below -> n.s. | NO |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.55 | 10.70 |  |  |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.35 | 5.31 |  |  |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.49 |  |  |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 106.97 | 116.27 |  |  |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.00] | +0.00 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.00] | +0.00 [-0.01, +0.02] | n.s. -> n.s. | yes |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | -0.01 [-0.02, -0.00] | +0.00 [-0.01, +0.02] | below -> n.s. | NO |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus flat front at equal HO | pending | -0.00 [-0.42, +0.41] | None -> n.s. |  |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | -0.01 [-0.02, -0.00] | +0.00 [-0.01, +0.02] | below -> n.s. | NO |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | -0.01 [-0.02, -0.00] | +0.00 [-0.01, +0.02] | below -> n.s. | NO |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.00, +0.02] | +0.01 [+0.01, +0.02] | above -> above | yes |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.03 [-0.05, -0.02] | -0.00 [-0.03, +0.02] | below -> n.s. | NO |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.66 | 10.48 |  |  |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.52 | 4.68 |  |  |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.47 |  |  |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 105.65 | 120.19 |  |  |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [+0.00, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | -0.01 [-0.02, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus flat front at equal HO | pending | -0.13 [-0.34, +0.08] | None -> n.s. |  |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | -0.01 [-0.02, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | -0.01 [-0.02, +0.00] | -0.00 [-0.01, +0.00] | n.s. -> n.s. | yes |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.02 [+0.01, +0.02] | -0.00 [-0.01, +0.00] | above -> n.s. | NO |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.03 [-0.05, -0.02] | +0.00 [-0.01, +0.01] | below -> n.s. | NO |
| dirgnn_cars/screen.json | calibration ratio, hotspot Set 2 | 7.25 | 11.52 |  |  |
| dirgnn_cars/screen.json | calibration ratio, macro-only Set 3 | 10.99 | 17.45 |  |  |
| dirgnn_cars/screen.json | best flat Hys_eff | 2.00 | 1.00 |  |  |
| dirgnn_cars/screen.json | best flat problems/run | 2.66 | 10.51 |  |  |
| dirgnn_cars/screen.json | best flat HO/run | 105.65 | 121.15 |  |  |
| dirgnn_cars/screen.json | best flat too-late/run | 1.52 | 4.75 |  |  |
| dirgnn_cars/screen.json | best flat too-early/run | 0.00 | 0.49 |  |  |
| dirgnn_cars/screen.json | gate (directed - common) | -0.08 [-0.70, +0.54] | +0.38 [-0.20, +0.96] | n.s. -> n.s. | yes |
| dirgnn_cars/screen.json | per-edge headroom | -0.36 [-1.05, +0.33] | +0.98 [-0.09, +2.05] | n.s. -> n.s. | yes |
| dirgnn_fading/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 1.56 | 4.46 |  |  |
| dirgnn_fading/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 1.49 | 4.46 |  |  |
| dirgnn_fading/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | 0.00 |  |  |
| dirgnn_fading/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 45.00 | 39.85 |  |  |
| dirgnn_fading/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | +0.02 [+0.01, +0.03] | +0.06 [+0.05, +0.07] | above -> above | yes |
| dirgnn_fading/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | +0.02 [+0.01, +0.03] | +0.05 [+0.04, +0.06] | above -> above | yes |
| dirgnn_fading/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (problem rate) | pending | +0.06 [+0.05, +0.07] | None -> above |  |
| dirgnn_fading/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 2 s) | pending | +0.06 [+0.05, +0.07] | None -> above |  |
| dirgnn_fading/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 5 s) | pending | +0.06 [+0.05, +0.07] | None -> above |  |
| dirgnn_fading/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.06 [+0.05, +0.08] | None -> above |  |
| dirgnn_fading/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.06 [+0.04, +0.07] | None -> above |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 0.77 | 2.44 |  |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.63 | 2.24 |  |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | 0.05 |  |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 57.78 | 55.05 |  |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.01] | +0.01 [+0.00, +0.02] | above -> above | yes |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | +0.00 [-0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | pending | +0.01 [+0.00, +0.02] | None -> above |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | pending | +0.01 [+0.00, +0.02] | None -> above |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | pending | +0.01 [+0.00, +0.02] | None -> above |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.01 [+0.00, +0.02] | None -> above |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.01 [+0.00, +0.02] | None -> above |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 0.78 | 2.59 |  |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 0.63 | 2.26 |  |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | 0.05 |  |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 57.51 | 55.77 |  |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.01] | +0.01 [+0.00, +0.02] | above -> above | yes |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | +0.01 [+0.00, +0.01] | n.s. -> above | NO |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | pending | +0.01 [+0.00, +0.02] | None -> above |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | pending | +0.01 [+0.00, +0.02] | None -> above |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | pending | +0.01 [+0.00, +0.02] | None -> above |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | pending | +0.01 [+0.00, +0.02] | None -> above |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | pending | +0.02 [+0.00, +0.03] | None -> above |  |
| dirgnn_fading/screen.json | calibration ratio, hotspot Set 2 | 5.02 | 6.70 |  |  |
| dirgnn_fading/screen.json | calibration ratio, macro-only Set 3 | 7.60 | 10.14 |  |  |
| dirgnn_fading/screen.json | best flat Hys_eff | 2.00 | 2.00 |  |  |
| dirgnn_fading/screen.json | best flat problems/run | 0.65 | 2.01 |  |  |
| dirgnn_fading/screen.json | best flat HO/run | 58.84 | 56.65 |  |  |
| dirgnn_fading/screen.json | best flat too-late/run | 0.51 | 1.81 |  |  |
| dirgnn_fading/screen.json | best flat too-early/run | 0.00 | 0.06 |  |  |
| dirgnn_fading/screen.json | gate (directed - common) | +0.08 [-0.10, +0.26] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_fading/screen.json | per-edge headroom | +0.20 [-0.12, +0.52] | +0.52 [+0.10, +0.94] | n.s. -> above | NO |
