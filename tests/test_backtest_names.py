"""The backtest table pairs each old loop result with the folder its re-run writes (9.12.2026: the validation-network
loops, old prefix val_, re-run under nets232-239_ and were first shown as pending)."""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "dirgnn"))

import backtest_plan  # noqa: E402
import backtest_table  # noqa: E402


def test_validation_loop_folder_is_the_one_its_rerun_writes():
    old = "experiments/results/dirgnn/closed_loop/val_directed_iid_eq8_eta3_lam1"
    new = backtest_table.current_name(old)
    assert new == "experiments/results/dirgnn/closed_loop/nets232-239_directed_iid_eq8_eta3_lam1"
    # the plan re-runs the old name with the arguments that the new name stands for
    assert backtest_plan.loop_args(old.rsplit("/", 1)[1]) == backtest_plan.loop_args(new.rsplit("/", 1)[1])


def test_other_loop_folders_keep_their_name():
    for f in ("experiments/results/dirgnn_pc/graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1",
              "experiments/results/dirgnn/closed_loop/nets232-239_directed_iid_eq8_eta3_lam1"):
        assert backtest_table.current_name(f) == f
