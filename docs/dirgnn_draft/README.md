# Dir-GNN problem formulation draft (Prof. Aravanis, 02.12.2026)

| File | What it is |
|---|---|
| `Dir_GNN_problem_formulation_Aravanis_2026-12-02.pdf` | "Dir GNN", a two-page draft by Alexis Aravanis, section I "Problem Formulation", sent after the meeting of 02.12.2026. Kept unchanged (MD5 `4a67f012498c3edf09375556fe381a84`). The citations still read `[?]` in the original. |

## What the draft contains

A short summary for finding things; the PDF is the reference.

| Part | Content | Eq. |
|---|---|---|
| A. Network model | Directed graph: node = cell, edge (i, j) = possible handover i -> j. Edges only between neighbours: at zero offsets, at least one handover attempt or ping-pong from i to j on the training seeds. A3 on L3-filtered RSRP (k = 4, 200 ms), CIO on the neighbour side (TS 36.331), 31 Q-OffsetRange values from -24 to +24 dB. The offsets are the edge weights, W = [w_ij], w_ij = CIO_ij. | (1), (2) |
| B. Labels | Per edge and observation interval t: counts of too-late, too-early (a wrong-cell handover i -> j, re-established in a third cell, also counts as too-early on (i, j)) and ping-pong handovers. TS 36.300 types, TR 36.839 RLF/HOF model (Qout -8 dB, Qin -6 dB, T310 1 s, HOF states 2 and 3). T_early = 1 s, T_PP = 1 s. Labels come from the simulator or from PM counters. | (3) |
| C. Features | Node: load (mean served users / all users, by users because interference is at full load), mean speed, share of fast users, mean dwell time, entropy of the next strongest cell of users leaving. Edge: CIO_ij, CIO_ji, boundary crossings f_ij (change of the strongest cell by offset-free filtered RSRP), transition share pi_ij = f_ij / sum_k f_ik, mean speed of the crossers. No feature from the handover or failure log of the interval being predicted. | (4), (5) |
| D. Learning | Directed GNN after Dir-GNN (separate in- and out-neighbour aggregation) with the edge features as edge attributes (offsets can be negative, so not as adjacency weights). Edge decoder -> expected counts (L, E, P). W is an input, so the model can score a candidate matrix. Trained on intervals under varied offset matrices with the Poisson negative log-likelihood. | (6), (7) |
| E. Offset update | dCIO_ij = eta (L - E - lambda P) / max(f_ij, 1), rounded to the nearest Q-OffsetRange value; normalised by crossings, not attempts. Greedy alternative: per edge, the value within delta of the current one with the lowest predicted L + E + lambda P. A new matrix is accepted only if the total problems per interval on the training seeds do not rise. | (8), (9) |

The draft gives no values for eta, lambda, delta or the interval length.
