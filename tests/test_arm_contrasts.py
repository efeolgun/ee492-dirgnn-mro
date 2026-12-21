"""arm_contrasts.py (run register R89) on a synthetic results tree: folder-name parsing, pooled net sets, the twin
match on the same network list, the skipped seeds* / early_* paths, Holm, TOST against 10 % of the directed front gain,
and the reading."""
import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
for sub in ("experiments", "experiments/dirgnn"):
    sys.path.insert(0, str(ROOT / sub))

import arm_contrasts as A  # noqa: E402


def write(root, model, run, values, feat="features_rsrq", nets=None, extra=()):
    folder = root.joinpath(model, "graph_full", *extra, feat, "closed_loop", run)
    folder.mkdir(parents=True)
    nets = list(range(len(values))) if nets is None else nets
    (folder / "front_dirgnn.json").write_text(json.dumps({"nets": nets, "minus_own_front_per_net": list(values)}))


def test_load_and_primary(tmp_path):
    rng = np.random.default_rng(0)
    for nets, n in (("", 10), ("nets110-129_", 20)):
        own = -5 + rng.normal(0, 0.3, n)
        write(tmp_path, "dirgnn_pc", f"{nets}directed_iid_{A.PAIR}", own)
        better = own + 2 + rng.normal(0, 0.3, n)  # directed clearly better
        write(tmp_path, "dirgnn_pc", f"{nets}undirected_iid_{A.PAIR}", better)
        equivalent = own + rng.normal(0, 0.05, n)
        write(tmp_path, "dirgnn_pc", f"{nets}no_mp_iid_{A.PAIR}", equivalent)
    fronts = A.load(tmp_path)
    assert ("dirgnn_pc", "rsrq", "", "nets110-129_", "no_mp", A.PAIR) in fronts
    rows = {r["test"]: r for r in A.primary(fronts)}
    assert rows["L12 pc"]["n"] == 20 and rows["L12 pc"]["reading"] == "directed better"
    pooled = {r["test"]: r for r in A.primary(fronts, A.POOLED, adjust=False)}
    assert pooled["L12 pc (nets 100-129 pooled)"]["n"] == 30 and "p_holm" not in pooled["L12 pc (nets 100-129 pooled)"]
    assert rows["L13 pc"]["reading"] == "equivalent within 10 %"
    assert abs(rows["L13 pc"]["margin"] - 0.5) < 0.05
    assert rows["L12 pc_load70"]["missing"] and rows["L12 pc backoff3"]["missing"]


def test_secondary_needs_the_same_networks(tmp_path):
    write(tmp_path, "m", f"directed_iid_{A.PAIR}", [-1.0, -2.0, -1.5])
    write(tmp_path, "m", f"undirected_iid_{A.PAIR}", [-1.0, -2.0])
    write(tmp_path, "m", f"from_dirgnn_pc_directed_iid_{A.PAIR}", [-1.0, -2.0], feat="features_draft")
    rows, skipped = A.secondary(A.load(tmp_path))
    assert rows == [] and skipped[0]["twin"] == "undirected"


def test_same_length_but_other_networks_is_not_paired(tmp_path):
    write(tmp_path, "dirgnn_pc", f"nets110-129_directed_iid_{A.PAIR}", [-1.0, -2.0], nets=[110, 111])
    write(tmp_path, "dirgnn_pc", f"nets110-129_undirected_iid_{A.PAIR}", [-1.0, -2.0], nets=[110, 112])
    rows = {r["test"]: r for r in A.primary(A.load(tmp_path))}
    assert rows["L12 pc"]["nets_differ"]


def test_seeds_and_early_paths_are_skipped(tmp_path):
    write(tmp_path, "dirgnn_pc", f"directed_iid_{A.PAIR}", [-1.0, -2.0], extra=("seeds3",))
    write(tmp_path, "dirgnn_pc", f"undirected_iid_{A.PAIR}", [-1.0, -2.0], extra=("early_1s",))
    assert A.load(tmp_path) == {}


def test_tost_margin_zero_without_gain():
    assert A.tost(np.array([0.0, 0.1, -0.1]), 0.0) == 1.0
