"""The Phase 3 scripts' --model option (run register R83: Phase 3 under the definitions of 07.12.2026)."""
import argparse
import importlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
for sub in ("experiments", "experiments/phase3"):
    sys.path.insert(0, str(ROOT / sub))

import failure_model as F  # noqa: E402


def test_phase3_v2_is_phase3_with_the_state2_check_only():
    old, new = F.MODELS["phase3"], F.MODELS["phase3_v2"]
    assert new[0] == old[0] and new[1] == old[1] and new[3] == old[3]
    assert not old[2].t310_triggered_counts and new[2].t310_triggered_counts
    assert new[2] == type(old[2])()  # the HandoverExecution defaults
    assert "phase3_v2" not in F.HISTORICAL_MODELS  # so check_models guards it


def test_default_model_keeps_the_phase3_paths_and_cache(tmp_path):
    import common as C
    p = argparse.ArgumentParser()
    C.add_model_argument(p)
    assert p.parse_args([]).model == "phase3"
    tag, cache, results = C.CACHE_TAG, C.CACHE, C.RESULTS
    C.use_model("phase3")
    assert (C.CACHE_TAG, C.CACHE, C.RESULTS) == (tag, cache, results)
    assert results == ROOT / "experiments" / "results" / "phase3"


def test_phase3_v2_has_its_own_cache_and_results(monkeypatch, tmp_path):
    import common as C
    C = importlib.reload(C)
    monkeypatch.setattr(C, "ROOT", tmp_path)
    old_tag = C.CACHE_TAG
    C.use_model("phase3_v2")
    try:
        assert C.RESULTS == tmp_path / "experiments" / "results" / "phase3_v2"
        assert C.CACHE == C.RESULTS / "cache" and C.CACHE_TAG == old_tag  # same tag, other folder and fingerprint
        assert C.EXECUTION.t310_triggered_counts
    finally:
        importlib.reload(C)


def test_the_two_models_have_different_fingerprints(tmp_path):
    """A phase3_v2 run can never be read from a phase3 cache folder, or the reverse (check_fingerprint refuses)."""
    import common as C
    old, new = F.MODELS["phase3"], F.MODELS["phase3_v2"]
    assert C.fingerprint(old) != C.fingerprint(new)
    C.check_fingerprint(tmp_path, "t", old)
    try:
        C.check_fingerprint(tmp_path, "t", new)
    except RuntimeError:
        return
    raise AssertionError("a phase3 cache accepted the phase3_v2 definition")
