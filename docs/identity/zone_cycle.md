# Identity check: zone_cycle (cyclic edge-only probe, R111)

Option added off (zone_cycle False = off). With the option off, zone_edges picks the disjoint borders as before and
nothing else changes. Check (20 Dec 2026, commit 0842741 against b21ce88; option zone_cycle): the same 400-step runs
simulated with both commits; handovers, radio link failures, handover failures and a SHA-256 of the full event,
failure and handover-failure lists:

| model | net | traffic | handovers | RLF | HOF | hash (old = new) |
|---|---|---|---|---|---|---|
| dirgnn_umi_meas | 110 | 11050 | 112 | 20 | 22 | 306db3fea640 |
| dirgnn_umi_meas | 110 | 11051 | 92 | 13 | 14 | 64218a39eefa |
| dirgnn_umi_meas_load70 | 111 | 11150 | 147 | 10 | 10 | 6aec40333c67 |
| dirgnn_umi_meas_load70 | 111 | 11151 | 149 | 8 | 8 | ab51d52bb2c7 |
| dirgnn_pc | 110 | 11050 | 15 | 21 | 6 | d4000438dc7d |
| dirgnn_pc | 110 | 11051 | 20 | 30 | 4 | f8ba60bea462 |
| dirgnn_zone | 100 | 10050 | 25 | 6 | 3 | 07d4a323c981 |
| dirgnn_zone | 100 | 10051 | 29 | 12 | 1 | 26753c895eca |

Script: the development records (simulate() on both commits); the two outputs are identical line by line.
