"""room_diagnostic.py (run register R85) on synthetic screen files: zero-width interval, all-floor model, sweep tie,
and the split between room off the best flat point and structure without usable room (review amendments, 08.12.2026)."""
import json
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
for sub in ("experiments", "experiments/dirgnn"):
    sys.path.insert(0, str(ROOT / sub))

import room_diagnostic as R  # noqa: E402

ROW = dict(too_late=1.0, too_early=0.0, wrong_cell=0.0, ping_pong=0.0, hof_on_target=0.0, hof_state2=1.0,
           hof_state3=0.0)


def screen(common, directed, fixed_h, sweep_problems=(2.0, 1.0, 1.0, 3.0)):
    sweep = {str(h): ROW | {"problems": p, "handovers": 60.0 - 5 * h} for h, p in zip((0, 1, 2, 3), sweep_problems)}
    return {
        "calibration": {"hof_state2_pct": 3.705, "hof_state3_pct": 0.0},
        "sweep": sweep,
        "headroom": {"per_network": [{"common": c, "per_edge": c, "active_edges": 10,
                                      "active_edges_with_problems_at_common": 2 if c else 0} for c in common]},
        "directed": {"floor_networks": sum(c == 0 for c in common),
                     "per_network": [{"common": c, "directed": d} for c, d in zip(common, directed)],
                     "fixed_h": fixed_h,
                     "pareto": [{"h_eff": f["h_eff"], "d": 1, "handovers_per_run": 50.0} for f in fixed_h]},
        "asymmetry_w0": {"significant_attempts": 3, "pairs": 60},
    }


def fixed(h, common, diff):
    return {"h_eff": h, "common_problems_per_run": common, "chosen_d": [1] * 10, "directed_minus_common_per_run": diff}


def write(tmp_path, name, s):
    (tmp_path / name).mkdir()
    (tmp_path / name / "screen.json").write_text(json.dumps(s))


def test_p_from_the_stored_interval_matches_a_t_test():
    """The interval as screen.py stores it (common.mean_ci over 10 networks) gives back the paired t-test p."""
    import numpy as np
    from scipy.stats import ttest_1samp

    sys.path.insert(0, str(ROOT / "experiments" / "phase3"))
    import common

    d = np.array([-1.2, -0.3, 0.0, -2.1, -0.8, 0.4, -1.5, -0.9, -0.2, -1.1])
    mean, _, upper = common.mean_ci(d)
    assert R.p_from_ci(mean, upper) == pytest.approx(ttest_1samp(d, 0.0).pvalue, rel=1e-3)
    assert R.p_from_ci(0.0, 0.0) == 1.0  # zero-width interval: all ten differences equal


def test_sweep_tie_goes_to_the_higher_hys_eff():
    s = screen([1.0] * 10, [1.0] * 10, [])
    assert R.best_flat(s["sweep"]) == "2"
    assert R.screen_columns(s)["D1_best_flat_integer_grid"]["tied_with"] == ["1"]


def test_categories(tmp_path, monkeypatch):
    done = {f"screen {m}" for m in ("floor", "off", "structure", "none", "room")}
    write(tmp_path, "floor", screen([0.0] * 6 + [1.0] * 4, [0.0] * 6 + [1.0] * 4, [fixed(1, 0.4, [0.0, 0.0, 0.0])]))
    write(tmp_path, "off", screen([2.0] * 10, [2.0] * 10, [fixed(3, 4.0, [-2.5, -3.0, -2.0])]))
    write(tmp_path, "structure", screen([2.0] * 10, [2.0] * 10, [fixed(3, 6.0, [-1.0, -1.5, -0.5])]))
    write(tmp_path, "none", screen([2.0] * 10, [2.0] * 10, [fixed(3, 6.0, [-0.2, -1.0, 0.6])]))
    write(tmp_path, "room", screen([2.0] * 10, [1.0] * 9 + [1.5], [fixed(3, 6.0, [0.0, 0.0, 0.0])]))
    got = {m: R.row_for(m, done, tmp_path)["category"] for m in ("floor", "off", "structure", "none", "room")}
    assert got == {"floor": "FLOOR", "off": "ROOM OFF BEST FLAT", "structure": "STRUCTURE WITHOUT USABLE ROOM",
                   "none": "NO DIRECTION", "room": "ROOM"}
    assert R.row_for("floor", done, tmp_path)["D4_floor"] == {"floor_networks": 6, "informative_networks": 0}
    assert R.row_for("missing", done, tmp_path)["status"] == "pending"
