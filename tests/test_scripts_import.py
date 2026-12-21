"""Every experiment script imports (a refactor once removed a name that diagnose.py imported; 7.12.2026)."""
import importlib
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
FOLDERS = [ROOT / "experiments", ROOT / "experiments" / "phase3", ROOT / "experiments" / "dirgnn"]
LOCAL = {p.stem for folder in FOLDERS for p in folder.glob("*.py")}  # script names shared across folders
SCRIPTS = sorted(p for folder in FOLDERS[1:] for p in folder.glob("*.py"))


@pytest.mark.parametrize("path", SCRIPTS, ids=lambda p: f"{p.parent.name}/{p.name}")
def test_script_imports(path, monkeypatch):
    for folder in (FOLDERS[0], path.parent):
        monkeypatch.syspath_prepend(str(folder))
    for name in LOCAL & set(sys.modules):
        monkeypatch.delitem(sys.modules, name)
    importlib.import_module(path.stem)


def test_score_front_distance_reads_the_flat_front_at_equal_handovers(monkeypatch):
    """scores.py (run register R54): each score's distance to the flat front at the run's handovers per run."""
    for folder in (FOLDERS[0], FOLDERS[2]):
        monkeypatch.syspath_prepend(str(folder))
    for name in LOCAL & set(sys.modules):
        monkeypatch.delitem(sys.modules, name)
    scores, front = importlib.import_module("scores"), importlib.import_module("front")

    def kpis(ho, problems, rlf, hof, pp):
        return {"handovers_per_run": ho, "problems_per_run": problems, "rlf_outside_ho_per_run": rlf,
                "hof_per_run": hof, "ping_pong_per_run": pp}

    flat = {h: {0: kpis(100 - 10 * h, 2 + h, 1 + h / 2, 0.5, 4 - h / 2)} for h in front.FRONT_HYS}
    run = {0: kpis(70, 4.0, 1.0, 0.5, 1.0)}  # the flat front at 70 handovers: Hys_eff 3 dB
    got = {k: scores.front_distance(run, flat, f)[0] for k, f in scores.SCORES.items()}
    assert got == pytest.approx({"problems": 4 - 5, "failures": 1.5 - 3, "balan": 3 - 6.75})
    assert scores.verdict((-1, -2, -0.1)) == "ahead" and scores.verdict((1, 0.1, 2)) == "behind"
    assert scores.verdict((0, -1, 1)) == "on the front"


def test_every_dirgnn_model_name_is_a_failure_model(monkeypatch):
    """data.MODELS names only models of failure_model.MODELS (defs-v2 removed the R80 "*_s2trig" models and left
    their names here until 07.12.2026)."""
    for folder in (FOLDERS[0], FOLDERS[2]):
        monkeypatch.syspath_prepend(str(folder))
    for name in LOCAL & set(sys.modules):
        monkeypatch.delitem(sys.modules, name)
    data, models = importlib.import_module("data"), importlib.import_module("failure_model").MODELS
    assert set(data.MODELS) <= set(models)
