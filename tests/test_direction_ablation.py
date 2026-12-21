"""direction_ablation.py (run register R86) on synthetic offsets: the symmetric / antisymmetric split, the 1 dB grid
bracketing, the level rule, a one-way graph, a zero-width contrast and the pre-registered reading."""
import json
import pathlib
import sys

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
for sub in ("experiments", "experiments/dirgnn"):
    sys.path.insert(0, str(ROOT / sub))

import direction_ablation as A  # noqa: E402


def full_graph(n):
    i, j = np.where(~np.eye(n, dtype=bool))
    return np.array([i, j])


def test_split_keeps_window_or_boundary():
    w = np.array([[0, 3, -1], [0, 0, 2], [1, 2, 0]], dtype=float)
    v = A.versions(w, full_graph(3))
    assert np.array_equal(v["full"], w)
    for name in ("sym_lo", "sym_hi"):
        assert np.array_equal(v[name], v[name].T)  # no direction left
    s = (w + w.T) / 2
    off = ~np.eye(3, dtype=bool)
    assert np.allclose(((v["sym_lo"] + v["sym_hi"]) / 2)[off], s[off])  # floor and ceil bracket s exactly
    assert np.all(v["sym_lo"][off] <= s[off]) and np.all(v["sym_hi"][off] >= s[off])
    assert np.allclose((v["anti"] - v["anti"].T), (w - w.T))  # the boundary shift is kept exactly
    sums = (v["anti"] + v["anti"].T)[off]
    assert np.ptp(sums) <= 1.0  # one level for every pair, up to the half-step the grid forces
    for m in v.values():
        assert np.array_equal(m, np.round(m))  # on the 1 dB grid


def test_even_difference_is_exact():
    w = np.array([[0, 2, 0], [0, 0, 1], [0, 1, 0]], dtype=float)
    v = A.versions(w, full_graph(3))
    assert v["sym_lo"][0, 1] == v["sym_hi"][0, 1] == 1.0


def test_level_rule_ties_toward_zero():
    assert A.nearest_level(0.5, 0.0) == 0.0
    assert A.nearest_level(-0.5, 0.0) == 0.0
    assert A.nearest_level(1.0, 0.5) == 0.5
    assert A.nearest_level(1.2, 0.0) == 1.0


def test_one_way_graph_is_refused():
    with pytest.raises(ValueError):
        A.pairs_of(np.array([[0, 1], [1, 2]]))


def test_zero_width_contrast_has_p_one():
    assert A.contrast([1.0, 1.0, 1.0], [1.0, 1.0, 1.0])["p_greater"] == 1.0


def test_contrast_is_one_sided():
    worse = A.contrast([2.0, 3.0, 2.5, 3.5], [0.0, 0.0, 0.0, 0.0])["p_greater"]
    better = A.contrast([-2.0, -3.0, -2.5, -3.5], [0.0, 0.0, 0.0, 0.0])["p_greater"]
    assert worse < 0.01 and better > 0.99


def test_tost():
    rng = np.random.default_rng(0)
    assert A.tost(rng.normal(0.0, 0.1, 30), 0.5) < 0.05
    assert A.tost(rng.normal(1.0, 0.1, 30), 0.5) > 0.05


def ablation(tmp_path, name, d_lo, d_hi, full=-5.0):
    """A synthetic direction_ablation.json: per-network sym_lo / sym_hi minus full, and the full front distance."""
    d = {"sym_lo": np.asarray(d_lo, float), "sym_hi": np.asarray(d_hi, float), "anti": np.zeros(len(d_lo))}
    r = {"model": "m", "run": name,
         "versions": {"full": {"minus_own_front_per_net": [full] * len(d_lo)}},
         "minus_full": {v: A.contrast(x, np.zeros(len(x))) for v, x in d.items()},
         "minus_full_per_net": {v: x.tolist() for v, x in d.items()}}
    p = tmp_path / f"{name}.json"
    p.write_text(json.dumps(r))
    return p


def test_reading(tmp_path):
    rng = np.random.default_rng(1)
    big = [ablation(tmp_path, f"b{k}", rng.normal(3, 1, 10), rng.normal(2.5, 1, 10)) for k in range(3)]
    assert A.table(big)["reading"].startswith("the learned controller's gain depends")
    one_side = big[:2] + [ablation(tmp_path, "o", rng.normal(3, 1, 10), rng.normal(0, 1, 10))]
    assert A.table(one_side)["reading"] == "undecided"  # sym_hi does not lose in one set
    small = [ablation(tmp_path, f"s{k}", rng.normal(0, 0.05, 15), rng.normal(0, 0.05, 15)) for k in range(2)]
    assert A.table(small, small)["reading"].startswith("direction not needed")
    assert A.table(small)["reading"] == "undecided"  # without a pooled equivalence test


# R90 (--subsets): D from a synthetic boost set, per-level matching, seeds, grid, reading.

def synthetic_w(n=9, seed=3):
    rng = np.random.default_rng(seed)
    w = rng.integers(-3, 4, size=(n, n)).astype(float)
    np.fill_diagonal(w, 0.0)
    return w


def level(w, p):
    return abs(w[p] - w[p[::-1]]) / 2


def test_d_is_pairs_with_exactly_one_boosted_cell():
    w, boosted = synthetic_w(), {0, 4}
    sub = A.matched_subsets(w, full_graph(9), boosted, net=100)
    expect = [(i, j) for i in range(9) for j in range(i + 1, 9) if (i in boosted) != (j in boosted)]
    assert sub["D"] == expect


def test_matched_subsets_are_disjoint_from_d_and_carry_the_same_levels():
    w, boosted = synthetic_w(), {0, 4}
    sub = A.matched_subsets(w, full_graph(9), boosted, net=100)
    d = set(sub["D"])
    assert set(sub["dstar"]) <= d
    levels_d = sorted(level(w, p) for p in sub["dstar"])
    assert all(level(w, p) > 0 for p in sub["dstar"])
    assert len(sub["rstar"]) == A.K_RANDOM
    for r in sub["rstar"]:
        assert not set(r) & d
        assert len(set(r)) == len(r)
        assert sorted(level(w, p) for p in r) == levels_d


def test_m_v_is_the_smaller_group_per_level():
    w, boosted = synthetic_w(), {0, 4}
    sub = A.matched_subsets(w, full_graph(9), boosted, net=100)
    pairs = A.pairs_of(full_graph(9))
    for v, m in sub["m_per_level_dB"].items():
        n_d = sum(1 for p in pairs if (p[0] in boosted) != (p[1] in boosted) and level(w, p) == float(v))
        n_o = sum(1 for p in pairs if (p[0] in boosted) == (p[1] in boosted) and level(w, p) == float(v))
        assert m == min(n_d, n_o) and float(v) > 0
    assert sub["dstar_pairs"] == sum(sub["m_per_level_dB"].values())


def test_fixed_seeds_reproduce_and_networks_differ():
    w, boosted = synthetic_w(), {0, 4}
    a = A.matched_subsets(w, full_graph(9), boosted, net=100)
    b = A.matched_subsets(w, full_graph(9), boosted, net=100)
    c = A.matched_subsets(w, full_graph(9), boosted, net=101)
    assert a == b
    assert a["rstar"] != c["rstar"] or a["dstar"] != c["dstar"]


def test_subset_versions_symmetrise_only_the_chosen_pairs():
    w, boosted = synthetic_w(), {0, 4}
    v, sub = A.subset_versions(w, full_graph(9), boosted, net=100)
    assert set(v) == set(A.SUBSET_VERSIONS)
    assert np.array_equal(v["full"], w)
    for name, chosen in [("sym_dstar", sub["dstar"])] + [(f"sym_rstar{k + 1}", r) for k, r in enumerate(sub["rstar"])]:
        chosen = set(chosen)
        for p in A.pairs_of(full_graph(9)):
            q = p[::-1]
            if p in chosen:
                assert v[name][p] == v[name][q] == np.ceil((w[p] + w[q]) / 2)
            else:
                assert v[name][p] == w[p] and v[name][q] == w[q]


def test_sym_hi_of_r86_is_symmetrise_on_all_pairs():
    w = synthetic_w()
    g = full_graph(9)
    assert np.array_equal(A.versions(w, g)["sym_hi"], A.symmetrise(w, A.pairs_of(g)))
    assert np.array_equal(A.versions(w, g)["sym_lo"], A.symmetrise(w, A.pairs_of(g), np.floor))


def test_off_grid_offsets_are_refused():
    w = synthetic_w()
    w[0, 1] = 0.5
    with pytest.raises(ValueError):
        A.matched_subsets(w, full_graph(9), {0}, net=100)


def test_modes_use_separate_caches_and_files():
    class Args:
        model, graph, features, run = "m", "full", "rsrq", "r"
    r86, r90 = Args(), Args()
    r86.subsets, r90.subsets = False, True
    assert A.cache_dir(r86).name.startswith("r86_") and A.cache_dir(r90).name.startswith("r90_")
    assert A.outputs(r86) == ("direction_ablation_runs.csv", "direction_ablation_simulated.json", "direction_ablation.json")
    assert set(A.outputs(r86)).isdisjoint(A.outputs(r90))
    r100 = Args()
    r100.subsets, r100.cre = False, True
    assert A.cache_dir(r100).name.startswith("r100_") and A.outputs(r100)[2] == "cre_ablation.json"


def subset_result(tmp_path, name, d_minus_r):
    loss = {"sym_dstar": [x + 1.0 for x in d_minus_r]} | {f"sym_rstar{k}": [1.0] * len(d_minus_r)
                                                          for k in range(1, A.K_RANDOM + 1)}
    ho = {n: np.full(len(d_minus_r), 50.0) for n in A.SUBSET_VERSIONS}
    p = tmp_path / f"{name}.json"
    p.write_text(json.dumps({"primary": A.subset_primary(loss, ho)}))
    return p


def test_subset_primary_and_reading(tmp_path):
    big = [2.0, 3.0, 2.5, 3.5, 2.2, 2.8, 3.1, 2.4, 2.9, 3.3]
    none = [0.3, -0.2, 0.1, -0.4, 0.2, -0.1, 0.0, 0.3, -0.3, 0.1]
    ref, flat = subset_result(tmp_path, "ref", big), subset_result(tmp_path, "flat", none)
    r = json.loads(ref.read_text())["primary"]
    assert np.allclose(r["dstar_minus_mean_rstar_per_net"], big)
    assert r["loss_rstar_sd_over_k_per_net"] == [0.0] * 10
    assert "geometry-defined pairs" in A.subset_table(ref, ref)["reading"]
    assert A.subset_table(ref, flat)["reading"].startswith("not shown")
    assert A.subset_table(flat, ref)["reading"].startswith("not interpreted")


def test_cre_form_recovers_cell_biases_and_keeps_the_grid():
    n = 5
    c = np.array([2.0, -1.0, 0.0, 1.0, -2.0])
    w = 1.0 + c[None, :] - c[:, None]  # W_ij = L + c_j - c_i, L = 1
    np.fill_diagonal(w, 0.0)
    edges = np.array([(i, j) for i in range(n) for j in range(n) if i != j]).T
    out, fitted = A.cre_versions(w, edges)
    assert np.allclose(fitted, c)
    assert np.array_equal(out["cre"], w) and np.array_equal(out["full"], w)


def test_cre_form_of_a_non_cell_pattern_is_one_bias_per_cell():
    rng = np.random.default_rng(3)
    n = 6
    w = rng.integers(-3, 4, (n, n)).astype(float)
    np.fill_diagonal(w, 0.0)
    edges = np.array([(i, j) for i in range(n) for j in range(n) if i != j]).T
    out, c = A.cre_versions(w, edges)
    v = out["cre"]
    level = v[0, 1] - (c[1] - c[0])
    for i in range(n):
        for j in range(n):
            if i != j:
                assert v[i, j] == level + c[j] - c[i]


def test_half_toward_zero_ignores_float_noise():
    """R100 tie rule (found at G4): exact halves go toward 0, also when least squares leaves float noise."""
    x = np.array([0.5, -0.5, 1.5, -1.5000000001, -0.4999999999, 2.51, -0.49, 0.0, -0.2])
    out = A.half_toward_zero(x)
    assert out.tolist() == [0.0, 0.0, 1.0, -1.0, 0.0, 3.0, 0.0, 0.0, 0.0]
    assert not np.signbit(out).any() or (out[np.signbit(out)] != 0).all()  # no -0.0 (cache keys hash the bytes)
