"""The Phase 3 run harness: records, relabelling and the problem rate."""
import dataclasses
import pathlib
import sys
import warnings

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments"))
from phase3 import common  # noqa: E402
from mro.simulator import simulate  # noqa: E402


@pytest.fixture(scope="module")
def runs():
    cio = np.full((13, 13), 3.0)
    out = {}
    for window in (5, 15):
        rlf = dataclasses.replace(common.RLF, window_steps=window)
        res = simulate(common.LARGE, 10001, 200, cio_db=cio, hys_db=3.0, ttt_steps=0, channel=common.CHANNEL,
                       rlf=rlf, execution=common.EXECUTION, network_seed=100)
        out[window] = (res, common.record(common.LARGE, 100, 10001, 3.0, 0, cio, res))
    return out


def test_relabel_reproduces_the_simulated_labels(runs):
    res15, rec15 = runs[15]
    res5, rec5 = runs[5]
    assert [(e["step"], e["ue_id"], e["to_bs"]) for e in res5.events] == \
           [(e["step"], e["ue_id"], e["to_bs"]) for e in res15.events]  # labels do not change the run
    for window, rec in ((15, rec15), (5, rec5)):
        again = common.relabel(rec15, window)
        for k in rec["counts"]:
            assert np.array_equal(again[k], rec["counts"][k]), (window, k)
    assert rec15["counts"]["too_early"].sum() >= rec5["counts"]["too_early"].sum()


def test_totals_and_problem_rate(runs):
    res, rec = runs[15]
    t = common.totals(rec)
    types = [f["type"] for f in res.failures]
    assert t["too_late"] == types.count("too_late") and t["too_early"] == types.count("too_early")
    assert t["handovers"] == len(res.events)
    assert t["user_minutes"] == pytest.approx(len(res.user_steps) * 0.2 / 60)
    assert t["problems"] == t["too_late"] + t["too_early"] + t["wrong_cell"] + t["ping_pong"] + t["hof_on_target"]
    assert t["useful_handovers"] == t["handovers"] - 2 * t["ping_pong"]
    assert rec["counts"]["handovers"].sum() == rec["vehicle_ho"].sum() + sum(
        1 for e in res.events if not any(u["vehicle"] for u in res.user_steps if u["ue_id"] == e["ue_id"]))
    # every handover's stay is at least one step and the stays fit in the run
    assert rec["stay_steps"].sum() >= len(res.events)
    assert rec["load_user_steps"].sum() == len(res.user_steps)


def test_cache_key_depends_on_everything_that_fixes_a_run():
    base = (common.LARGE, 100, 10001, 3.0, 0, np.zeros((13, 13)).tolist())
    keys = {common._key(*base)}
    for i, v in enumerate([common.MEDIUM, 101, 10002, 2.5, 1]):
        job = list(base)
        job[i] = v
        keys.add(common._key(*job))
    cio = np.zeros((13, 13))
    cio[0, 1] = 1
    keys.add(common._key(*base[:5], cio.tolist()))
    assert len(keys) == 7
    assert common._key(*base[:5], np.full((13, 13), 0.2).tolist()) == common._key(*base)  # rounded to Q-OffsetRange


def test_window_moves_failures_between_types_and_edges_but_keeps_their_number(runs):
    _, rec = runs[15]
    failures = ("too_late", "too_early", "wrong_cell")
    totals = {w: common.relabel(rec, w) for w in (1, 5, 15, 50)}
    assert len({sum(int(c[k].sum()) for k in failures) for c in totals.values()}) == 1
    for step, failed, reest, ho_step, src, tgt, _ in rec["failures"]:
        if ho_step >= 0 and tgt == failed and reest == src and step - ho_step > 5:
            # too-late on the reverse edge (failed -> source) with 1 s, too-early on (source -> failed) with 3 s
            assert common.classify_rlf(step, failed, reest, (ho_step, src, tgt), 5) == ("too_late", (failed, src))


def test_a_window_within_t310_is_flagged(tmp_path, monkeypatch):
    for name in ("CHANNEL", "RLF", "EXECUTION", "PING_PONG_STEPS", "STEP_S", "STEPS", "CACHE", "CACHE_TAG", "EXTRA",
                 "LABEL_WINDOW"):
        monkeypatch.setattr(common, name, getattr(common, name))  # restored after the test
    with pytest.warns(UserWarning, match="T310"):  # the 1 s of the results before 07.12.2026 (git tag defs-v1)
        common.configure("dirgnn", tmp_path, "dirgnn-test", label_window_steps=5)
    assert common.LABEL_WINDOW == 5
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        common.configure("dirgnn", tmp_path, "dirgnn-test")  # the model's own window, 3 s since 07.12.2026
        assert common.LABEL_WINDOW is None and common.RLF.window_steps == 15
        common.configure("dirgnn", tmp_path, "dirgnn-test", label_window_steps=25)
        assert common.LABEL_WINDOW == 25
        common.configure("phase3", tmp_path, "phase3-test")  # Phase 3 has the 3 s window as well (no override)
        assert common.LABEL_WINDOW is None and common.RLF.window_steps == 15


def test_cache_tag_follows_the_simulator_logic_not_its_wording():
    """review F3 (07.12.2026): a logic fix that changes no default must change the cache tag."""
    text = (ROOT / "mro" / "simulator.py").read_text()
    reworded = text.replace("# TR 36.839 state 2", "# state 2 of TR 36.839 (reworded comment)")
    assert reworded != text and common.source_digest(reworded) == common.source_digest(text)
    mutated = text.replace("monitors[ue.ue_id].running or triggered", "monitors[ue.ue_id].running")
    assert mutated != text and common.source_digest(mutated) != common.source_digest(text)
    assert common.CODE in common.CACHE_TAG


def test_a_run_length_enters_the_key_only_when_given(tmp_path, monkeypatch):
    base = (common.LARGE, 100, 10001, 3.0, 0, np.zeros((13, 13)).tolist())
    assert common._key(*base, None) == common._key(*base)  # the jobs without a length keep their cache entries
    assert len({common._key(*base), common._key(*base, 100), common._key(*base, 200)}) == 3
    assert common.jobs_for(*base[:2], [10001], *base[3:]) == [base]
    assert common.jobs_for(*base[:2], [10001], *base[3:], 100) == [base + (100,)]
    monkeypatch.setattr(common, "CACHE", tmp_path)
    short, = common.runs([base + (60,)])
    whole, = common.runs([base])
    assert short["user_minutes"] < whole["user_minutes"]
    assert len(list(tmp_path.glob("*.pkl"))) == 2
