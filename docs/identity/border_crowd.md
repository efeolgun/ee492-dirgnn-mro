# Identity check: crowd_min_users, crowd_max_users, crowd_radius_m, crowd_margin_db (border crowd, R110)

Options added off (crowd_max_users 0 = off). With the option off, border_crowd returns None, no background demand is
added and every run is the same as before. Check (20 Dec 2026, commit 6d6765f against 579d028; options crowd_min_users,
crowd_max_users, crowd_radius_m, crowd_margin_db): the same 400-step runs simulated with both commits; handovers,
radio link failures, handover failures and a SHA-256 of the full event, failure and handover-failure lists:

| model | net | traffic | handovers | RLF | HOF | hash (old = new) |
|---|---|---|---|---|---|---|
| dirgnn_umi_meas | 110 | 11050 | 112 | 20 | 22 | 306db3fea640 |
| dirgnn_umi_meas | 110 | 11051 | 92 | 13 | 14 | 64218a39eefa |
| dirgnn_umi_meas_load70 | 111 | 11150 | 147 | 10 | 10 | 6aec40333c67 |
| dirgnn_umi_meas_load70 | 111 | 11151 | 149 | 8 | 8 | ab51d52bb2c7 |
| dirgnn_pc | 110 | 11050 | 15 | 21 | 6 | d4000438dc7d |
| dirgnn_pc | 110 | 11051 | 20 | 30 | 4 | f8ba60bea462 |

Script: the development records (simulate() on both commits); the two outputs are identical line by line.
