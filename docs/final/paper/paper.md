---
title: "When Do Handover Offsets Need Direction? A Dir-GNN Study"
author: "Efe Olgun (EE492 graduation project; research direction by Prof. Alexis Aravanis; thesis supervisor Prof. Mutlu Koca)"
---

## Abstract

We ask when the handover cell individual offset (CIO) of a cell pair must differ by direction. A directed graph neural network (Dir-GNN) learns the offsets in a closed loop. On a planted probe (+6 dB interference at 3 of 13 cells, RSRP unchanged, outside the TS 36.331 p-a list; Hata channel, no RSRP error, pedestrians, no fast fading), the loop had about 15 % fewer handover problems than a tuned flat setting, at fewer handovers. The gain held on fresh traffic and needed directed offsets. Neither per-edge offsets (against one directed bias per cell, an oracle test) nor directed message passing was shown to add to it. In the in-standard pedestrian scenarios we tested, we found no directed setting that beat the best flat one. For load, one reason is that A3 compares RSRP, so load cannot make a border harder than at full load.

## Introduction

Handover parameters decide when a user equipment (UE) leaves its serving cell. A handover that starts too late fails before the UE reaches the target cell. One that starts too early fails soon after. A quick return to the source cell is a ping-pong. 3GPP names too-late, too-early and wrong-cell handover for mobility robustness optimisation (MRO) in TS 36.300. TR 36.839 defines handover failure (HOF), radio link failure (RLF) and ping-pong for simulations.

An MRO function can change one common hysteresis, or a CIO for each cell pair. A CIO on the pair (i, j) moves the border that a UE in cell i sees towards cell j, and the CIO of (j, i) can differ. Such a directed per-edge CIO is useful only if the handover problem across a border depends on the direction of crossing (Fig. 1).

The premise of the project is that a cell with high load sends more interference to its neighbours. Handovers across its borders then become harder in one direction. A directed per-edge CIO can correct this one-way problem, and a Dir-GNN can learn it. In the problem formulation of Prof. Aravanis (the draft), a Dir-GNN predicts per-edge failure counts from mobility features and the current offsets, and a closed loop updates the offsets. We ask whether this loop beats the best flat setting at the same number of handovers. Where it gains, we ask whether direction is needed in the offsets (control level) and in the message passing (model level). We also ask which scenario properties make direction necessary, and whether they occur inside the 3GPP standard.

We test in-standard scenarios and one planted probe, the positive control (PC). The PC adds +6 dB of interference at 3 of 13 cells and leaves RSRP unchanged. The +6 dB step is outside the TS 36.331 p-a list (the data-power offset P_A), which allows at most +3 dB, so the PC is a probe outside the standard. It uses the Hata channel, no RSRP error, pedestrians and no fast fading. We also audited the failure definitions against TR 36.839 and fixed two definition defects; one fix almost doubled the measured problems on the main in-standard channel, from 4.86 to 9.35 per run at the best flat setting. We say a scenario has room when some directed setting beats the best flat one. The main findings are:

- On the PC probe, the closed loop found the planted directed problem. On 30 networks it had about 15 % fewer problems than a tuned flat setting with about a quarter fewer handovers (45.4 against 61.0 per run), and it beat every flat setting at its own handover count on 19 of 20 confirmation networks.
- The gain held on fresh traffic and under window fading (a stress test), and it was lost when direction was removed from the offsets.
- A gain from directed message passing was not shown, because an undirected GNN or an MLP with the same pair decoder also gains.
- The in-standard pedestrian scenarios that we tested showed no directed room. For load, one reason is that A3 compares RSRP, so load cannot make a border harder than at full load.

![Fig. 1](fig_mechanism.png)

Fig. 1. Two ways in which cell B can change its border with cell A. (a) B raises its whole power, reference signals included. RSRP and the A3 border move, the same for both directions. (b) B raises its data power (P_A) and keeps its reference-signal power. RSRP and the border stay, but a UE served by A near the border sees more interference from B, so only the crossing into B gets harder. The PC is case (b).

## Background and related work

**Failure model and load.** TR 36.839 counts a HOF if an RLF occurs in state 2, or if a control channel failure is detected in state 2 or state 3. State 2 starts when the A3 entering condition is met and ends when the UE receives the handover command; state 3 then lasts until the UE sends handover complete. For UEs below 30 km/h it observed no significant problems in HOF and loss of connectivity, and some issues with short time of stay. 3GPP system simulations assume full load as the standard, and also use 50 % load. The A3 event compares the reference signal received power (RSRP). RSRP is measured on the reference signals, so it does not depend on the data load.

**Learning and directed GNNs.** Comparison with other learned MRO methods is outside our scope. Dir-GNN aggregates in-neighbours and out-neighbours separately, and its authors report that direction helps on heterophilic graphs. Our layer uses GINEConv, which adds edge attributes to each message, in each direction. Prof. Aravanis also suggested SEAL and GQN. We did not use SEAL, because it is built for undirected graphs and labels both nodes of a pair alike, while our failure labels belong to one direction. On our complete 13-cell graph its subgraph is also the whole network. GQN tunes antenna tilt and power and has no handover, so we did not use it as a rival.

**Crowds.** Uneven user density has a 3GPP basis in the clustered (hotspot) placement of TR 36.814 and TR 36.872. TR 36.839 5.5.4.2 uses static cell-edge users from R2-122522, an Ericsson contribution. We found no 3GPP basis for crowds that gather or disperse in time.

## System model

Table I lists the setup. A "network" is the same 13 sites with a new shadowing map. The score of a run is its number of "problems": too-late + too-early + wrong-cell + ping-pong + HOF that re-establish on the target cell.

| Item | Value |
|---|---|
| Sites, users | 13 sites of one cell type; 30 pedestrians at 3 km/h over the whole map |
| Run | 80 s = 400 steps of 200 ms |
| Networks | train 200-231, validate 232-239, explore 100-109, confirm 110-129 |
| Hata base | Hata path loss; shadowing 6 dB, 50 m decorrelation; no RSRP error |
| UMi base (umi_meas) | TR 38.901 UMi path loss; shadowing 7.82 dB, 13 m decorrelation; RSRP error 1.216 dB |
| Fast fading | none in the main results; window fading as a side check |
| A3 event | on RSRP; hysteresis 3 dB (A3 offset of TR 36.839 Set 2); time-to-trigger (TTT) 0, our choice |
| L3 filter, handover timing | k = 4; preparation 50 ms, execution 40 ms |
| CIO | -3..+3 dB per directed pair, Q-OffsetRange grid |
| RLF | Qout -8 dB, Qin -6 dB, T310 1 s, N310 = N311 = 1 |
| Ping-pong | return to the source after a stay below 1 s |
| Too-early window | RLF within 3 s after a handover (or wrong-cell); a later RLF is too-late |
| Calibration references | TR 36.839 hotspot, Table 5.5.1.2.1, Set 2, 3 km/h: 3.705 % (state-2 HOF); legacy macro-only, Table 5.5.2.2.1, Set 3, 30 km/h: 2.45 % (all HOF) |

Table I. Setup.

**Two definition defects, found and fixed.** First, the too-early window was 1 s. T310 alone takes 1 s, so an RLF-type too-early failure was impossible. 3GPP gives no number for this window, so 3 s is our choice. The window changes only the labels; the problem totals stay the same. Second, the state-2 check ignored a T310 that started in the same step as the handover decision. TR 36.839 5.2.1.3 criterion 1 counts this case as a failure. With this fix, at the best flat setting, umi_meas goes from 4.86 to 9.35 problems per run, and the Hata PC from 13.09 to 16.69. We re-ran the full study under the fixed definitions (all runs repeated). We also changed each failure definition up and down. The problem count changed most with Qout.

**Calibration label.** We compare the HOF rate at zero offsets with the two TR 36.839 references of Table I. Neither matches our pedestrian macro-only setup exactly. TR Set 2 uses a TTT of 160 ms. For this comparison only, we used a TTT of one 200 ms step. A model within 0.5-2 times the reference is "calibrated"; above that it is a "stress test". Both main models are stress tests. Their ratios are 6.17x (hotspot reference) and 9.35x (macro-only reference) for umi_meas, and 4.73x and 7.17x for the Hata PC. Models near the TR rates have almost no problems left (best flat 0.02-3.0 problems per run).

## Method

### Dir-GNN predictor and closed loop

The graph is complete, so each cell pair is a directed edge. Node features are load, mean speed, fast-user share, mean dwell time and the entropy of the cells its users cross into. Edge features are the two offsets of the pair, crossings, crossing share and crossing speed. We add one radio-quality edge feature, the crossing SINR. It is the mean SINR in the step before the strongest cell changes. It is the exact simulator SINR without measurement error. It is not an RSRQ report: at the RSRP border, RSRQ divides both cells by the same RSSI, so it is the same in both directions, while this SINR can differ by direction when the interference around the two cells differs. Two Dir-GNN layers (GINEConv per direction) feed a decoder g(h_i, h_j, e_ij). It predicts Poisson rates of too-late (L), too-early (E) and ping-pong (P) for each directed edge. We average three training seeds.

The loop starts each test network at zero offsets. Each iteration observes one run and proposes new offsets. A gate of five runs accepts them only if problems do not rise and useful handovers (handovers minus two per ping-pong) stay at or above 90 % of the zero-offset value. The draft's update (Eq. 8) moves each offset by a step proportional to L - E - lambda P per crossing, where lambda weights ping-pong. Our greedy update picks, per edge, the grid value within 1 dB that minimises the predicted L + E + lambda P. The "pair" variant also counts the reverse edge. The "backoff3" variant retries a rejected step with half of the moved edges, at most three times.

### Rivals and front distance

A per-edge controller can lower problems by making fewer handovers, so we compare at an equal number of handovers. For each network we sweep one flat hysteresis for all cells (Hys_eff 0-6 dB in 0.5 dB steps) on the same test traffic. The flat rival changes hysteresis only, and TTT stays at 0. The front distance of a loop is its problems per run minus this flat curve at the loop's handovers per run, averaged over networks with a 95 % t interval. Negative means better than any flat setting at the same handover count. We also compare with common_fine, the flat setting tuned on the training networks. Other rivals are an undirected GNN and a multilayer perceptron (MLP) with the same decoder, and the non-learned direction rule of the earlier project phase. An oracle per-edge search runs greedily on the real simulator. It chooses offsets on five runs and is scored on five other runs, so it is not a true optimum.

The unit of each test is the network: mean and 95 % t interval over 10 or 20 networks, paired against the rival on the same traffic. The main decisions were pre-registered before the runs, and families of tests use Holm correction. The headline numbers were derived a second time from the raw files in a separate check. Each result is confirmatory (pre-registered and Holm p < 0.05), exploratory or descriptive. Run ids such as R85 or R93 are rows of the run register.

### Scenarios and diagnosis of room

We ran 46 scenario variants. The in-standard family uses UMi with RSRP measurement error and covers load 50-90 %. It also covers crowd forms (gather, disperse, hotspot, flow), a power plan, walker speed spread, an SINR trigger, line-of-sight (LOS), a street-corner (Manhattan) layout and window fading. Its radio parameters stay inside 3GPP ranges; its crowd and flow forms are our own variants.

The PC plants its interference at the 3 cells with the largest best-server area. Its variants change the dose (+3 dB, pc3), add 70 % load (pc_load70), or move it to UMi (pc6). Others add window fading or rebuild its 6 dB contrast inside the p-a list.

Separately from the learned loops, a diagnosis (R85) asks per scenario whether a simple directed setting beats the best flat one: a search over one direction parameter (jointly with the flat hysteresis), d from -2 to +2 dB on each edge into the more loaded cell (flow scenarios: more crossings) and -d back, not a full per-edge search. Its directed gain is the directed setting minus the common (flat) setting, in problems per run. A network is "informative" when this difference is not exactly 0. The labels are ROOM, NO DIRECTION, FLOOR (almost no problems, so untestable) and "structure without usable room" (a directed setting beats flat at some hysteresis, but not the best flat setting). The direction map adds two axes: how one-way the too-late failures are (corrected for chance), and how many problems the best flat setting leaves (Fig. 3).

## Results

### The directed loop beats flat settings on the PC probe

With the pair update the Dir-GNN loop is below the flat front on every exploration network. Its front distance (Fig. 2) is -4.81 [-5.52, -4.11] on networks 100-109, and -4.93 [-6.13, -3.72] on the confirmation networks 110-129, where it is below the front on 19 of 20. Both survive Holm correction over 185 tests (1.6e-5 and 1.1e-5). Against common_fine, the loop has 2.36 fewer problems per run [-3.24, -1.48] on 30 networks. It also makes fewer handovers (45.4 against 61.0 per run).

The gain held on fresh traffic, with 70 % load added and with window fading. Fresh traffic means seeds that no defs-v2 run had used, and that no step had used for selection or tuning. These are the same networks 110-129, with frozen offsets. There the front distance is -4.78 [-5.92, -3.63], Holm 8.9e-8, and -2.03 [-3.19, -0.86] against common_fine. With 70 % load added (pc_load70, networks 100-109, exploratory), it is -4.53 [-5.40, -3.66]. With window fading on (networks 100-109, exploratory), it is -4.29 [-5.66, -2.93], and -4.25 [-5.73, -2.76] on 20 of 20 confirmation networks. This window-fading result is a stress test of the probe only (simple window fading, 1 receive antenna; state-2 failure rate about 10 times the TR Set 2 value).

![Fig. 2](fig_results.png)

Fig. 2. Front distance: problems per run minus the network's own flat front at the same number of handovers. Points are means and bars are 95 % t intervals over networks; negative is better than any flat setting. Upper group: the PC probe and its variants; pair and backoff3 are Dir-GNN loops. Lower group: the main in-standard channel umi_meas.

Most of the gain is fewer HOF on the target cell and fewer too-early failures (Table II). About 37 % of the gain is fewer HOF that re-establish on the target cell. At full load and without fading, this failure type appears only with the planted boost. The too-late part alone is not significant. Two changes to the draft method made the loop work. With the draft's features only (no radio-quality input), the gain is small (-0.68). With the crossing SINR added it is -4.27. This input is noise-free, so the gain with a measured quality report is open. The draft's Eq. 8 update did not beat common_fine, so we use a greedy update. The non-learned direction rule also goes below the flat front. The Dir-GNN beats it on the confirmation networks, and on networks 100-109 the difference is not significant. The rule makes fewer handovers and uses a different observation budget, so this comparison is rough.

| Comparison on PC (problems per run) | Result |
|---|---|
| *Gain split: Dir-GNN minus common_fine, 30 networks* | |
| HOF re-established on target | -0.87 |
| too-early | -0.82 |
| too-late | -0.55 (n.s.) |
| wrong-cell | -0.18 |
| ping-pong | +0.06 |
| total | -2.36 |
| *Parts of the method (front = front distance)* | |
| front, draft features, backoff3 | -0.68 [-1.31, -0.05] |
| front, draft features, pair | -0.91 (n.s.) |
| front, crossing SINR added, backoff3 | -4.27 [-5.26, -3.29] |
| Eq. 8 update minus common_fine | +1.99 [-0.16, +4.14] (n.s.) |
| front, non-learned direction rule, 110-129 | -2.78 |
| Dir-GNN minus rule, 110-129 | -2.15 [-3.38, -0.92], Holm 0.012 |
| Dir-GNN minus rule, 100-109 | -1.09 [-2.22, +0.03] (n.s.) |

Table II. PC probe: gain split and parts of the method.

### Direction at control and model level

Table III separates two levels. The control level asks whether the offsets must differ per direction (CIO_ij different from CIO_ji). The model level asks whether directed message passing is needed to learn them.

**Control level.** On the PC probe the offsets must be directed. We split each pair of offsets into an antisymmetric border shift and a symmetric part. Making the learned offsets symmetric loses almost the whole gain. Keeping only the border shift keeps the gain in two of three cases and may lose a little on PC 110-129. An oracle per-edge search on 8 exploration networks gives the same result. A symmetric search loses the gain, and an antisymmetric search keeps it. This oracle is a greedy search with three passes, so it shows what a limited search reaches and does not prove that no symmetric setting can reach the gain. The same search over one directed bias per cell (cell range expansion: the CIO from i to j is the bias of j minus that of i) was not shown to lose any of the per-edge gain (-0.08 [-2.00, +1.84]); equivalence is not shown.

**Model level.** All three learners (directed GNN, undirected GNN, MLP) have a decoder that sees the ordered pair (h_i, h_j, e_ij), so all three can produce directed offsets. The undirected GNN and the MLP are also far below the flat front, at -3.60 [-4.87, -2.33] and -4.36 [-5.48, -3.25] on networks 110-129. In the first pre-registered comparison (R89), only one contrast favoured the directed GNN after Holm correction. With backoff3, the directed GNN had about 1 problem per run fewer than the undirected GNN. This result is exploratory, because it was seen before it joined the family, and it repeated on fresh traffic on the same networks. With the pair update the difference is borderline (Holm 0.069 over 8 tests; on fresh traffic a smaller difference, Holm 0.048 over 4). Against the MLP, which has no message passing, the difference was not significant, and no equivalence was found. So a gain from directed message passing was not shown.

| Test | Result |
|---|---|
| *Control level: change in front distance when direction is removed (R86)* | |
| symmetric, PC 100-109 | +4.95 |
| symmetric, PC 110-129 | +4.81 |
| symmetric, pc_load70 100-109 | +4.71 (max p 5.8e-6) |
| border shift only, PC 110-129 | +0.35 [-0.05, +0.75] |
| oracle (R87), symmetric minus unconstrained | +5.38 [+3.06, +7.70] |
| *Model level: directed minus rival at equal handovers* | |
| undirected, backoff3 (R89, exploratory) | -1.18 [-1.60, -0.76] |
| undirected, backoff3, fresh traffic (R93) | -1.04, Holm 0.0058 |
| undirected, pair (R89) | -1.33, Holm 0.069 |
| undirected, pair, fresh traffic (R93) | -0.89, Holm 0.048 |
| MLP, pair (R89) | -0.57, Holm 0.11 |
| MLP, pair, fresh traffic (R93) | -0.48, Holm 0.14 |

Table III. Direction at control and model level (PC probe; problems per run).

### No room in the tested in-standard pedestrian scenarios

No in-standard pedestrian scenario that we tested had directed room; the diagnosis finds ROOM only in the +6 dB PC variants (pc, pc_load70 and pc_fading). On the main in-standard channel (umi_meas: UMi with RSRP measurement error, full load), each Dir-GNN variant stays on its flat front; the directed pair loop is at +0.06 [-0.36, +0.48]. An oracle per-edge search is worse than the flat front there (+0.99 [+0.21, +1.77]). In the load, crowd, power, speed and SINR-trigger scenarios we found no directed room. These tests could detect an effect of 0.50 to 2.20 problems per run, depending on the scenario. The LOS, street-corner and UMi window-fading variants are labelled NO DIRECTION along the load sign. Most of these tests are only non-significant and do not show equivalence. In 10 scenarios the diagnosis chose zero direction on every network, which gives no information. In the load-70 family (disperse, gather, hotspot, SINR trigger), no directed loop ends below its front.

Fig. 3 places 41 of the 46 variants on the direction map; pc_fading and the four p-a forms are not on it. Only pc and pc_load70 sit where both the one-wayness of failures and the remaining problems are high. On UMi the one-wayness is at chance level, with 24 % of its cell pairs at least 80 % one-way against 22 % expected from a fair coin. The map is descriptive. Only one scenario spans the corner, so it gives no threshold.

![Fig. 3](fig_direction_map_col.png)

Fig. 3. Direction map of 41 scenario variants on networks 100-109. x: one-wayness of too-late failures per cell pair at zero offsets (0 = coin flip, 1 = fully one-way). y: problems per run left by the best flat setting. Colour: diagnosis category. Only pc and pc_load70 (both the +6 dB Hata probe) are in the shaded high-high corner; pc6, the +6 dB probe on UMi, is not. pa3 is P_A +3 dB at 3 cells on UMi; pa3m3 is an earlier additive +3 / -3 dB form, separate from F2 in Table IV. The map is an in-sample description.

### Why load cannot make a border harder than full load

Load cannot make a border harder than it is at full load, because A3 compares RSRP and load does not change RSRP. A whole-power change moves RSRP and the border (Fig. 1a). By inference, one offset per cell can correct a moved border, as cell range expansion does; on the PC such a per-cell rival was not shown to do worse than the per-edge oracle (Section V-B). With load at most 1, the crossing SINR of each direction cannot fall below its full-load value in the same geometry. This bound limits only the worst case. With uneven load the two directions can still differ, and in our load scenarios from 50 to 90 % we found no directed room. The argument agrees with this result but does not prove it.

### In-standard P_A forms

In 3GPP terms the PC is a data-power (P_A) difference between cells, above the allowed range (Fig. 1b). The +3 dB probe had no room, and the +6 dB probe on UMi was undecided (Table IV). We then built the 6 dB contrast inside the p-a list, as p-a 0 / -6 dB (F1) or +3 / -3 dB (F2) at 3 of 13 cells. These exploratory in-standard P_A forms either left almost no problems or gave no directed room on few informative networks, so we do not conclude that the standard has no room for direction. A prediction from the map, made before these runs, could not test the map, because all four were below the map's frozen pressure cutoff. In our simulator P_A weights the neighbours' interference in the SINR used for link monitoring. LTE link monitoring uses the control region, which p-a does not change, so this mapping is an approximation.

| Scenario | Best flat | Directed gain, label |
|---|---|---|
| pc3: +3 dB, Hata | 0.92 | 0.00 [-0.31, +0.31], 3 informative networks: NO DIRECTION |
| pc6: +6 dB, UMi | 60.97 | -1.96 [-5.07, +1.15], minimum detectable effect 4.32: undecided |
| P_A F1 (0 / -6 dB), Hata | 0.00 | FLOOR (untestable) |
| P_A F2 (+3 / -3 dB), Hata | 0.14 | FLOOR (untestable) |
| P_A F1, UMi | 0.61 | few problems |
| P_A F2, UMi | 11.48 | -0.40 [-1.47, +0.67], 4 informative networks: NO DIRECTION |

Table IV. Probe dose and in-standard P_A forms, each at 3 of 13 cells (R85, R88, R92; R92 exploratory; problems per run).

### Side results

**Earlier per-edge rule.** Under the fixed definitions, the rule of the earlier phase was NO-GO in all 10 variants of its own model (10 ms fast fading, 20 % cars). This does not show that no per-edge setting can help there.

**Transfer.** The proposal asks for transfer between 13 and 7 cells. On PC the directed model did not transfer from 13 to 7 cells (+4.27 against the common offset). Against a limited-data model trained from scratch, transfer was shown only for the MLP from 7 to 13 cells (-4.14, Holm 0.0004), and not for the directed GNN in either direction. A likely cause is the sum aggregation of GINEConv. On the complete graph a cell has 12 in-neighbours on 13 cells and 6 on 7 cells. Doubling the message sums brought the transferred loop below its own flat front (-1.37 [-2.66, -0.08]). We used this only as a diagnostic.

## Discussion and conclusion

On the PC probe (scope as in Section I), a directed per-edge CIO learned by the Dir-GNN loop beat a tuned flat setting. The direction of the offsets was necessary for this gain. Per-edge freedom was not shown to be necessary (oracle test). Directed message passing was not shown to be necessary. In our tests, direction was needed only where interference rises one way while RSRP stays the same, with enough problems left to fix. In the in-standard pedestrian scenarios that we tested, including load-coupled interference and the in-standard P_A forms, we found no directed room.

**Points in the draft.** The draft's directed edge offsets, Poisson decoder and closed loop work on the planted case. Four points changed: the too-early window (Section III), a radio-quality feature and the greedy update (Section V-A), and the complete graph, because the sparse graph left out about a quarter of the test too-late failures (old definitions).

**Limitations and future work.** The scope is pedestrians at 3 km/h, one cell type, 13 sites, no fast fading in the main results, TTT 0 and full load unless stated. We did not run a flat rival that also tunes TTT under the fixed definitions. Cars and higher speeds need a larger site scale. Our window-fading check is a stress test; a 10 ms tapped-delay-line fading variant was not run in the Dir-GNN protocol. A load-following P_A plan is the realistic form of the planted case, and its result depends on how P_A enters link monitoring. A border crowd after R2-122522 is the 3GPP-anchored crowd to build next. For transfer, the next steps are mean aggregation and training on several site geometries.

**Reproducibility.** Code: private repository efeolgun/ee492-dirgnn-mro; definitions identity defs-v2 = commit ad06ced.

## References

- 3GPP TR 36.839 V11.1.0 (2012-12), Mobility enhancements in heterogeneous networks.
- 3GPP TR 38.901 V19.5.0 (2026-09), Channel model for frequencies from 0.5 to 100 GHz (UMi).
- 3GPP TS 36.300 V19.2.0, E-UTRA and E-UTRAN overall description (MRO, clause 22.4.2).
- 3GPP TS 36.331 V19.4.0, RRC (Q-OffsetRange, p-a, Hysteresis).
- 3GPP TR 36.814 V9.2.0 (clustered user placement).
- 3GPP TR 36.872 V12.1.0 (clustered user placement).
- R2-122522 (Ericsson).
- E. Rossi, B. Charpentier, F. Di Giovanni, F. Frasca, S. Günnemann, M. Bronstein, "Edge Directionality Improves Learning on Heterophilic Graphs", LoG 2023.
- W. Hu et al., "Strategies for Pre-training Graph Neural Networks", ICLR 2020 (GINEConv).
- M. Zhang, Y. Chen, "Link Prediction Based on Graph Neural Networks" (SEAL), NeurIPS 2018.
- M. Bouton et al., "Multi-agent RL with Graph Q-Networks for Antenna Tuning", arXiv 2302.01199.
