Old = git tag defs-v1 (da2c926); new = the result files in the working tree, run under defs-v2 (tag 532162f); table written at commit 7dc05c3. Each new file's run commit is in the run register (R82 row) and the backtest progress log.

| result | quantity | old | new | class old -> new | held |
|---|---|---|---|---|---|
| dirgnn/asymmetry.json | share > 3 dB | 0.00 | 0.00 |  |  |
| dirgnn/asymmetry.json | mean abs gap dB | 0.30 | 0.30 |  |  |
| dirgnn/asymmetry.json | signed gap dB | -0.03 [-0.14, +0.07] | -0.03 [-0.14, +0.07] | n.s. -> n.s. | yes |
| dirgnn/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 0.19 | pending |  |  |
| dirgnn/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 0.18 | pending |  |  |
| dirgnn/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 46.68 | pending |  |  |
| dirgnn/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.01] | pending | above -> None |  |
| dirgnn/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | +0.00 [+0.00, +0.00] | pending | above -> None |  |
| dirgnn/closed_loop/directed_iid_eq8_eta30_lam1 | Dir-GNN problems/run | 0.56 | pending |  |  |
| dirgnn/closed_loop/directed_iid_eq8_eta30_lam1 | Dir-GNN too_late/run | 0.56 | pending |  |  |
| dirgnn/closed_loop/directed_iid_eq8_eta30_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/closed_loop/directed_iid_eq8_eta30_lam1 | Dir-GNN handovers/run | 38.50 | pending |  |  |
| dirgnn/closed_loop/directed_iid_eq8_eta30_lam1 | minus common (problem rate) | +0.01 [+0.01, +0.02] | pending | above -> None |  |
| dirgnn/closed_loop/directed_iid_eq8_eta30_lam1 | minus common_graph (problem rate) | +0.01 [+0.01, +0.02] | pending | above -> None |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam0.5 | Dir-GNN problems/run | 0.13 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam0.5 | Dir-GNN too_late/run | 0.12 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam0.5 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam0.5 | Dir-GNN handovers/run | 51.56 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam0.5 | minus common (problem rate) | +0.00 [+0.00, +0.01] | pending | above -> None |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam0.5 | minus common_graph (problem rate) | +0.00 [+0.00, +0.00] | pending | above -> None |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 0.11 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.10 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 52.82 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.01] | pending | above -> None |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam2 | Dir-GNN problems/run | 0.09 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam2 | Dir-GNN too_late/run | 0.09 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam2 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam2 | Dir-GNN handovers/run | 54.46 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam2 | minus common (problem rate) | +0.00 [+0.00, +0.00] | pending | above -> None |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_lam2 | minus common_graph (problem rate) | +0.00 [+0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 0.15 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 0.14 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 53.53 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.01] | pending | above -> None |  |
| dirgnn/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | +0.00 [+0.00, +0.00] | pending | above -> None |  |
| dirgnn/closed_loop/directed_iid_greedy_delta2_lam1 | Dir-GNN problems/run | 0.16 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta2_lam1 | Dir-GNN too_late/run | 0.16 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta2_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta2_lam1 | Dir-GNN handovers/run | 48.84 | pending |  |  |
| dirgnn/closed_loop/directed_iid_greedy_delta2_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.01] | pending | above -> None |  |
| dirgnn/closed_loop/directed_iid_greedy_delta2_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn/closed_loop/directed_shift_greedy_delta1_lam1 | Dir-GNN problems/run | 0.16 | pending |  |  |
| dirgnn/closed_loop/directed_shift_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.16 | pending |  |  |
| dirgnn/closed_loop/directed_shift_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/closed_loop/directed_shift_greedy_delta1_lam1 | Dir-GNN handovers/run | 50.41 | pending |  |  |
| dirgnn/closed_loop/directed_shift_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.01] | pending | above -> None |  |
| dirgnn/closed_loop/directed_shift_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 0.44 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 0.44 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 46.90 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta100_lam1 | minus common (problem rate) | +0.01 [+0.00, +0.01] | pending | above -> None |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta10_lam1 | Dir-GNN problems/run | 1.69 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta10_lam1 | Dir-GNN too_late/run | 1.69 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta10_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta10_lam1 | Dir-GNN handovers/run | 35.05 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta10_lam1 | minus common (problem rate) | +0.04 [+0.03, +0.05] | pending | above -> None |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta1_lam1 | Dir-GNN problems/run | 1.69 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta1_lam1 | Dir-GNN too_late/run | 1.69 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta1_lam1 | Dir-GNN handovers/run | 35.05 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta1_lam1 | minus common (problem rate) | +0.04 [+0.03, +0.05] | pending | above -> None |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta300_lam1 | Dir-GNN problems/run | 1.59 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta300_lam1 | Dir-GNN too_late/run | 0.88 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta300_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta300_lam1 | Dir-GNN handovers/run | 48.73 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta300_lam1 | minus common (problem rate) | +0.04 [+0.02, +0.05] | pending | above -> None |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta30_lam1 | Dir-GNN problems/run | 1.20 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta30_lam1 | Dir-GNN too_late/run | 1.20 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta30_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta30_lam1 | Dir-GNN handovers/run | 37.73 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta30_lam1 | minus common (problem rate) | +0.03 [+0.02, +0.04] | pending | above -> None |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta3_lam1 | Dir-GNN problems/run | 1.69 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta3_lam1 | Dir-GNN too_late/run | 1.69 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta3_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta3_lam1 | Dir-GNN handovers/run | 35.05 | pending |  |  |
| dirgnn/closed_loop/val_directed_iid_eq8_eta3_lam1 | minus common (problem rate) | +0.04 [+0.03, +0.05] | pending | above -> None |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 0.11 | pending |  |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 0.11 | pending |  |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 47.29 | pending |  |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.00] | pending | above -> None |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 0.11 | pending |  |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.09 | pending |  |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 51.58 | pending |  |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.00] | pending | above -> None |  |
| dirgnn/graph_crossings/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 0.36 | pending |  |  |
| dirgnn/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 0.34 | pending |  |  |
| dirgnn/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 45.42 | pending |  |  |
| dirgnn/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | +0.01 [+0.00, +0.01] | pending | above -> None |  |
| dirgnn/graph_full/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | +0.01 [+0.00, +0.01] | pending | above -> None |  |
| dirgnn/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 0.00 | pending |  |  |
| dirgnn/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.00 | pending |  |  |
| dirgnn/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 57.72 | pending |  |  |
| dirgnn/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [+0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus flat front at equal HO | pending | pending |  |  |
| dirgnn/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 0.05 | pending |  |  |
| dirgnn/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.02 | pending |  |  |
| dirgnn/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 53.55 | pending |  |  |
| dirgnn/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 0.05 | pending |  |  |
| dirgnn/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.02 | pending |  |  |
| dirgnn/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 56.16 | pending |  |  |
| dirgnn/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn/screen.json | calibration ratio, hotspot Set 2 | 0.86 | 1.24 |  |  |
| dirgnn/screen.json | calibration ratio, macro-only Set 3 | 1.30 | 1.87 |  |  |
| dirgnn/screen.json | best flat Hys_eff | 1.00 | 1.00 |  |  |
| dirgnn/screen.json | best flat problems/run | 0.00 | 0.02 |  |  |
| dirgnn/screen.json | best flat HO/run | 58.01 | 57.99 |  |  |
| dirgnn/screen.json | best flat too-late/run | 0.00 | 0.01 |  |  |
| dirgnn/screen.json | best flat too-early/run | 0.00 | 0.00 |  |  |
| dirgnn/screen.json | gate (directed - common) | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn/screen.json | per-edge headroom | +0.00 [+0.00, +0.00] | +0.04 [-0.05, +0.13] | n.s. -> n.s. | yes |
| dirgnn_admission/screen.json | calibration ratio, hotspot Set 2 | 0.99 | 1.37 |  |  |
| dirgnn_admission/screen.json | calibration ratio, macro-only Set 3 | 1.50 | 2.07 |  |  |
| dirgnn_admission/screen.json | best flat Hys_eff | 1.00 | 1.00 |  |  |
| dirgnn_admission/screen.json | best flat problems/run | 0.04 | 0.05 |  |  |
| dirgnn_admission/screen.json | best flat HO/run | 50.50 | 50.49 |  |  |
| dirgnn_admission/screen.json | best flat too-late/run | 0.04 | 0.05 |  |  |
| dirgnn_admission/screen.json | best flat too-early/run | 0.00 | 0.00 |  |  |
| dirgnn_admission/screen.json | gate (directed - common) | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_admission/screen.json | per-edge headroom | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_bounce/screen.json | calibration ratio, hotspot Set 2 | 1.02 | 1.52 |  |  |
| dirgnn_bounce/screen.json | calibration ratio, macro-only Set 3 | 1.54 | 2.30 |  |  |
| dirgnn_bounce/screen.json | best flat Hys_eff | 1.00 | 1.00 |  |  |
| dirgnn_bounce/screen.json | best flat problems/run | 0.05 | 0.08 |  |  |
| dirgnn_bounce/screen.json | best flat HO/run | 58.85 | 58.81 |  |  |
| dirgnn_bounce/screen.json | best flat too-late/run | 0.05 | 0.08 |  |  |
| dirgnn_bounce/screen.json | best flat too-early/run | 0.00 | 0.00 |  |  |
| dirgnn_bounce/screen.json | gate (directed - common) | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_bounce/screen.json | per-edge headroom | +0.02 [-0.03, +0.07] | +0.02 [-0.03, +0.07] | n.s. -> n.s. | yes |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.66 | pending |  |  |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.52 | pending |  |  |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 105.65 | pending |  |  |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [+0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | -0.01 [-0.02, +0.00] | pending | n.s. -> None |  |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus flat front at equal HO | pending | pending |  |  |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | -0.01 [-0.02, +0.00] | pending | n.s. -> None |  |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | -0.01 [-0.02, +0.00] | pending | n.s. -> None |  |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.02 [+0.01, +0.02] | pending | above -> None |  |
| dirgnn_cars/graph_full/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.03 [-0.05, -0.02] | pending | below -> None |  |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.55 | pending |  |  |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.35 | pending |  |  |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 106.97 | pending |  |  |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | -0.01 [-0.02, -0.00] | pending | below -> None |  |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus flat front at equal HO | pending | pending |  |  |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | -0.01 [-0.02, -0.00] | pending | below -> None |  |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | -0.01 [-0.02, -0.00] | pending | below -> None |  |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_cars/graph_full/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.03 [-0.05, -0.02] | pending | below -> None |  |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.66 | pending |  |  |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.52 | pending |  |  |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 105.65 | pending |  |  |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [+0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | -0.01 [-0.02, +0.00] | pending | n.s. -> None |  |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus flat front at equal HO | pending | pending |  |  |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | -0.01 [-0.02, +0.00] | pending | n.s. -> None |  |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | -0.01 [-0.02, +0.00] | pending | n.s. -> None |  |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.02 [+0.01, +0.02] | pending | above -> None |  |
| dirgnn_cars/graph_full/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.03 [-0.05, -0.02] | pending | below -> None |  |
| dirgnn_cars/screen.json | calibration ratio, hotspot Set 2 | 7.25 | 11.52 |  |  |
| dirgnn_cars/screen.json | calibration ratio, macro-only Set 3 | 10.99 | 17.45 |  |  |
| dirgnn_cars/screen.json | best flat Hys_eff | 2.00 | 1.00 |  |  |
| dirgnn_cars/screen.json | best flat problems/run | 2.66 | 10.51 |  |  |
| dirgnn_cars/screen.json | best flat HO/run | 105.65 | 121.15 |  |  |
| dirgnn_cars/screen.json | best flat too-late/run | 1.52 | 4.75 |  |  |
| dirgnn_cars/screen.json | best flat too-early/run | 0.00 | 0.49 |  |  |
| dirgnn_cars/screen.json | gate (directed - common) | -0.08 [-0.70, +0.54] | +0.38 [-0.20, +0.96] | n.s. -> n.s. | yes |
| dirgnn_cars/screen.json | per-edge headroom | -0.36 [-1.05, +0.33] | +0.98 [-0.09, +2.05] | n.s. -> n.s. | yes |
| dirgnn_fading/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 1.56 | pending |  |  |
| dirgnn_fading/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 1.49 | pending |  |  |
| dirgnn_fading/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_fading/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 45.00 | pending |  |  |
| dirgnn_fading/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | +0.02 [+0.01, +0.03] | pending | above -> None |  |
| dirgnn_fading/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | +0.02 [+0.01, +0.03] | pending | above -> None |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 0.77 | pending |  |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.63 | pending |  |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 57.78 | pending |  |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.01] | pending | above -> None |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 0.78 | pending |  |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 0.63 | pending |  |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 57.51 | pending |  |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | +0.00 [+0.00, +0.01] | pending | above -> None |  |
| dirgnn_fading/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_fading/screen.json | calibration ratio, hotspot Set 2 | 5.02 | 6.70 |  |  |
| dirgnn_fading/screen.json | calibration ratio, macro-only Set 3 | 7.60 | 10.14 |  |  |
| dirgnn_fading/screen.json | best flat Hys_eff | 2.00 | 2.00 |  |  |
| dirgnn_fading/screen.json | best flat problems/run | 0.65 | 2.01 |  |  |
| dirgnn_fading/screen.json | best flat HO/run | 58.84 | 56.65 |  |  |
| dirgnn_fading/screen.json | best flat too-late/run | 0.51 | 1.81 |  |  |
| dirgnn_fading/screen.json | best flat too-early/run | 0.00 | 0.06 |  |  |
| dirgnn_fading/screen.json | gate (directed - common) | +0.08 [-0.10, +0.26] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_fading/screen.json | per-edge headroom | +0.20 [-0.12, +0.52] | +0.52 [+0.10, +0.94] | n.s. -> above | NO |
| dirgnn_fading_2rx/screen.json | calibration ratio, hotspot Set 2 | 2.92 | 3.90 |  |  |
| dirgnn_fading_2rx/screen.json | calibration ratio, macro-only Set 3 | 4.42 | 5.91 |  |  |
| dirgnn_fading_2rx/screen.json | best flat Hys_eff | 2.00 | 2.00 |  |  |
| dirgnn_fading_2rx/screen.json | best flat problems/run | 0.38 | 1.32 |  |  |
| dirgnn_fading_2rx/screen.json | best flat HO/run | 51.42 | 50.33 |  |  |
| dirgnn_fading_2rx/screen.json | best flat too-late/run | 0.38 | 1.28 |  |  |
| dirgnn_fading_2rx/screen.json | best flat too-early/run | 0.00 | 0.02 |  |  |
| dirgnn_fading_2rx/screen.json | gate (directed - common) | +0.08 [-0.06, +0.22] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_fading_2rx/screen.json | per-edge headroom | +0.06 [-0.01, +0.13] | -0.02 [-0.15, +0.11] | n.s. -> n.s. | yes |
| dirgnn_fading_epa/screen.json | calibration ratio, hotspot Set 2 | 11.48 | 14.31 |  |  |
| dirgnn_fading_epa/screen.json | calibration ratio, macro-only Set 3 | 17.40 | 21.68 |  |  |
| dirgnn_fading_epa/screen.json | best flat Hys_eff | 3.00 | 3.00 |  |  |
| dirgnn_fading_epa/screen.json | best flat problems/run | 2.17 | 6.02 |  |  |
| dirgnn_fading_epa/screen.json | best flat HO/run | 62.61 | 49.47 |  |  |
| dirgnn_fading_epa/screen.json | best flat too-late/run | 1.47 | 5.72 |  |  |
| dirgnn_fading_epa/screen.json | best flat too-early/run | 0.00 | 0.02 |  |  |
| dirgnn_fading_epa/screen.json | gate (directed - common) | pending | +0.12 [-0.15, +0.39] | None -> n.s. |  |
| dirgnn_fading_epa/screen.json | per-edge headroom | +0.62 [-0.02, +1.26] | +1.26 [+0.62, +1.90] | n.s. -> above | NO |
| dirgnn_fading_lognormal/screen.json | calibration ratio, hotspot Set 2 | 4.44 | 6.13 |  |  |
| dirgnn_fading_lognormal/screen.json | calibration ratio, macro-only Set 3 | 6.73 | 9.29 |  |  |
| dirgnn_fading_lognormal/screen.json | best flat Hys_eff | 2.00 | 2.00 |  |  |
| dirgnn_fading_lognormal/screen.json | best flat problems/run | 0.59 | 1.75 |  |  |
| dirgnn_fading_lognormal/screen.json | best flat HO/run | 58.63 | 56.79 |  |  |
| dirgnn_fading_lognormal/screen.json | best flat too-late/run | 0.47 | 1.61 |  |  |
| dirgnn_fading_lognormal/screen.json | best flat too-early/run | 0.00 | 0.02 |  |  |
| dirgnn_fading_lognormal/screen.json | gate (directed - common) | pending | +0.14 [-0.18, +0.46] | None -> n.s. |  |
| dirgnn_fading_lognormal/screen.json | per-edge headroom | +0.12 [-0.05, +0.29] | +0.18 [+0.01, +0.35] | n.s. -> above | NO |
| dirgnn_flow/screen.json | calibration ratio, hotspot Set 2 | 0.98 | 1.49 |  |  |
| dirgnn_flow/screen.json | calibration ratio, macro-only Set 3 | 1.49 | 2.25 |  |  |
| dirgnn_flow/screen.json | best flat Hys_eff | 1.00 | 1.00 |  |  |
| dirgnn_flow/screen.json | best flat problems/run | 0.03 | 0.05 |  |  |
| dirgnn_flow/screen.json | best flat HO/run | 62.44 | 62.42 |  |  |
| dirgnn_flow/screen.json | best flat too-late/run | 0.01 | 0.03 |  |  |
| dirgnn_flow/screen.json | best flat too-early/run | 0.00 | 0.00 |  |  |
| dirgnn_flow/screen.json | gate (directed - common) | -0.02 [-0.07, +0.03] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_flow/screen.json | per-edge headroom | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_hotspot/screen.json | calibration ratio, hotspot Set 2 | 1.10 | 1.69 |  |  |
| dirgnn_hotspot/screen.json | calibration ratio, macro-only Set 3 | 1.66 | 2.56 |  |  |
| dirgnn_hotspot/screen.json | best flat Hys_eff | 1.00 | 1.00 |  |  |
| dirgnn_hotspot/screen.json | best flat problems/run | 0.06 | 0.10 |  |  |
| dirgnn_hotspot/screen.json | best flat HO/run | 68.39 | 68.34 |  |  |
| dirgnn_hotspot/screen.json | best flat too-late/run | 0.03 | 0.04 |  |  |
| dirgnn_hotspot/screen.json | best flat too-early/run | 0.00 | 0.00 |  |  |
| dirgnn_hotspot/screen.json | gate (directed - common) | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_hotspot/screen.json | per-edge headroom | +0.00 [+0.00, +0.00] | -0.02 [-0.07, +0.03] | n.s. -> n.s. | yes |
| dirgnn_hotspot_admission/screen.json | calibration ratio, hotspot Set 2 | 1.52 | 2.24 |  |  |
| dirgnn_hotspot_admission/screen.json | calibration ratio, macro-only Set 3 | 2.30 | 3.39 |  |  |
| dirgnn_hotspot_admission/screen.json | best flat Hys_eff | 1.00 | 1.00 |  |  |
| dirgnn_hotspot_admission/screen.json | best flat problems/run | 0.29 | 0.43 |  |  |
| dirgnn_hotspot_admission/screen.json | best flat HO/run | 40.52 | 40.33 |  |  |
| dirgnn_hotspot_admission/screen.json | best flat too-late/run | 0.28 | 0.41 |  |  |
| dirgnn_hotspot_admission/screen.json | best flat too-early/run | 0.00 | 0.00 |  |  |
| dirgnn_hotspot_admission/screen.json | gate (directed - common) | +0.04 [-0.07, +0.15] | +0.06 [-0.04, +0.16] | n.s. -> n.s. | yes |
| dirgnn_hotspot_admission/screen.json | per-edge headroom | -0.02 [-0.07, +0.03] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_meas/screen.json | calibration ratio, hotspot Set 2 | 0.68 | 1.00 |  |  |
| dirgnn_meas/screen.json | calibration ratio, macro-only Set 3 | 1.02 | 1.51 |  |  |
| dirgnn_meas/screen.json | best flat Hys_eff | 3.00 | 3.00 |  |  |
| dirgnn_meas/screen.json | best flat problems/run | 0.44 | 0.78 |  |  |
| dirgnn_meas/screen.json | best flat HO/run | 47.20 | 46.81 |  |  |
| dirgnn_meas/screen.json | best flat too-late/run | 0.43 | 0.77 |  |  |
| dirgnn_meas/screen.json | best flat too-early/run | 0.00 | 0.00 |  |  |
| dirgnn_meas/screen.json | gate (directed - common) | +0.20 [-0.12, +0.52] | +0.04 [-0.16, +0.24] | n.s. -> n.s. | yes |
| dirgnn_meas/screen.json | per-edge headroom | +0.08 [-0.07, +0.23] | +0.16 [-0.02, +0.34] | n.s. -> n.s. | yes |
| dirgnn_pc_sitecorr/asymmetry.json | share > 3 dB | 0.33 | 0.33 |  |  |
| dirgnn_pc_sitecorr/asymmetry.json | mean abs gap dB | 1.85 | 1.85 |  |  |
| dirgnn_pc_sitecorr/asymmetry.json | signed gap dB | -1.15 [-1.88, -0.43] | -1.15 [-1.88, -0.43] | below -> below | yes |
| dirgnn_umi/screen.json | calibration ratio, hotspot Set 2 | 3.41 | 6.23 |  |  |
| dirgnn_umi/screen.json | calibration ratio, macro-only Set 3 | 5.17 | 9.43 |  |  |
| dirgnn_umi/screen.json | best flat Hys_eff | 2.00 | 1.00 |  |  |
| dirgnn_umi/screen.json | best flat problems/run | 1.90 | 3.84 |  |  |
| dirgnn_umi/screen.json | best flat HO/run | 141.34 | 180.32 |  |  |
| dirgnn_umi/screen.json | best flat too-late/run | 1.83 | 1.33 |  |  |
| dirgnn_umi/screen.json | best flat too-early/run | 0.00 | 0.13 |  |  |
| dirgnn_umi/screen.json | gate (directed - common) | +0.14 [-0.18, +0.46] | -0.02 [-0.07, +0.03] | n.s. -> n.s. | yes |
| dirgnn_umi/screen.json | per-edge headroom | -0.04 [-0.20, +0.12] | +0.56 [+0.19, +0.93] | n.s. -> above | NO |
| dirgnn_umi_load70/screen.json | calibration ratio, hotspot Set 2 | 1.43 | 3.19 |  |  |
| dirgnn_umi_load70/screen.json | calibration ratio, macro-only Set 3 | 2.17 | 4.84 |  |  |
| dirgnn_umi_load70/screen.json | best flat Hys_eff | 2.00 | 2.00 |  |  |
| dirgnn_umi_load70/screen.json | best flat problems/run | 0.47 | 2.01 |  |  |
| dirgnn_umi_load70/screen.json | best flat HO/run | 142.96 | 140.99 |  |  |
| dirgnn_umi_load70/screen.json | best flat too-late/run | 0.40 | 1.63 |  |  |
| dirgnn_umi_load70/screen.json | best flat too-early/run | 0.00 | 0.05 |  |  |
| dirgnn_umi_load70/screen.json | gate (directed - common) | +0.08 [-0.10, +0.26] | +0.14 [-0.23, +0.51] | n.s. -> n.s. | yes |
| dirgnn_umi_load70/screen.json | per-edge headroom | +0.06 [-0.04, +0.16] | +0.08 [-0.09, +0.25] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_bounce/screen.json | calibration ratio, hotspot Set 2 | 3.65 | 6.16 |  |  |
| dirgnn_umi_meas_bounce/screen.json | calibration ratio, macro-only Set 3 | 5.53 | 9.33 |  |  |
| dirgnn_umi_meas_bounce/screen.json | best flat Hys_eff | 2.00 | 2.00 |  |  |
| dirgnn_umi_meas_bounce/screen.json | best flat problems/run | 5.41 | 10.36 |  |  |
| dirgnn_umi_meas_bounce/screen.json | best flat HO/run | 180.17 | 173.57 |  |  |
| dirgnn_umi_meas_bounce/screen.json | best flat too-late/run | 3.23 | 6.33 |  |  |
| dirgnn_umi_meas_bounce/screen.json | best flat too-early/run | 0.00 | 0.51 |  |  |
| dirgnn_umi_meas_bounce/screen.json | gate (directed - common) | +0.44 [-0.56, +1.44] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_bounce/screen.json | per-edge headroom | +0.78 [+0.27, +1.29] | +2.00 [+0.81, +3.19] | above -> above | yes |
| dirgnn_umi_meas_fading/asymmetry.json | share > 3 dB | 0.00 | 0.00 |  |  |
| dirgnn_umi_meas_fading/asymmetry.json | mean abs gap dB | 0.64 | 0.64 |  |  |
| dirgnn_umi_meas_fading/asymmetry.json | signed gap dB | +0.01 [-0.09, +0.11] | +0.02 [-0.08, +0.12] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_fading/screen.json | calibration ratio, hotspot Set 2 | 7.08 | 10.24 |  |  |
| dirgnn_umi_meas_fading/screen.json | calibration ratio, macro-only Set 3 | 10.72 | 15.51 |  |  |
| dirgnn_umi_meas_fading/screen.json | best flat Hys_eff | 3.00 | 2.00 |  |  |
| dirgnn_umi_meas_fading/screen.json | best flat problems/run | 10.69 | 22.76 |  |  |
| dirgnn_umi_meas_fading/screen.json | best flat HO/run | 145.59 | 179.01 |  |  |
| dirgnn_umi_meas_fading/screen.json | best flat too-late/run | 9.92 | 12.10 |  |  |
| dirgnn_umi_meas_fading/screen.json | best flat too-early/run | 0.00 | 1.44 |  |  |
| dirgnn_umi_meas_fading/screen.json | gate (directed - common) | +1.38 [-0.21, +2.97] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_fading/screen.json | per-edge headroom | +0.20 [-0.65, +1.05] | +2.90 [+1.59, +4.21] | n.s. -> above | NO |
| dirgnn_umi_meas_fading_2rx/asymmetry.json | share > 3 dB | 0.00 | 0.00 |  |  |
| dirgnn_umi_meas_fading_2rx/asymmetry.json | mean abs gap dB | 0.59 | 0.59 |  |  |
| dirgnn_umi_meas_fading_2rx/asymmetry.json | signed gap dB | -0.01 [-0.11, +0.08] | -0.01 [-0.10, +0.08] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_fading_2rx/screen.json | calibration ratio, hotspot Set 2 | 5.31 | 8.14 |  |  |
| dirgnn_umi_meas_fading_2rx/screen.json | calibration ratio, macro-only Set 3 | 8.04 | 12.33 |  |  |
| dirgnn_umi_meas_fading_2rx/screen.json | best flat Hys_eff | 2.00 | 2.00 |  |  |
| dirgnn_umi_meas_fading_2rx/screen.json | best flat problems/run | 8.03 | 16.57 |  |  |
| dirgnn_umi_meas_fading_2rx/screen.json | best flat HO/run | 184.91 | 173.73 |  |  |
| dirgnn_umi_meas_fading_2rx/screen.json | best flat too-late/run | 3.54 | 9.45 |  |  |
| dirgnn_umi_meas_fading_2rx/screen.json | best flat too-early/run | 0.00 | 0.92 |  |  |
| dirgnn_umi_meas_fading_2rx/screen.json | gate (directed - common) | +0.64 [-0.43, +1.71] | +0.70 [-0.36, +1.76] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_fading_2rx/screen.json | per-edge headroom | +0.76 [-0.07, +1.59] | +2.70 [+2.08, +3.32] | n.s. -> above | NO |
| dirgnn_umi_meas_legacy/asymmetry.json | share > 3 dB | 0.00 | 0.00 |  |  |
| dirgnn_umi_meas_legacy/asymmetry.json | mean abs gap dB | 0.60 | 0.60 |  |  |
| dirgnn_umi_meas_legacy/asymmetry.json | signed gap dB | -0.03 [-0.13, +0.06] | -0.04 [-0.14, +0.05] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load50/asymmetry.json | share > 3 dB | 0.12 | 0.12 |  |  |
| dirgnn_umi_meas_load50/asymmetry.json | mean abs gap dB | 1.68 | 1.67 |  |  |
| dirgnn_umi_meas_load50/asymmetry.json | signed gap dB | -1.08 [-1.35, -0.81] | -1.08 [-1.36, -0.81] | below -> below | yes |
| dirgnn_umi_meas_load50/screen.json | calibration ratio, hotspot Set 2 | 0.71 | 1.71 |  |  |
| dirgnn_umi_meas_load50/screen.json | calibration ratio, macro-only Set 3 | 1.07 | 2.59 |  |  |
| dirgnn_umi_meas_load50/screen.json | best flat Hys_eff | 3.00 | 3.00 |  |  |
| dirgnn_umi_meas_load50/screen.json | best flat problems/run | 0.68 | 2.44 |  |  |
| dirgnn_umi_meas_load50/screen.json | best flat HO/run | 141.09 | 138.98 |  |  |
| dirgnn_umi_meas_load50/screen.json | best flat too-late/run | 0.49 | 1.91 |  |  |
| dirgnn_umi_meas_load50/screen.json | best flat too-early/run | 0.00 | 0.10 |  |  |
| dirgnn_umi_meas_load50/screen.json | gate (directed - common) | +0.02 [-0.03, +0.07] | +0.00 [-0.36, +0.36] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load50/screen.json | per-edge headroom | +0.06 [-0.01, +0.13] | +0.10 [-0.05, +0.25] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70/asymmetry.json | share > 3 dB | 0.11 | 0.11 |  |  |
| dirgnn_umi_meas_load70/asymmetry.json | mean abs gap dB | 1.35 | 1.36 |  |  |
| dirgnn_umi_meas_load70/asymmetry.json | signed gap dB | -0.86 [-1.11, -0.61] | -0.86 [-1.11, -0.61] | below -> below | yes |
| dirgnn_umi_meas_load70/direct_search.json | minus common (problems) | -0.05 [-0.34, +0.24] | +0.93 [+0.26, +1.59] | n.s. -> above | NO |
| dirgnn_umi_meas_load70/direct_search.json | minus own front | -0.04 [-0.21, +0.13] | +0.66 [-0.01, +1.32] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70/direct_search.json | minus common (ping_pong) | +0.10 [-0.03, +0.23] | +0.68 [-0.03, +1.38] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70/direct_search.json | minus common (handovers) | +2.65 [+0.66, +4.64] | +1.15 [-1.34, +3.64] | above -> n.s. | NO |
| dirgnn_umi_meas_load70/per_cell_column.json | minus common (problems) | -0.08 [-0.40, +0.24] | +0.36 [-0.11, +0.83] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70/per_cell_column.json | minus own front | +0.35 [-0.05, +0.74] | +0.47 [-0.03, +0.98] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70/per_cell_column.json | minus common (ping_pong) | +0.04 [-0.43, +0.51] | -0.50 [-0.89, -0.11] | n.s. -> below | NO |
| dirgnn_umi_meas_load70/per_cell_column.json | minus common (handovers) | +2.56 [-6.53, +11.65] | -10.52 [-14.16, -6.88] | n.s. -> below | NO |
| dirgnn_umi_meas_load70/per_cell_row.json | minus common (problems) | -0.02 [-0.29, +0.25] | +0.56 [+0.02, +1.10] | n.s. -> above | NO |
| dirgnn_umi_meas_load70/per_cell_row.json | minus own front | +0.28 [-0.03, +0.59] | +0.70 [+0.32, +1.07] | n.s. -> above | NO |
| dirgnn_umi_meas_load70/per_cell_row.json | minus common (ping_pong) | -0.02 [-0.32, +0.28] | -0.60 [-0.94, -0.26] | n.s. -> below | NO |
| dirgnn_umi_meas_load70/per_cell_row.json | minus common (handovers) | +1.74 [-5.53, +9.01] | -10.48 [-14.80, -6.16] | n.s. -> below | NO |
| dirgnn_umi_meas_load70/screen.json | calibration ratio, hotspot Set 2 | 1.66 | 3.34 |  |  |
| dirgnn_umi_meas_load70/screen.json | calibration ratio, macro-only Set 3 | 2.52 | 5.05 |  |  |
| dirgnn_umi_meas_load70/screen.json | best flat Hys_eff | 3.00 | 2.00 |  |  |
| dirgnn_umi_meas_load70/screen.json | best flat problems/run | 2.53 | 4.83 |  |  |
| dirgnn_umi_meas_load70/screen.json | best flat HO/run | 138.96 | 174.19 |  |  |
| dirgnn_umi_meas_load70/screen.json | best flat too-late/run | 2.33 | 1.83 |  |  |
| dirgnn_umi_meas_load70/screen.json | best flat too-early/run | 0.00 | 0.14 |  |  |
| dirgnn_umi_meas_load70/screen.json | gate (directed - common) | +0.64 [-0.15, +1.43] | +0.38 [-0.34, +1.10] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70/screen.json | per-edge headroom | +0.40 [+0.16, +0.64] | +1.12 [+0.43, +1.81] | above -> above | yes |
| dirgnn_umi_meas_load70_disperse/asymmetry.json | share > 3 dB | 0.14 | 0.14 |  |  |
| dirgnn_umi_meas_load70_disperse/asymmetry.json | mean abs gap dB | 1.39 | 1.40 |  |  |
| dirgnn_umi_meas_load70_disperse/asymmetry.json | signed gap dB | -0.93 [-1.17, -0.69] | -0.93 [-1.17, -0.69] | below -> below | yes |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 2.85 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 2.28 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 161.05 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (problem rate) | +0.02 [+0.01, +0.03] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus flat front at equal HO | +0.20 [-0.12, +0.53] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 2 s) | +0.02 [+0.01, +0.03] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 5 s) | +0.02 [+0.01, +0.03] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 0.1) | +0.03 [+0.02, +0.04] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 2) | +0.02 [-0.00, +0.04] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 2.52 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 1.47 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 173.99 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.01 [-0.02, -0.00] | pending | below -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.01 [-0.02, -0.00] | pending | below -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | +0.37 [+0.02, +0.73] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.02 [+0.00, +0.04] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.63 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.94 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 164.15 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.01 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.01 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.02 [+0.01, +0.03] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus flat front at equal HO | +0.15 [-0.04, +0.34] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.02 [+0.01, +0.03] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.02 [+0.01, +0.03] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.02 [+0.01, +0.03] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.02 [-0.00, +0.03] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 2.39 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 1.74 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 166.26 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.01 [-0.02, -0.00] | pending | below -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.01 [-0.02, -0.00] | pending | below -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | +0.16 [-0.10, +0.43] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.01, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.01, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 2.39 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 1.35 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 174.61 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.01 [-0.02, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.01 [-0.02, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | +0.14 [-0.21, +0.48] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.00, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.02 [+0.00, +0.03] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.64 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 2.01 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 164.17 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.01 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.01 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.02 [+0.01, +0.03] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus flat front at equal HO | +0.15 [-0.05, +0.36] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.02 [+0.01, +0.03] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.02 [+0.01, +0.03] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.02 [+0.01, +0.03] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.01, +0.03] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 2.38 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 1.73 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 164.94 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.01 [-0.03, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.01 [-0.03, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | +0.03 [-0.23, +0.29] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.00, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 2.39 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 1.52 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 170.51 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.01 [-0.02, -0.00] | pending | below -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.01 [-0.02, -0.00] | pending | below -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | +0.23 [-0.07, +0.52] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.00, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.00, +0.03] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.47 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.66 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 169.55 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.01 [-0.02, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.01 [-0.02, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.01 [+0.01, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus flat front at equal HO | +0.12 [-0.08, +0.32] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.01 [+0.01, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.01 [+0.01, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.00, +0.03] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 2.42 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 1.79 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 166.68 | pending |  |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.01 [-0.03, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.01 [-0.03, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | +0.16 [-0.12, +0.44] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.02 [+0.01, +0.03] | pending | above -> None |  |
| dirgnn_umi_meas_load70_disperse/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.01, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_disperse/screen.json | calibration ratio, hotspot Set 2 | 1.57 | 3.39 |  |  |
| dirgnn_umi_meas_load70_disperse/screen.json | calibration ratio, macro-only Set 3 | 2.38 | 5.14 |  |  |
| dirgnn_umi_meas_load70_disperse/screen.json | best flat Hys_eff | 3.00 | 2.00 |  |  |
| dirgnn_umi_meas_load70_disperse/screen.json | best flat problems/run | 2.86 | 5.36 |  |  |
| dirgnn_umi_meas_load70_disperse/screen.json | best flat HO/run | 155.27 | 194.07 |  |  |
| dirgnn_umi_meas_load70_disperse/screen.json | best flat too-late/run | 2.59 | 2.25 |  |  |
| dirgnn_umi_meas_load70_disperse/screen.json | best flat too-early/run | 0.00 | 0.27 |  |  |
| dirgnn_umi_meas_load70_disperse/screen.json | gate (directed - common) | -0.02 [-0.45, +0.41] | +0.62 [-0.97, +2.21] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_disperse/screen.json | per-edge headroom | +0.04 [-0.20, +0.28] | +0.84 [+0.18, +1.50] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_flow50/asymmetry.json | share > 3 dB | 0.13 | 0.13 |  |  |
| dirgnn_umi_meas_load70_flow50/asymmetry.json | mean abs gap dB | 1.41 | 1.40 |  |  |
| dirgnn_umi_meas_load70_flow50/asymmetry.json | signed gap dB | -0.96 [-1.20, -0.72] | -0.97 [-1.21, -0.74] | below -> below | yes |
| dirgnn_umi_meas_load70_flow50/screen.json | calibration ratio, hotspot Set 2 | 1.69 | 3.34 |  |  |
| dirgnn_umi_meas_load70_flow50/screen.json | calibration ratio, macro-only Set 3 | 2.57 | 5.06 |  |  |
| dirgnn_umi_meas_load70_flow50/screen.json | best flat Hys_eff | 3.00 | 2.00 |  |  |
| dirgnn_umi_meas_load70_flow50/screen.json | best flat problems/run | 2.63 | 5.10 |  |  |
| dirgnn_umi_meas_load70_flow50/screen.json | best flat HO/run | 140.85 | 178.56 |  |  |
| dirgnn_umi_meas_load70_flow50/screen.json | best flat too-late/run | 2.48 | 1.78 |  |  |
| dirgnn_umi_meas_load70_flow50/screen.json | best flat too-early/run | 0.00 | 0.21 |  |  |
| dirgnn_umi_meas_load70_flow50/screen.json | gate (directed - common) | -0.12 [-0.63, +0.39] | +0.38 [-0.24, +1.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_flow50/screen.json | per-edge headroom | -0.04 [-0.35, +0.27] | +0.74 [+0.34, +1.14] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_gather/asymmetry.json | share > 3 dB | 0.11 | 0.11 |  |  |
| dirgnn_umi_meas_load70_gather/asymmetry.json | mean abs gap dB | 1.43 | 1.44 |  |  |
| dirgnn_umi_meas_load70_gather/asymmetry.json | signed gap dB | -0.93 [-1.17, -0.69] | -0.93 [-1.17, -0.69] | below -> below | yes |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 2.60 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 2.12 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 145.44 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (problem rate) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus flat front at equal HO | +0.15 [-0.18, +0.47] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 2 s) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 5 s) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 0.1) | +0.02 [+0.01, +0.03] | pending | above -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.01, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 2.33 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 1.50 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 153.93 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.01 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.01 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.01 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | +0.04 [-0.11, +0.18] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.01 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.01 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.01, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.01, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.43 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.86 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 149.03 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.01 [+0.00, +0.01] | pending | above -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus flat front at equal HO | +0.07 [-0.07, +0.20] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.01 [+0.00, +0.01] | pending | above -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.01 [+0.00, +0.01] | pending | above -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.00, +0.03] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.01, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 2.27 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 1.68 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 151.53 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.01 [-0.02, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.01 [-0.02, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -0.00 [-0.37, +0.36] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.00, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 2.21 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 1.34 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 157.18 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.01 [-0.01, -0.00] | pending | below -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.01 [-0.01, -0.00] | pending | below -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -0.05 [-0.24, +0.14] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.01, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.28 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.60 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 152.43 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.01 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.01 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus flat front at equal HO | -0.07 [-0.18, +0.05] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.01, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 2.30 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 1.74 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 151.35 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.01 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.01 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | +0.04 [-0.24, +0.31] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 2.03 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 1.10 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 159.40 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.01 [-0.02, -0.00] | pending | below -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.01 [-0.02, -0.00] | pending | below -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | -0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -0.21 [-0.54, +0.12] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | -0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | -0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | -0.00 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.35 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.82 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 149.61 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.01 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus flat front at equal HO | -0.00 [-0.23, +0.22] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.01 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.01 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.00, +0.03] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 2.28 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 1.70 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 151.74 | pending |  |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.01 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.01 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | +0.02 [-0.31, +0.35] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.00, +0.02] | pending | above -> None |  |
| dirgnn_umi_meas_load70_gather/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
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
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 2.27 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 1.90 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 155.33 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (problem rate) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus flat front at equal HO | -0.08 [-0.18, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 2 s) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 5 s) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [+0.00, +0.03] | pending | above -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 2) | -0.01 [-0.02, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 2.27 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 1.40 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 163.12 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.00 [-0.02, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.00 [-0.02, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -0.11 [-0.38, +0.15] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.01, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.01, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.26 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.73 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 157.09 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.01 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.01 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus flat front at equal HO | -0.14 [-0.38, +0.10] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.00, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.01 [-0.03, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 2.28 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 1.54 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 159.62 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -0.24 [-0.54, +0.05] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.01, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 2.13 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 1.50 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 161.31 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | -0.01 [-0.02, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | -0.01 [-0.02, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | -0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | -0.19 [-0.51, +0.12] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | -0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | -0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.01, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | -0.01 [-0.02, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.26 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.76 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 157.34 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.01 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.01 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus flat front at equal HO | -0.07 [-0.21, +0.08] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.00, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.01 [-0.02, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 2.33 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 1.38 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 164.37 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.00 [-0.02, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.00 [-0.02, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | +0.09 [-0.32, +0.49] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/no_mp_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.01, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 2.46 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 1.47 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 164.08 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.01 [-0.00, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus flat front at equal HO | +0.06 [-0.32, +0.44] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.01 [-0.00, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.01 [-0.00, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.01, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.01, +0.03] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 2.31 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 1.63 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 159.19 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus flat front at equal HO | -0.08 [-0.21, +0.05] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | +0.01 [-0.01, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | -0.00 [-0.02, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 2.43 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 1.44 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 164.15 | pending |  |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | -0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | -0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.01 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus flat front at equal HO | -0.02 [-0.39, +0.36] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.01 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.01 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.01, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.00, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_hotspot/screen.json | calibration ratio, hotspot Set 2 | 1.65 | 3.47 |  |  |
| dirgnn_umi_meas_load70_hotspot/screen.json | calibration ratio, macro-only Set 3 | 2.49 | 5.25 |  |  |
| dirgnn_umi_meas_load70_hotspot/screen.json | best flat Hys_eff | 3.00 | 2.00 |  |  |
| dirgnn_umi_meas_load70_hotspot/screen.json | best flat problems/run | 2.46 | 5.09 |  |  |
| dirgnn_umi_meas_load70_hotspot/screen.json | best flat HO/run | 151.68 | 190.13 |  |  |
| dirgnn_umi_meas_load70_hotspot/screen.json | best flat too-late/run | 2.28 | 1.83 |  |  |
| dirgnn_umi_meas_load70_hotspot/screen.json | best flat too-early/run | 0.00 | 0.22 |  |  |
| dirgnn_umi_meas_load70_hotspot/screen.json | gate (directed - common) | -0.26 [-0.58, +0.06] | -0.52 [-1.41, +0.37] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot/screen.json | per-edge headroom | +0.10 [-0.14, +0.34] | +0.58 [-0.37, +1.53] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot1/asymmetry.json | share > 3 dB | 0.14 | 0.14 |  |  |
| dirgnn_umi_meas_load70_hotspot1/asymmetry.json | mean abs gap dB | 1.49 | 1.49 |  |  |
| dirgnn_umi_meas_load70_hotspot1/asymmetry.json | signed gap dB | -1.08 [-1.35, -0.80] | -1.08 [-1.35, -0.81] | below -> below | yes |
| dirgnn_umi_meas_load70_hotspot1/screen.json | calibration ratio, hotspot Set 2 | 1.76 | 3.66 |  |  |
| dirgnn_umi_meas_load70_hotspot1/screen.json | calibration ratio, macro-only Set 3 | 2.67 | 5.54 |  |  |
| dirgnn_umi_meas_load70_hotspot1/screen.json | best flat Hys_eff | 3.00 | 2.00 |  |  |
| dirgnn_umi_meas_load70_hotspot1/screen.json | best flat problems/run | 2.93 | 5.77 |  |  |
| dirgnn_umi_meas_load70_hotspot1/screen.json | best flat HO/run | 155.68 | 195.58 |  |  |
| dirgnn_umi_meas_load70_hotspot1/screen.json | best flat too-late/run | 2.68 | 2.38 |  |  |
| dirgnn_umi_meas_load70_hotspot1/screen.json | best flat too-early/run | 0.00 | 0.28 |  |  |
| dirgnn_umi_meas_load70_hotspot1/screen.json | gate (directed - common) | +0.64 [-0.12, +1.40] | +0.34 [-0.08, +0.76] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_hotspot1/screen.json | per-edge headroom | +0.40 [-0.00, +0.80] | +0.68 [+0.23, +1.13] | n.s. -> above | NO |
| dirgnn_umi_meas_load70_power/asymmetry.json | share > 3 dB | 0.09 | 0.09 |  |  |
| dirgnn_umi_meas_load70_power/asymmetry.json | mean abs gap dB | 1.23 | 1.23 |  |  |
| dirgnn_umi_meas_load70_power/asymmetry.json | signed gap dB | -0.73 [-0.93, -0.52] | -0.72 [-0.92, -0.51] | below -> below | yes |
| dirgnn_umi_meas_load70_power/screen.json | calibration ratio, hotspot Set 2 | 1.67 | 3.33 |  |  |
| dirgnn_umi_meas_load70_power/screen.json | calibration ratio, macro-only Set 3 | 2.53 | 5.05 |  |  |
| dirgnn_umi_meas_load70_power/screen.json | best flat Hys_eff | 3.00 | 2.00 |  |  |
| dirgnn_umi_meas_load70_power/screen.json | best flat problems/run | 2.56 | 4.57 |  |  |
| dirgnn_umi_meas_load70_power/screen.json | best flat HO/run | 138.56 | 175.38 |  |  |
| dirgnn_umi_meas_load70_power/screen.json | best flat too-late/run | 2.37 | 1.84 |  |  |
| dirgnn_umi_meas_load70_power/screen.json | best flat too-early/run | 0.00 | 0.14 |  |  |
| dirgnn_umi_meas_load70_power/screen.json | gate (directed - common) | -0.04 [-0.13, +0.05] | -0.04 [-0.45, +0.37] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_power/screen.json | per-edge headroom | +0.38 [+0.15, +0.61] | +1.24 [+0.59, +1.89] | above -> above | yes |
| dirgnn_umi_meas_load70_sinr/asymmetry.json | share > 3 dB | 0.01 | 0.01 |  |  |
| dirgnn_umi_meas_load70_sinr/asymmetry.json | mean abs gap dB | 0.69 | 0.69 |  |  |
| dirgnn_umi_meas_load70_sinr/asymmetry.json | signed gap dB | -0.24 [-0.36, -0.11] | -0.23 [-0.36, -0.11] | below -> below | yes |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN problems/run | 1.24 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_late/run | 0.75 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | Dir-GNN handovers/run | 146.05 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common (problem rate) | -0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_graph (problem rate) | -0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (problem rate) | -0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 2 s) | -0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (window 5 s) | -0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 0.1) | -0.00 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_eq8_eta100_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN problems/run | 1.39 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_late/run | 0.79 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | Dir-GNN handovers/run | 146.52 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common (problem rate) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 0.1) | -0.00 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_backoff3_lam1 | minus common_fine (ping-pong weight 2) | +0.01 [-0.00, +0.02] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 1.32 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.82 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 145.36 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common (problem rate) | +0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | -0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN problems/run | 1.32 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_late/run | 0.92 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | Dir-GNN handovers/run | 141.23 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common (problem rate) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_graph (problem rate) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (problem rate) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 2 s) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (window 5 s) | +0.00 [-0.00, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 0.1) | +0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.01, +0.01] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN problems/run | 1.24 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_late/run | 0.78 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN too_early/run | 0.00 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | Dir-GNN handovers/run | 144.68 | pending |  |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common (problem rate) | -0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_graph (problem rate) | -0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (problem rate) | -0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 2 s) | -0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (window 5 s) | -0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 0.1) | -0.00 [-0.01, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/graph_full/features_rsrq/closed_loop/undirected_iid_greedy_delta1_lam1 | minus common_fine (ping-pong weight 2) | +0.00 [-0.00, +0.00] | pending | n.s. -> None |  |
| dirgnn_umi_meas_load70_sinr/screen.json | calibration ratio, hotspot Set 2 | 0.61 | 1.59 |  |  |
| dirgnn_umi_meas_load70_sinr/screen.json | calibration ratio, macro-only Set 3 | 0.92 | 2.41 |  |  |
| dirgnn_umi_meas_load70_sinr/screen.json | best flat Hys_eff | 3.00 | 3.00 |  |  |
| dirgnn_umi_meas_load70_sinr/screen.json | best flat problems/run | 1.27 | 3.00 |  |  |
| dirgnn_umi_meas_load70_sinr/screen.json | best flat HO/run | 144.02 | 141.94 |  |  |
| dirgnn_umi_meas_load70_sinr/screen.json | best flat too-late/run | 0.89 | 2.12 |  |  |
| dirgnn_umi_meas_load70_sinr/screen.json | best flat too-early/run | 0.00 | 0.13 |  |  |
| dirgnn_umi_meas_load70_sinr/screen.json | gate (directed - common) | -0.04 [-0.20, +0.12] | +0.16 [-0.20, +0.52] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_sinr/screen.json | per-edge headroom | +0.08 [-0.04, +0.20] | +0.24 [-0.14, +0.62] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_speeds/asymmetry.json | share > 3 dB | 0.12 | 0.12 |  |  |
| dirgnn_umi_meas_load70_speeds/asymmetry.json | mean abs gap dB | 1.28 | 1.28 |  |  |
| dirgnn_umi_meas_load70_speeds/asymmetry.json | signed gap dB | -0.64 [-0.86, -0.41] | -0.63 [-0.85, -0.41] | below -> below | yes |
| dirgnn_umi_meas_load70_speeds/screen.json | calibration ratio, hotspot Set 2 | 1.65 | 3.45 |  |  |
| dirgnn_umi_meas_load70_speeds/screen.json | calibration ratio, macro-only Set 3 | 2.49 | 5.23 |  |  |
| dirgnn_umi_meas_load70_speeds/screen.json | best flat Hys_eff | 3.00 | 2.00 |  |  |
| dirgnn_umi_meas_load70_speeds/screen.json | best flat problems/run | 2.30 | 4.85 |  |  |
| dirgnn_umi_meas_load70_speeds/screen.json | best flat HO/run | 138.82 | 175.31 |  |  |
| dirgnn_umi_meas_load70_speeds/screen.json | best flat too-late/run | 2.07 | 1.89 |  |  |
| dirgnn_umi_meas_load70_speeds/screen.json | best flat too-early/run | 0.00 | 0.15 |  |  |
| dirgnn_umi_meas_load70_speeds/screen.json | gate (directed - common) | +0.08 [-0.10, +0.26] | +0.36 [-0.67, +1.39] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load70_speeds/screen.json | per-edge headroom | +0.20 [-0.04, +0.44] | +0.76 [+0.18, +1.34] | n.s. -> above | NO |
| dirgnn_umi_meas_load90/asymmetry.json | share > 3 dB | 0.10 | 0.10 |  |  |
| dirgnn_umi_meas_load90/asymmetry.json | mean abs gap dB | 1.17 | 1.17 |  |  |
| dirgnn_umi_meas_load90/asymmetry.json | signed gap dB | -0.69 [-0.92, -0.46] | -0.70 [-0.93, -0.46] | below -> below | yes |
| dirgnn_umi_meas_load90/screen.json | calibration ratio, hotspot Set 2 | 2.56 | 4.68 |  |  |
| dirgnn_umi_meas_load90/screen.json | calibration ratio, macro-only Set 3 | 3.88 | 7.09 |  |  |
| dirgnn_umi_meas_load90/screen.json | best flat Hys_eff | 2.00 | 2.00 |  |  |
| dirgnn_umi_meas_load90/screen.json | best flat problems/run | 3.69 | 6.94 |  |  |
| dirgnn_umi_meas_load90/screen.json | best flat HO/run | 175.85 | 171.44 |  |  |
| dirgnn_umi_meas_load90/screen.json | best flat too-late/run | 1.32 | 3.51 |  |  |
| dirgnn_umi_meas_load90/screen.json | best flat too-early/run | 0.00 | 0.30 |  |  |
| dirgnn_umi_meas_load90/screen.json | gate (directed - common) | +0.00 [+0.00, +0.00] | +0.60 [-0.33, +1.53] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load90/screen.json | per-edge headroom | +0.58 [+0.18, +0.98] | +1.90 [+1.04, +2.76] | above -> above | yes |
| dirgnn_umi_meas_load90_gather/asymmetry.json | share > 3 dB | 0.10 | 0.10 |  |  |
| dirgnn_umi_meas_load90_gather/asymmetry.json | mean abs gap dB | 1.26 | 1.26 |  |  |
| dirgnn_umi_meas_load90_gather/asymmetry.json | signed gap dB | -0.75 [-0.98, -0.52] | -0.75 [-0.98, -0.52] | below -> below | yes |
| dirgnn_umi_meas_load90_gather/screen.json | calibration ratio, hotspot Set 2 | 2.50 | 4.42 |  |  |
| dirgnn_umi_meas_load90_gather/screen.json | calibration ratio, macro-only Set 3 | 3.79 | 6.69 |  |  |
| dirgnn_umi_meas_load90_gather/screen.json | best flat Hys_eff | 2.00 | 2.00 |  |  |
| dirgnn_umi_meas_load90_gather/screen.json | best flat problems/run | 3.56 | 6.64 |  |  |
| dirgnn_umi_meas_load90_gather/screen.json | best flat HO/run | 179.45 | 175.45 |  |  |
| dirgnn_umi_meas_load90_gather/screen.json | best flat too-late/run | 1.21 | 3.20 |  |  |
| dirgnn_umi_meas_load90_gather/screen.json | best flat too-early/run | 0.00 | 0.29 |  |  |
| dirgnn_umi_meas_load90_gather/screen.json | gate (directed - common) | +0.28 [-0.15, +0.71] | +0.22 [-0.33, +0.77] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load90_gather/screen.json | per-edge headroom | +0.80 [+0.09, +1.51] | +1.52 [+0.78, +2.26] | above -> above | yes |
| dirgnn_umi_meas_load90_hotspot1/asymmetry.json | share > 3 dB | 0.11 | 0.12 |  |  |
| dirgnn_umi_meas_load90_hotspot1/asymmetry.json | mean abs gap dB | 1.36 | 1.36 |  |  |
| dirgnn_umi_meas_load90_hotspot1/asymmetry.json | signed gap dB | -0.97 [-1.24, -0.70] | -0.97 [-1.24, -0.70] | below -> below | yes |
| dirgnn_umi_meas_load90_hotspot1/screen.json | calibration ratio, hotspot Set 2 | 2.37 | 4.56 |  |  |
| dirgnn_umi_meas_load90_hotspot1/screen.json | calibration ratio, macro-only Set 3 | 3.58 | 6.91 |  |  |
| dirgnn_umi_meas_load90_hotspot1/screen.json | best flat Hys_eff | 2.00 | 2.00 |  |  |
| dirgnn_umi_meas_load90_hotspot1/screen.json | best flat problems/run | 3.79 | 6.88 |  |  |
| dirgnn_umi_meas_load90_hotspot1/screen.json | best flat HO/run | 198.25 | 194.04 |  |  |
| dirgnn_umi_meas_load90_hotspot1/screen.json | best flat too-late/run | 1.21 | 3.17 |  |  |
| dirgnn_umi_meas_load90_hotspot1/screen.json | best flat too-early/run | 0.00 | 0.36 |  |  |
| dirgnn_umi_meas_load90_hotspot1/screen.json | gate (directed - common) | +0.00 [+0.00, +0.00] | +0.10 [-0.29, +0.49] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_load90_hotspot1/screen.json | per-edge headroom | +0.34 [+0.02, +0.66] | +0.80 [+0.09, +1.51] | above -> above | yes |
| dirgnn_umi_meas_los/asymmetry.json | share > 3 dB | 0.07 | 0.07 |  |  |
| dirgnn_umi_meas_los/asymmetry.json | mean abs gap dB | 1.18 | 1.18 |  |  |
| dirgnn_umi_meas_los/asymmetry.json | signed gap dB | -0.01 [-0.25, +0.22] | -0.01 [-0.25, +0.22] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_los/screen.json | calibration ratio, hotspot Set 2 | 11.32 | 12.17 |  |  |
| dirgnn_umi_meas_los/screen.json | calibration ratio, macro-only Set 3 | 17.17 | 18.42 |  |  |
| dirgnn_umi_meas_los/screen.json | best flat Hys_eff | 3.00 | 3.00 |  |  |
| dirgnn_umi_meas_los/screen.json | best flat problems/run | 21.94 | 43.92 |  |  |
| dirgnn_umi_meas_los/screen.json | best flat HO/run | 116.32 | 82.47 |  |  |
| dirgnn_umi_meas_los/screen.json | best flat too-late/run | 18.35 | 36.33 |  |  |
| dirgnn_umi_meas_los/screen.json | best flat too-early/run | 0.00 | 4.57 |  |  |
| dirgnn_umi_meas_los/screen.json | gate (directed - common) | +0.14 [-0.27, +0.55] | +0.60 [-0.09, +1.29] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_los/screen.json | per-edge headroom | +1.86 [+0.53, +3.19] | +1.34 [+0.64, +2.04] | above -> above | yes |
| dirgnn_umi_meas_manhattan/asymmetry.json | share > 3 dB | 0.00 | 0.00 |  |  |
| dirgnn_umi_meas_manhattan/asymmetry.json | mean abs gap dB | 0.66 | 0.66 |  |  |
| dirgnn_umi_meas_manhattan/asymmetry.json | signed gap dB | -0.06 [-0.21, +0.09] | -0.06 [-0.21, +0.09] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_manhattan/screen.json | calibration ratio, hotspot Set 2 | 1.88 | 4.10 |  |  |
| dirgnn_umi_meas_manhattan/screen.json | calibration ratio, macro-only Set 3 | 2.85 | 6.20 |  |  |
| dirgnn_umi_meas_manhattan/screen.json | best flat Hys_eff | 3.00 | 2.00 |  |  |
| dirgnn_umi_meas_manhattan/screen.json | best flat problems/run | 0.34 | 2.49 |  |  |
| dirgnn_umi_meas_manhattan/screen.json | best flat HO/run | 50.76 | 71.51 |  |  |
| dirgnn_umi_meas_manhattan/screen.json | best flat too-late/run | 0.28 | 1.46 |  |  |
| dirgnn_umi_meas_manhattan/screen.json | best flat too-early/run | 0.00 | 0.05 |  |  |
| dirgnn_umi_meas_manhattan/screen.json | gate (directed - common) | +0.12 [-0.26, +0.50] | +0.32 [-0.15, +0.79] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_manhattan/screen.json | per-edge headroom | -0.06 [-0.16, +0.04] | -0.20 [-0.64, +0.24] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_pa3/asymmetry.json | share > 3 dB | 0.04 | 0.04 |  |  |
| dirgnn_umi_meas_pa3/asymmetry.json | mean abs gap dB | 1.10 | 1.10 |  |  |
| dirgnn_umi_meas_pa3/asymmetry.json | signed gap dB | -0.31 [-0.48, -0.14] | -0.30 [-0.48, -0.13] | below -> below | yes |
| dirgnn_umi_meas_pa3/screen.json | calibration ratio, hotspot Set 2 | 7.44 | 10.31 |  |  |
| dirgnn_umi_meas_pa3/screen.json | calibration ratio, macro-only Set 3 | 11.26 | 15.62 |  |  |
| dirgnn_umi_meas_pa3/screen.json | best flat Hys_eff | 2.00 | 2.00 |  |  |
| dirgnn_umi_meas_pa3/screen.json | best flat problems/run | 13.08 | 23.63 |  |  |
| dirgnn_umi_meas_pa3/screen.json | best flat HO/run | 164.78 | 151.78 |  |  |
| dirgnn_umi_meas_pa3/screen.json | best flat too-late/run | 10.81 | 17.78 |  |  |
| dirgnn_umi_meas_pa3/screen.json | best flat too-early/run | 0.01 | 1.68 |  |  |
| dirgnn_umi_meas_pa3/screen.json | gate (directed - common) | +0.18 [-0.23, +0.59] | +0.08 [-0.91, +1.07] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_pa3/screen.json | per-edge headroom | +1.50 [+0.71, +2.29] | +1.90 [+0.75, +3.05] | above -> above | yes |
| dirgnn_umi_meas_pa3m3/asymmetry.json | share > 3 dB | 0.11 | 0.11 |  |  |
| dirgnn_umi_meas_pa3m3/asymmetry.json | mean abs gap dB | 1.51 | 1.51 |  |  |
| dirgnn_umi_meas_pa3m3/asymmetry.json | signed gap dB | -0.42 [-0.64, -0.19] | -0.42 [-0.65, -0.19] | below -> below | yes |
| dirgnn_umi_meas_pa3m3/screen.json | calibration ratio, hotspot Set 2 | 6.31 | 8.84 |  |  |
| dirgnn_umi_meas_pa3m3/screen.json | calibration ratio, macro-only Set 3 | 9.55 | 13.38 |  |  |
| dirgnn_umi_meas_pa3m3/screen.json | best flat Hys_eff | 2.00 | 2.00 |  |  |
| dirgnn_umi_meas_pa3m3/screen.json | best flat problems/run | 10.58 | 19.56 |  |  |
| dirgnn_umi_meas_pa3m3/screen.json | best flat HO/run | 167.71 | 156.64 |  |  |
| dirgnn_umi_meas_pa3m3/screen.json | best flat too-late/run | 8.25 | 14.04 |  |  |
| dirgnn_umi_meas_pa3m3/screen.json | best flat too-early/run | 0.00 | 1.48 |  |  |
| dirgnn_umi_meas_pa3m3/screen.json | gate (directed - common) | +0.32 [-0.14, +0.78] | -0.12 [-1.35, +1.11] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_pa3m3/screen.json | per-edge headroom | +1.36 [+0.64, +2.08] | +2.32 [+1.39, +3.25] | above -> above | yes |
| dirgnn_umi_meas_sinr/asymmetry.json | share > 3 dB | 0.00 | 0.00 |  |  |
| dirgnn_umi_meas_sinr/asymmetry.json | mean abs gap dB | 0.53 | 0.53 |  |  |
| dirgnn_umi_meas_sinr/asymmetry.json | signed gap dB | -0.05 [-0.14, +0.04] | -0.05 [-0.14, +0.04] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_sinr/screen.json | calibration ratio, hotspot Set 2 | 1.66 | 3.27 |  |  |
| dirgnn_umi_meas_sinr/screen.json | calibration ratio, macro-only Set 3 | 2.51 | 4.95 |  |  |
| dirgnn_umi_meas_sinr/screen.json | best flat Hys_eff | 3.00 | 2.00 |  |  |
| dirgnn_umi_meas_sinr/screen.json | best flat problems/run | 4.25 | 8.48 |  |  |
| dirgnn_umi_meas_sinr/screen.json | best flat HO/run | 157.76 | 185.01 |  |  |
| dirgnn_umi_meas_sinr/screen.json | best flat too-late/run | 3.47 | 3.35 |  |  |
| dirgnn_umi_meas_sinr/screen.json | best flat too-early/run | 0.00 | 0.29 |  |  |
| dirgnn_umi_meas_sinr/screen.json | gate (directed - common) | +0.38 [-0.55, +1.31] | +0.28 [-0.19, +0.75] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_sinr/screen.json | per-edge headroom | +0.44 [+0.15, +0.73] | +1.04 [+0.48, +1.60] | above -> above | yes |
| dirgnn_umi_meas_sitecorr/asymmetry.json | share > 3 dB | 0.00 | 0.00 |  |  |
| dirgnn_umi_meas_sitecorr/asymmetry.json | mean abs gap dB | 0.57 | 0.57 |  |  |
| dirgnn_umi_meas_sitecorr/asymmetry.json | signed gap dB | -0.06 [-0.16, +0.04] | -0.06 [-0.16, +0.04] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_speeds/asymmetry.json | share > 3 dB | 0.00 | 0.00 |  |  |
| dirgnn_umi_meas_speeds/asymmetry.json | mean abs gap dB | 0.61 | 0.61 |  |  |
| dirgnn_umi_meas_speeds/asymmetry.json | signed gap dB | +0.01 [-0.09, +0.11] | +0.01 [-0.09, +0.11] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_speeds/screen.json | calibration ratio, hotspot Set 2 | 3.55 | 6.33 |  |  |
| dirgnn_umi_meas_speeds/screen.json | calibration ratio, macro-only Set 3 | 5.38 | 9.59 |  |  |
| dirgnn_umi_meas_speeds/screen.json | best flat Hys_eff | 2.00 | 2.00 |  |  |
| dirgnn_umi_meas_speeds/screen.json | best flat problems/run | 4.81 | 9.43 |  |  |
| dirgnn_umi_meas_speeds/screen.json | best flat HO/run | 175.31 | 169.18 |  |  |
| dirgnn_umi_meas_speeds/screen.json | best flat too-late/run | 2.46 | 5.53 |  |  |
| dirgnn_umi_meas_speeds/screen.json | best flat too-early/run | 0.00 | 0.47 |  |  |
| dirgnn_umi_meas_speeds/screen.json | gate (directed - common) | -0.06 [-0.20, +0.08] | +0.00 [+0.00, +0.00] | n.s. -> n.s. | yes |
| dirgnn_umi_meas_speeds/screen.json | per-edge headroom | +0.70 [+0.05, +1.35] | +1.94 [+1.28, +2.60] | above -> above | yes |
