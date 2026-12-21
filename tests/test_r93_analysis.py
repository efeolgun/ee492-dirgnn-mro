"""r93_analysis.py (run register R93): Holm over the two primary tests and over the four secondary contrasts."""
import json
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
for sub in ("experiments/dirgnn", "experiments/phase3", "experiments", ""):
    sys.path.insert(0, str(ROOT / sub))

import r93_analysis as R  # noqa: E402

FOLDERS = {R.A1, R.A2} | {s[1] for s in R.SECONDARY} | {s[2] for s in R.SECONDARY}


def write(loops, folder, front, fine, base=10.0):
    (loops / folder).mkdir(parents=True)
    nets = list(range(100, 100 + len(front)))
    (loops / folder / "fresh_traffic_dirgnn.json").write_text(json.dumps(
        {"nets": nets, "outside_front": 0, "minus_own_front_per_net": front, "minus_common_fine_per_net": fine,
         "common_fine_problems_per_run": base, "finals_sha256": folder}))


def test_primary_and_secondary(tmp_path):
    good = [-5.0, -4.0, -6.0, -5.5, -4.5]
    for f in FOLDERS:
        write(tmp_path, f, [-1.0, -1.2, -0.8, -1.1, -0.9] if "undirected" in f or "no_mp" in f else good,
              [-2.0, -1.0, -3.0, -2.5, -1.5])
    out = R.analyse(tmp_path)
    a2 = out["A2_primary"]
    assert a2["C1_front"]["verdict"] == "holds" and a2["C2_common_fine"]["verdict"] == "holds"
    p = sorted([a2["C1_front"]["p"], a2["C2_common_fine"]["p"]])
    assert min(a2["C1_front"]["p_holm"], a2["C2_common_fine"]["p_holm"]) == pytest.approx(2 * p[0])
    assert a2["C2_relative"]["mean"] == pytest.approx(-2.0 / 10.0)
    assert len(out["secondary"]) == 4
    for r in out["secondary"]:
        assert r["mean"] == pytest.approx(-4.0) and r["reading"] == "directed better"
        assert "tost_p" not in r and "margin" not in r
    assert out["A1_discovery"]["C1_front"]["sign"] == "negative"


def test_networks_must_match(tmp_path):
    for f in FOLDERS:
        write(tmp_path, f, [-1.0, -2.0, -3.0] if f != R.SECONDARY[0][2] else [-1.0, -2.0], [-1.0, -2.0, -3.0])
    with pytest.raises(AssertionError):
        R.analyse(tmp_path)
