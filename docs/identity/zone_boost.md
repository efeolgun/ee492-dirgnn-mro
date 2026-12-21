# Identity check: zone_boost_db, zone_edges, zone_margin_db (edge-only probe, R109)

Options added off (zone_boost_db 0 = off). With the option off, zone_factor returns 1 and every SINR uses the same
interference vector as before. Check (20 Dec 2026, commit 201b3c8; options zone_boost_db, zone_edges, zone_margin_db): dirgnn_pc test runs re-simulated into an empty
cache with the new code, against the stored test_runs.csv of nets110-129_directed_iid_greedy_delta1_pair_lam1:

| net | setting | traffic | fresh problems | stored problems |
|---|---|---|---|---|
| 110 | zero CIO | 11050, 11051 | 19, 25 | 19, 25 |
| 110 | Dir-GNN final W | 11050, 11051 | 11, 13 | 11, 13 |
| 111 | zero CIO | 11150, 11151 | 23, 46 | 23, 46 |
| 111 | Dir-GNN final W | 11150, 11151 | 13, 37 | 13, 37 |
