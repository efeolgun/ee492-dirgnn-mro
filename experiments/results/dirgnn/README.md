# Dir-GNN results (Aravanis draft, pedestrians only, model "dirgnn")

Produced on 4-5 Dec 2026 by the scripts in `experiments/dirgnn/` (cache and trained models are not committed).

| File | Script | Content |
|---|---|---|
| `prediction_{iid,shift}.json` | `train.py --sampler iid\|shift` | test deviance and D2 of the directed, undirected and no-message-passing models, 3 seeds each |
| `checks_{iid,shift}.json` | `checks.py --sampler iid\|shift` | direction asymmetry test (iid only), per-edge constant comparison, counterfactual check |
| `closed_loop/<variant>_<sampler>_<update>_<step>_lam<lambda>/` | `loop.py` | closed loop on test networks 100-109: `summary.json` (rates, paired CIs, traces, final CIOs), `test_runs.csv` |
| `closed_loop/val_*` | `loop.py --update eq8 --eta <eta> --nets 232 ... 239` | eta selection on the validation networks (eta 100 chosen) |

Commands of the reported runs: `loop.py --update greedy --delta 1` (also `--delta 2`, `--sampler shift`, `--lam 0.5`,
`--lam 2`) and `loop.py --update eq8 --eta 30` / `--eta 100`. The greedy runs store the unused default `eta` in their
arguments.

Rivals in every test run: `zero`, `common` (one offset on all 156 cell pairs), `common_graph` (the same offset tuned
and applied only on the graph edges, the pairs the Dir-GNN can set; added on 5 Dec 2026 after an independent audit,
the seven test runs were regenerated and their other rows are unchanged), `random`, `rule`, `dirgnn`. The `val_*`
runs predate `common_graph`; they only select eta.
