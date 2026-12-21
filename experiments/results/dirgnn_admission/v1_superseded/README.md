# Superseded: capacity results with v1 labels

These Dir-GNN files (training, prediction and closed loops on the full graph) were made before 05.12.2026 11:40Z,
when an RLF after an admission refusal still counted as a too-late handover (label v1). Since then such an RLF is its
own type ("rejection RLF", not a CIO label), and the screen in `../screen.json` uses the new labels (v2). Kept only so
the history is traceable; no number in the current reports comes from here. The loops were not rerun with v2 labels.
