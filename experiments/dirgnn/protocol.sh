#!/usr/bin/env bash
# Full test protocol of one failure model (global Dir-GNN report, section 1), from the repository root:
#   experiments/dirgnn/protocol.sh MODEL [load|flow] [screen|dirgnn|all]
# screen: calibration, common sweep, per-edge headroom, direction asymmetry and the directed gate (screen.py).
# dirgnn: full-graph training (directed, undirected, no message passing; 3 seeds each), closed loops on the test
#         networks, the flat-front check of each loop (front.py) and the predictor check of each variant (diagnose.py):
#         directed: greedy delta 1, pair greedy, greedy with backoff 3, Eq. 8 eta 100;
#         undirected and no_mp: greedy delta 1, pair greedy and greedy with backoff 3 (the directed model's rules).
# FEATURES=rsrq adds the RSRQ-like edge feature (data.py) to training and loops. Logs go to experiments/results/MODEL/logs/
# (not in git).
set -euo pipefail
MODEL=$1
SIGN=${2:-load}
STAGE=${3:-all}
FEATURES=${FEATURES:-draft}
PY=${PYTHON:-.venv/bin/python}
export OMP_NUM_THREADS=1
LOGS=experiments/results/$MODEL/logs/$FEATURES
OUT=experiments/results/$MODEL/graph_full
[[ $FEATURES == draft ]] || OUT=$OUT/features_$FEATURES
mkdir -p "$LOGS"
D=experiments/dirgnn

if [[ $STAGE == screen || $STAGE == all ]]; then
  $PY $D/screen.py --model "$MODEL" --sign "$SIGN" > "$LOGS/screen.log" 2>&1
fi
if [[ $STAGE == dirgnn || $STAGE == all ]]; then
  $PY $D/train.py --model "$MODEL" --graph full --features "$FEATURES" > "$LOGS/train.log" 2>&1
  loop() {  # name, loop.py arguments
    local name=$1; shift
    $PY $D/loop.py --model "$MODEL" --graph full --features "$FEATURES" "$@" > "$LOGS/loop_$name.log" 2>&1
  }
  loop directed_greedy --update greedy --delta 1
  loop directed_pair --update greedy --delta 1 --pair
  loop directed_backoff --update greedy --delta 1 --backoff 3
  loop directed_eq8 --update eq8 --eta 100
  for v in undirected no_mp; do
    loop ${v}_greedy --variant $v --update greedy --delta 1
    loop ${v}_pair --variant $v --update greedy --delta 1 --pair
    loop ${v}_backoff --variant $v --update greedy --delta 1 --backoff 3
  done
  for run in "$OUT"/closed_loop/*/; do
    $PY $D/front.py --model "$MODEL" --graph full --features "$FEATURES" --run "$(basename "$run")" > "$LOGS/front_$(basename "$run").log" 2>&1
  done
  for v in directed undirected no_mp; do
    $PY $D/diagnose.py --model "$MODEL" --graph full --features "$FEATURES" --sign "$SIGN" --variant $v > "$LOGS/diagnose_$v.log" 2>&1
  done
fi
