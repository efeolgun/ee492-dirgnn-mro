"""learned_vs_search.loop_runs (run register R99, prereg amendment W4 / review C3) on synthetic loop traces."""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
for sub in ("experiments", "experiments/dirgnn"):
    sys.path.insert(0, str(ROOT / sub))

from learned_vs_search import loop_runs  # noqa: E402


def step(it, attempt, accepted):
    return {"iteration": it, "attempt": attempt, "accepted": accepted}


def test_loop_runs_rejected_stop():
    trace = [step(0, 0, True), step(1, 0, True), step(2, 0, False)]
    assert loop_runs(trace) == 5 + 2 + 5 * 2  # no extra observation: the loop stopped on a rejection


def test_loop_runs_nothing_moves_stop_and_back_off():
    trace = [step(0, 0, True), step(1, 0, False), step(1, 1, True)]
    assert loop_runs(trace) == 5 + 1 + 5 * 2 + 1  # iteration 2 observed, nothing moved
