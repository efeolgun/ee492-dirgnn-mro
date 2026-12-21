set -e
export MRO_POOL_START=fork
mkdir -p r113_logs
L1=nets110-129_directed_iid_greedy_delta1_pair_lam1
run() { uv run python experiments/dirgnn/sparse_rivals.py --model dirgnn_pc --graph full --features rsrq --loop "$1" --rivals "$2" --nets $(seq $3 $4) > r113_logs/nets$3-$4.log 2>&1; echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) nets$3-$4 done" >> r113_logs/progress.txt; }
echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) start $(git rev-parse HEAD)" >> r113_logs/progress.txt
for a in 110 115 120 125; do run $L1 nets$a-$((a+4))_cheap_rivals $a $((a+4)); done
for a in 170 175 180 185 190 195; do run nets$a-$((a+4))_directed_iid_greedy_delta1_pair_lam1 nets$a-$((a+4))_cheap_rivals $a $((a+4)); done
echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) all done" >> r113_logs/progress.txt
