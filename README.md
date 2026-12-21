# Directed GNNs for Mobility Robustness Optimization

EE492 senior design project of Efe Olgun. Principal investigator: Mutlu Koca.
The full plan is in [`docs/proposal/Proposal_1_DirGNN_MRO.pdf`](docs/proposal/Proposal_1_DirGNN_MRO.pdf).

## The problem in short

In LTE and 5G NR a handover is triggered by the 3GPP A3 event. The Cell
Individual Offset (CIO) is the per-neighbor offset in that rule, and each
serving cell keeps its own CIO for each neighbor, so the CIOs of a network form
a directed matrix. Choosing these values automatically is Mobility Robustness
Optimization (MRO), a 3GPP self-organizing network function.

The project builds a closed loop. A simulator labels each handover (normal,
too early, too late, ping-pong), a directed graph neural network learns the
failure risk of each directed cell pair, and the CIO matrix is updated row by
row and checked by a safety gate before it is accepted. The question is whether
the GNN adds value over simple baselines, in a simulator that is correct enough
for the answer to mean something.

## Status (20 December 2026)

The study is finished. The final report and the final paper are in [`docs/final/`](docs/final/):

- `docs/final/EE492_final_report.pdf`: the EE492 final report.
- `docs/final/comparative_paper/DirGNN_comparative_paper.pdf`: "Is a Learned Dir-GNN Handover Controller Viable? A Comparison with
  Flat, Cell-Level and Undirected Rivals", with its LaTeX source.

The paper's abstract gives the result:

> A cell individual offset (CIO) moves the handover border between two cells and can differ by direction. We test
> whether a directed graph neural network (Dir-GNN) can learn these offsets in a closed loop. Each controller is
> compared with flat settings at the same number of handovers (the flat front); problems are handover failures and
> ping-pongs. On a probe where 3 of 13 cells send 6 dB more interference at unchanged reference signals, the loop had
> about 15 % fewer problems than a flat setting tuned on training networks. Offsets equal in both directions lost this
> gain. On unseen networks of the same layout, it was not shown to differ from a per-network search over all 156
> offsets, at about 1/34 of that search's runs after 800 training runs. On the one-way probe, used without retraining,
> it stayed below the flat front under weaker pressure (+4 and +5 dB, secondary test) and at 70 % load. The probe is
> outside the TS 36.331 p-a list, and in our in-standard models no directed setting was shown to beat the flat front.
> On the probe, a per-cell bias search (CRE) beat the loop at about 9 times its decision runs; flat A3 on the
> noise-free SINR also beat it. Where pressure differs from pair to pair, on a cyclic probe, the loop beat two
> per-cell rivals in front distance (the gap to the flat front), and a per-edge count loop without a learned model was
> not shown to do worse.

An earlier, shorter paper of 11-15 December 2026 and its reader's guide are also in `docs/final/`.

How the work got there: Phases 1 and 2 of the proposal rebuilt the handover logic and the failure labels. Phase 3
(17.11.2026) found no room for a per-edge CIO over a tuned common Hys/TTT setting ([`experiments/README.md`](experiments/README.md),
section "Phase 3"). From 2.12.2026 the work follows Prof. Aravanis's Dir-GNN problem formulation
([`docs/dirgnn_draft/`](docs/dirgnn_draft/)), implemented in `mro/dirgnn/` and run with `experiments/dirgnn/`. On 7.12.2026
two definition defects were fixed (definitions version defs-v2), and the earlier
results were re-run on the fixed definitions in a full backtest (runs R82 and R83). The results behind every number
are in `experiments/results/`.

## Where to start

| To see | Open |
|---|---|
| The result | `docs/final/EE492_final_report.pdf`, `docs/final/comparative_paper/DirGNN_comparative_paper.pdf` |
| The earlier paper and its reader's guide | `docs/final/paper/paper_corrected.pdf`, `docs/final/guide/guide.pdf` |
| The 3GPP / ITU-R / ETSI text the models cite | `docs/standards/` |
| The simulator and the Dir-GNN code | `mro/`, `mro/dirgnn/` |
| How a Dir-GNN result is produced | `experiments/dirgnn/protocol.sh`, `experiments/README.md` |

## Repository layout

| Path | What it is |
|---|---|
| `docs/final/` | Final report and final paper (20.12.2026); the earlier paper with its LaTeX source, figures and scripts, and its reader's guide (11-15.12.2026). |
| `docs/standards/` | Verbatim extracts of the 3GPP, ITU-R and ETSI texts that the models and the parameter registry cite. |
| `docs/identity/` | Identity checks: each option added later, at its default, gives the stored results again. |
| `docs/parameter_registry.json` | Every model and protocol constant with its value and source (checked by `tests/test_parameter_registry.py`). |
| `docs/proposal/` | Final proposal, PDF and Word (24.09.2026). |
| `docs/dirgnn_draft/` | Prof. Aravanis's Dir-GNN problem formulation (2.12.2026). |
| `docs/mobile_env.md` | Notes on mobile-env: the path-loss unit, the movement area and the step duration. |
| `prototype/` | The CentraleSupélec S8 group prototype this project starts from, with its report (`prototype/REPORT/`), slides and speaker guide. It is kept as received; the only change is the import fix described below. Cited as [9] in the proposal. |
| `mro/` | The new simulator, replacing the prototype's handover logic: Q-OffsetRange values (`qoffset.py`), the A3 rule of Eq. 1 in dB (`a3.py`), the handover decision with hysteresis and time-to-trigger (`handover.py`), the L3 filter, correlated shadowing and EPA/EVA fast fading (`l3filter.py`, `shadowing.py`, `fading.py`), the TS 36.300 and TR 36.839 failure labels (`labels.py`), the CIO update rules (`cio_update.py`), the simulator that keeps one serving cell per user while mobile-env moves the users and gives the path loss (`simulator.py`, `radio.py`), walker mobility and the street grid (`mobility.py`, `manhattan.py`), and the Dir-GNN of the draft (`dirgnn/`). |
| `tests/` | Unit tests (`uv run pytest`, or `bash tools/check_all.sh`). |
| `experiments/` | Experiments on the new simulator, with their results (`experiments/README.md`); Phase 3 in `experiments/phase3/`, the Dir-GNN study in `experiments/dirgnn/`. |
| `analysis/` | Checks on the prototype and on the channel model, with their results (`analysis/README.md`). |
| `pyproject.toml`, `uv.lock`, `.python-version` | The pinned Python environment. |

New code for the project phases lives outside `prototype/`, so the group's work
and the new work stay apart, as the proposal requires. `mro/`
replaces the prototype's handover decision and labels, and `mro/cio_update.py` holds the
update rules of the closed loop in `experiments/closed_loop.py`. The prototype's graph
construction and GNN are not used yet; Phase 3 replaces or reuses them.

## Setup

The environment is managed with [uv](https://docs.astral.sh/uv/), which also
installs the right Python version (3.12) by itself.

```bash
# macOS: brew install uv      Linux: curl -LsSf https://astral.sh/uv/install.sh | sh
uv sync
```

`uv sync` creates `.venv/` with the exact package versions in `uv.lock`
(mobile-env 2.1.0, gymnasium 1.3.0, torch 2.14.0, torch-geometric 2.8.0.post1,
plus numpy, pandas, matplotlib and seaborn). On a Mac with Apple silicon the
locked torch wheel needs macOS 14 or newer.

## Running the prototype

From the repository root:

```bash
uv run python prototype/recursive_gnn_cio_optimization.py \
  --output-dir results/large \
  --env-name mobile-large-central-v0 \
  --num-episodes 1 --max-steps 80 --iterations 5 --min-train-graphs 10 \
  --epochs-per-iteration 3 --hidden-dim 16 --num-layers 2 --batch-size 16 \
  --parameter-preset auto --fixed-scenario --device cpu
```

For the small environment use `--env-name mobile-small-central-v0 --max-steps 30
--iterations 4 --min-train-graphs 5 --epochs-per-iteration 2 --batch-size 8`
with the other options unchanged. `results/` is ignored by git.

These are the two configurations from `prototype/README.md`. Run in this
environment on 12.10.2026, both reproduce the numbers that README reports.
The baseline row comes from `gnn_vs_baseline_comparison.csv`, which the script
writes; `prototype/README.md` gives only the final row.

| Environment | Run | Handovers | Failures (all too late) | Failure rate |
|---|---|---|---|---|
| large (13 BS) | baseline, initial CIO | 812 | 145 | 17.9% |
| large (13 BS) | after 5 GNN iterations | 773 | 197 | 25.5% |
| small (3 BS) | baseline, initial CIO | 29 | 5 | 17.2% |
| small (3 BS) | after 4 GNN iterations | 28 | 4 | 14.3% |

The large run took 3 min 44 s on a 4-core cloud machine.

The failure labels in the prototype are ratios of linear SNR, not the TS 36.300
definitions, so these rates show the prototype's own metric, not physical
failure rates. Rebuilding the handover logic and the labels is Phases 1 and 2
of the proposal.

## Changes made to the prototype

- **Imports.** The prototype imported itself under two package names that do
  not exist in its folder (`mobile_env_local_2` and `mobile_env_local`), so it
  stopped with `ModuleNotFoundError`. The 8 import lines now use
  `prototype.<module>`. Nothing else in `prototype/` was changed.

`prototype/README.md` mentions `requirements.txt`,
`REPORT_RECURSIVE_CIO_STATE.md` and the folders
`results_recursive/final_small_cio_fixed` and `.../final_large_cio_fixed`.
None of them was in the folder the group handed over. The environment is now
defined by `pyproject.toml` and `uv.lock`, and the results can be regenerated
with the commands above.

## Note on commit ids and run ids

The documents and result files cite runs by id (R1 to R114) and code versions by commit id (for example the
definitions version defs-v2, commit 532162f). These ids come from the development history of the project, which is
not part of this repository. The results of every run are in `experiments/results/`.
