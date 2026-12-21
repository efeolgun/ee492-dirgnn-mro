# Final documents

| Path | What it is |
|---|---|
| `EE492_final_report.pdf` | The EE492 final report (20.12.2026). |
| `comparative_paper/` | The final paper "Is a Learned Dir-GNN Handover Controller Viable? A Comparison with Flat, Cell-Level and Undirected Rivals" (20.12.2026), its LaTeX source and figures (`pdflatex DirGNN_comparative_paper.tex`). |

## Earlier paper (11-15.12.2026)


| Path | What it is |
|---|---|
| `paper/paper.pdf`, `paper/paper_corrected.pdf` | The paper "When Do Handover Offsets Need Direction? A Dir-GNN Study" (IEEEtran, 5 pages): the version sent on 11.12.2026, and the corrected build of 15.12.2026. |
| `paper/paper.md` | Its Markdown source. `paper.tex` is built from it with `md2tex_v3.py`. |
| `paper/fig_*.pdf`, `paper/plot_*.py`, `paper/data/` | The three figures, the scripts that draw them and their input data. |
| `guide/guide.pdf`, `guide/guide.md` | The reader's guide sent with the paper, and its Markdown source. |

Build the paper from this folder (needs a LaTeX installation with IEEEtran):

```bash
uv run python md2tex_v3.py paper.md paper.tex        # in docs/final/paper/
pdflatex paper.tex && pdflatex paper.tex
uv run python plot_results.py data/fig_results_data.csv fig_results
uv run python plot_fig_map_col.py data fig_direction_map_col
uv run python plot_mechanism.py fig_mechanism
```
