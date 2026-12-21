---
title: "Reader's guide: directed CIO with a Dir-GNN"
subtitle: "For Prof. Alexis Aravanis and Prof. Mutlu Koca, to read before or beside the paper"
author: "Efe Olgun"
date: "11 December 2026"
---

## 1. What this guide is for

The paper gives the results. This guide shows how I reached them and how to read them. The numbers match the paper. Each headline number is in one claims ledger, with its raw file and an independent re-derivation.

## 2. The question and the answer

My starting premise was that a busy cell causes more interference, so handovers across its border get harder in one direction. A directed per-edge CIO learned by a Dir-GNN should correct that. I built a 3GPP-anchored pedestrian simulator and the draft's Dir-GNN closed loop. A flat setting is one hysteresis value for all cell pairs, with no per-pair offset. I tested the loop against the best flat setting at an equal number of handovers.

The loop worked on the one planted directed problem. I call it the positive control (PC). It adds +6 dB of interference at 3 of 13 cells and leaves RSRP unchanged. This is outside the TS 36.331 p-a list (the LTE data-power offsets, at most +3 dB). The PC uses the Hata channel, no RSRP error, pedestrians and no fast fading. In this scope the loop gains about 15 % over the tuned flat rival, and the gain needs the direction of the offsets.

A scenario has room when some directed setting beats the best flat one. In the in-standard pedestrian scenarios I tested, including load-coupled interference, I found no room for direction. An argument explains part of this. A3 compares RSRP, and load does not change RSRP. Interference is highest at full load, so load cannot make a border harder than full load does. The rest I measured.

## 3. What I did, step by step

1. **Rebuilt the simulator base.** The group prototype had no TTT, shadowing or interference. I kept mobile-env (the prototype's open-source simulator) only for movement and path loss and wrote the handover logic myself (A3, CIO, hysteresis, TTT, L3 filter).
2. **Built the 3GPP failure model** with state-2 and state-3 failures, RLF, too-late, too-early, wrong-cell and ping-pong. Values follow TR 36.839 where it gives one (Qout, Qin, T310, ping-pong 1 s). The 3 s too-early window is my choice.
3. **Tested the earlier per-edge rule first.** It did not beat one tuned common offset. It was NO-GO in all 10 variants, also after the definition fixes; in 9 of them every step was rejected (earlier model with fast fading and 20 % cars). This does not mean that no per-edge setting can help.
4. **Implemented the Dir-GNN draft** with tuned flat rivals and the equal-handover comparison.
5. **Went beyond the draft** with 46 scenario variants. They cover load, crowds, power plans, speed, an SINR trigger, line-of-sight, a street corner and window fading (fading per 200 ms measurement window). One of them is the PC.
6. **Audited the failure definitions against TR 36.839** and found two definition defects. The too-early window was 1 s = T310, so RLF-type too-early failures could not occur. The state-2 check missed a T310 that starts in the same step as the handover decision. I fixed both. The fixed definitions are defs-v2, and guards stop a silent revert.
7. **Re-ran the study** under defs-v2: 387 commands in 7 stages, each stage audited on re-derived values.
8. **Checked the headline numbers independently.** An independent check re-derives each number from the raw files and re-simulates from an empty cache. The main decision rules were pre-registered with dates, and I ran one blind prediction test. It could not test the map, because all four new points were below the map's frozen pressure cutoff.
9. **Looked for the cause.** R-numbers are rows of the run register. The diagnosis (R85) asks, per scenario, whether any directed setting beats the best flat one. The ablation (R86) makes the learned offsets symmetric. The oracle search (R87) tries offsets directly on the simulator. The direction map places the scenarios on two axes.

## 4. The math in short

**A3 with a directed CIO.** A UE in cell $i$ hands over to cell $j$ when the filtered RSRP in dB satisfies

$$\mathrm{RSRP}_j + \mathrm{CIO}_{ij} > \mathrm{RSRP}_i + \mathrm{Hys}$$

for the time-to-trigger, which is 0 in my setup. $\mathrm{CIO}_{ij}$ moves the border seen from cell $i$, and $\mathrm{CIO}_{ji}$ the border seen from cell $j$. A pure border shift has $\mathrm{CIO}_{ij} = -\mathrm{CIO}_{ji}$. A symmetric part ($\mathrm{CIO}_{ij} = \mathrm{CIO}_{ji}$) acts like a per-pair hysteresis. Flat means the same $\mathrm{Hys_{eff}} = \mathrm{Hys} - \mathrm{CIO}$ for all pairs.

**Score and front distance.** Problems per run = too-late + too-early + wrong-cell + ping-pong + handover failures that re-establish on the target. A run is 80 s with 30 users. For each network $n$, I sweep the flat setting $\mathrm{Hys_{eff}} = 0, 0.5, \dots, 6$ dB on the test traffic. This gives a curve $F_n(\mathrm{HO})$ of problems against handovers. A loop with $H_n$ handovers and $P_n$ problems has front distance $D_n = P_n - F_n(H_n)$, with $F_n$ interpolated linearly. I report the mean with a 95 % t interval over networks. $D < 0$ means the loop beats every flat setting at the same handover count. common_fine is the flat setting tuned on the training networks.

**Dir-GNN layer and decoder.** Each layer computes $h' = \alpha\,\mathrm{GINE_{out}}(h) + (1 - \alpha)\,\mathrm{GINE_{in}}(h)$ with $\alpha = 0.5$. The decoder, an MLP $g(h_i, h_j, e_{ij})$, outputs log rates of too-late $L$, too-early $E$ and ping-pong $P$ on the directed edge $(i, j)$. Training minimises the Poisson negative log-likelihood. Because $g$ sees the ordered pair, even the undirected GNN and the MLP can output directed offsets. So direction of the offsets (control level) and directed message passing (model level) are separate questions (results 3 and 4).

**Updates.** The draft's Eq. 8 is $\Delta\mathrm{CIO}_{ij} = \eta\,(L_{ij} - E_{ij} - \lambda P_{ij}) / \max(f_{ij}, 1)$, rounded to the Q-OffsetRange grid. Here $f_{ij}$ counts crossings on the edge, $\eta$ is the step size and $\lambda$ the ping-pong weight. My greedy update picks, per edge, the grid value within 1 dB that minimises the predicted $L + E + \lambda P$. The pair variant also counts the reverse edge. The backoff3 variant retries a rejected step with half of the moved edges, at most three times. A step is kept only if five gate runs show no rise in problems and at least 90 % of the useful handovers of zero offsets. Useful handovers are all handovers minus two per ping-pong.

**Why load cannot make a border harder than full load.** The SINR of a UE at the crossing point from $i$ to $j$ is

$$\mathrm{SINR} = \frac{S}{\sum_k \rho_k I_k + N},$$

where $\rho_k \in [0, 1]$ is the load of interfering cell $k$. Load scales the power of an interfering cell. Each term $\rho_k I_k$ is at most $I_k$, so the SINR is at least its full-load value. RSRP, which decides the A3 border, does not depend on $\rho$. So partial load never makes a crossing harder than full load, so full load is the worst case for each direction. Uneven load can still make the two directions differ below that bound. One-way difficulty needs interference above the full-load level with RSRP unchanged. A data-power offset ($P_A$) between cells does that. If a cell raises its whole power, its RSRP rises too and the border moves. By inference (not tested), one offset per cell corrects that.

## 5. The results, and how to read them

Every PC number below holds only in the PC scope: planted +6 dB interference at 3 of 13 cells, RSRP unchanged, outside the TS 36.331 p-a list, Hata channel, no RSRP error, pedestrians at 3 km/h, no fast fading. The PC is a probe outside the 3GPP scenarios.

| # | Result | Read it as | Do not read it as |
|--|----------------------------------------------|----------------------------|-----------------------|
| 1 | PC: front distance -4.81 (networks 100-109), -4.93 (110-129); -2.36 against common_fine, about 15 % (Figure 2) | the loop found the planted directed problem | "Dir-GNN improves MRO in general" |
| 2 | The gain holds on fresh traffic (-4.78), with 70 % load (-4.53, networks 100-109, exploratory) and with window fading (-4.29, networks 100-109, exploratory) (Figure 2) | the PC gain holds with 70 % load and window fading (a stress test, about 10 times the TR rate) | new networks (fresh traffic is on the same networks) |
| 3 | Removing direction loses the gain (+4.71..+4.95). A symmetric oracle loses it too (+5.38) (Table III) | direction of the offsets is necessary on PC; the oracle is a greedy search on 8 exploration networks and proves nothing more | directed message passing is necessary |
| 4 | Directed minus undirected GNN: -1.18 with backoff3 (exploratory), borderline with pair; directed minus MLP: undecided (Table III) | model-level direction not shown. The undirected GNN and the MLP are also far below the flat front on PC | "directed = MLP" (no equivalence was found) |
| 5 | Load, crowd, power, speed and SINR-trigger scenarios: no directed room shown; the tests had 80 % power to detect a directed gain of 0.50-2.20 problems per run (the minimum detectable effect) (Section V-C, Figure 3) | no room found in what I tested | "the standard has no room" |
| 6 | pc3 (+3 dB, Hata): NO DIRECTION (no directed room shown), best flat 0.92 (Table IV) | "above full load" is not enough alone; enough problems must remain | |
| 7 | $P_A$ inside the p-a list (R92, exploratory). On Hata these forms leave almost no problems, so direction cannot be tested. The +3 / -3 dB form on UMi (F2, Table IV) shows no room on 4 informative networks (those where the directed and flat settings differ) | the in-standard forms I built did not open room | "no room inside the standard" |
| 8 | Draft features find PC only weakly (backoff3 loop: -0.68 vs -4.27) (Table II). Eq. 8 does not beat common_fine (+1.99, n.s.) | the gain came with the radio-quality feature (noise-free here) and the greedy update | |

Both main models are stress tests, with failure rates several times the TR 36.839 reference. Scenarios near the TR rates have almost no problems left. TTT 0 is my choice (the TR sets use 40-480 ms). $P_A$ acts on the SINR used for link monitoring, which is an approximation.

## 6. The draft: what held and what changed

- **Held:** directed edge CIOs, mobility features, the Poisson decoder and the closed loop. They work on the planted case.
- **Changed:** the too-early window went from 1 s to 3 s. The 1 s most likely came from my own 8 November report. 3GPP gives no value. I added a radio-quality feature. The greedy update replaced Eq. 8. The complete graph replaced the sparse one, which left out about a quarter of the test too-late failures (counted under the old definitions).

## 7. Side topics

- **Transfer from 13 to 7 cells and back** is not shown for the directed GNN. The diagnosis points to the sum aggregation of GINEConv. Mean aggregation is future work.
- **Fast fading** is absent from the main results. A 10 ms TDL arm is future work.
