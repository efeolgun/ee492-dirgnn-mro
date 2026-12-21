"""transfer_analysis.py (run register R95 = E2): one-sided Holm over the 4 primary tests and the 7 -> 13 secondary."""
import json
import pathlib
import sys

import pandas as pd
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
for sub in ("experiments/dirgnn", "experiments/phase3", "experiments", ""):
    sys.path.insert(0, str(ROOT / sub))

import transfer_analysis as TA  # noqa: E402


def write(folder, nets, front, problems):
    folder.mkdir(parents=True)
    (folder / "front_dirgnn.json").write_text(json.dumps({"nets": nets, "minus_own_front_per_net": front}))
    rows = [{"net": n, "method": m, "problems": v} for n in nets for m, v in problems.items()]
    pd.DataFrame(rows).to_csv(folder / "test_runs.csv", index=False)


def test_analysis(tmp_path):
    base = {"large": tmp_path / "large", "medium": tmp_path / "medium"}
    nets = {"large": list(range(100, 105)), "medium": list(range(300, 305))}
    for layout, source in (("medium", "large"), ("large", "medium")):
        for learner in TA.LEARNERS:
            write(base[layout] / f"from_{source}_{learner}_{TA.RULE}", nets[layout], [-3.0, -2.5, -3.5, -2.0, -3.0],
                  {"dirgnn": 5.0, "common": 6.0})
            write(base[layout] / f"train4_{learner}_{TA.RULE}", nets[layout], [-1.0, -1.5, -0.5, -1.0, -1.0],
                  {"dirgnn": 7.0, "common": 6.0})
    write(base["large"] / f"directed_{TA.RULE}", nets["large"], [-4.0] * 5, {"dirgnn": 5.0, "common": 6.0})
    out = TA.analyse(base)
    assert len(out["primary"]) == 4
    for r in out["primary"]:
        assert r["difference"]["mean"] == pytest.approx(-1.8)
        assert r["reading"] == "transfer beats limited-data training"
        assert r["p_holm"] >= r["p_one_sided"]
    s = out["secondary_7_to_13_directed"]
    assert s["transferred_minus_common"]["mean"] == pytest.approx(-1.0)
    assert s["transferred_minus_common_verdict"] == "transfer holds"
    assert s["transferred_minus_own_verdict"] == "equivalent (TOST)"  # difference 0 on every net


def test_one_sided():
    assert TA.one_sided_less([-1.0, -2.0, -1.5]) < 0.05
    assert TA.one_sided_less([1.0, 2.0, 1.5]) > 0.95
