#!/usr/bin/env bash
# Run from the repository root:  bash tools/check_all.sh
# 1 the definitions guards (parameter registry, invariants), 2 the whole test suite.
set -uo pipefail
PY=${PYTHON:-.venv/bin/python}
export OMP_NUM_THREADS=1
# macOS starts worker processes with "spawn" by default; the simulator workers need "fork".
[[ $(uname) == Darwin ]] && export MRO_POOL_START=${MRO_POOL_START:-fork}
status=0
step() { echo "== $1"; shift; "$@" || { echo "FAILED: $*"; status=1; }; }
step "definitions guards" $PY -m pytest -q -p no:cacheprovider tests/test_parameter_registry.py tests/test_invariants.py
step "whole test suite" $PY -m pytest -q -p no:cacheprovider
echo "== result: $([[ $status == 0 ]] && echo PASS || echo FAIL)"
exit $status
