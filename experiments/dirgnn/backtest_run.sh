#!/usr/bin/env bash
# Run a backtest plan (backtest_plan.py) line by line, from the repository root:
#   experiments/dirgnn/backtest_run.sh PLAN.tsv [MAX_STAGE [MIN_STAGE]]
# Two copies may run at once on disjoint ranges of independent stages (e.g. MAX 4 and MAX 5 MIN 5).
# Each finished command's key goes to experiments/results/backtest_done.txt (a failed one to backtest_failed.txt), so a
# restarted run skips what is done; logs in experiments/results/backtest_logs/ (not in git). After another definition
# fix: raise mro.simulator.SIM_VERSION, delete backtest_done.txt and run the plan again.
set -uo pipefail
PLAN=$1
MAX=${2:-9}
MIN=${3:-0}
R=experiments/results
DONE=$R/backtest_done.txt
mkdir -p $R/backtest_logs
touch $DONE
export OMP_NUM_THREADS=1
while IFS=$'\t' read -r stage key cmd; do
  [[ $stage -ge $MIN && $stage -le $MAX ]] || continue
  grep -qxF "$key" $DONE && continue
  log=$R/backtest_logs/$(echo "$key" | tr -c 'A-Za-z0-9_.-' '_').log
  echo "$(date -u +%H:%M:%SZ) start $key" >> $R/backtest_progress.txt
  if bash -c "$cmd" > "$log" 2>&1; then
    echo "$key" >> $DONE
  else
    echo "$(date -u +%H:%M:%SZ) $key" >> $R/backtest_failed.txt
  fi
done < "$PLAN"
echo "$(date -u +%H:%M:%SZ) plan finished for stages $MIN-$MAX" >> $R/backtest_progress.txt
