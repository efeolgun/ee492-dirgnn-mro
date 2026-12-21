"""Direction ablation of a closed loop's final offsets (run register R86; pre-registration
the development records, review validity check before any run).

Run from the repository root after loop.py and front.py, in two steps (a process cannot change its cache):
    uv run python experiments/dirgnn/direction_ablation.py --model dirgnn_pc --graph full --features rsrq \
        --run directed_iid_greedy_delta1_pair_lam1 --simulate
    uv run python experiments/dirgnn/direction_ablation.py --model dirgnn_pc --graph full --features rsrq \
        --run directed_iid_greedy_delta1_pair_lam1
    uv run python experiments/dirgnn/direction_ablation.py --table PATH ...   (the pre-registered reading)
--simulate runs all four versions in an empty cache (<model>/cache/r86_<run>/, review R2), so "full" is simulated
again and its identity check is real; the second step scores them against the flat front of the model's cache
(re-simulated from scratch at R82 G4).

With Ocn = W[serving, n] in the A3 entering condition (TS 36.331 5.5.4.4, mro/a3.py) the handover i -> j uses the
hysteresis Hys - W_ij. Per pair, s = (W_ij + W_ji) / 2 sets the ping-pong window 2 (Hys - s) and a = (W_ij - W_ji) / 2
moves the boundary (the split of screen.py section 5). From each network's final offsets (summary.json "finals"):
  full      the offsets themselves; must give the loop's "dirgnn" test rows exactly (identity check, else stop);
  sym_lo    both directions floor(s): direction removed, window kept (s is a half-integer when W_ij - W_ji is odd,
  sym_hi    both directions ceil(s);     the 1 dB Q-OffsetRange grid, mro/qoffset.py; the two bracket it);
  anti      W_ij = L + a, W_ji = L - a, L the value nearest the network's mean s that keeps both on the 1 dB grid
            (ties toward 0, as mro/qoffset.py): direction kept, window flattened.
Each version also changes which neighbour wins when several are ready (the largest A3 margin, mro/handover.py), so
its effect includes target choice, not only each pair's band. Same test runs (traffic + 50..59). Measure: each
version's distance to the network's own flat front at its handovers (front.py); contrast per network: version minus
full, mean with a 95 % t interval and the one-sided paired t test p (H1: version worse than full).
Reading (pre-registration section 3): "needed" when, in every set, max(p_sym_lo, p_sym_hi) < 0.05 (an
intersection-union test, no multiplicity correction); "not needed" by TOST on the pooled sets given with
--pooled, margin 10 % of the pooled full front gain (project convention); otherwise "undecided".
Also, per version (section 6, A2, added after the runs started): raw problems, handovers, attempts (handovers + state-2
failures) and too-late per run, their per-network difference to full, and whether the version's handovers are below
full's (then the front distance is conservative toward "not needed"); "not needed" is stated only with these.
Writes direction_ablation_runs.csv and direction_ablation.json next to the run's test_runs.csv.

--cre (run register R100; pre-registration in the development records): the
versions "full" and "cre" only, the CRE form of the final offsets: c = least-squares fit of a_ij ~ c_j - c_i over the
pairs (sum c = 0), W_ij = L + round(c_j) - round(c_i) with L as in "anti" (the grid value nearest the mean s): one bias
per cell and one common value. Fresh cache <model>/cache/r100_<run>/; outputs cre_ablation_runs.csv,
cre_ablation_simulated.json, cre_ablation.json; the score adds cre - anti per network from the run's R86
direction_ablation.json when it exists (same flat front, deterministic runs).
--subsets (run register R90; pre-registration in the development records): instead
of the four R86 versions, SYM_hi on a subset of pairs only. D = the pairs with exactly one boosted cell (the cells the
simulator boosts, interference_weight > 1; fixed by geometry, not by W). For each |a| level v > 0, m_v = min(#D pairs,
#non-D pairs at v); D* = m_v D pairs per level, R*_1..R*_K = m_v non-D pairs per level, so D* and every R*_k carry the
same |a| multiset. Fresh cache <model>/cache/r90_<run>/; outputs direction_subsets_runs.csv, direction_subsets.json.
Primary (per set): per network loss(D*) - mean_k loss(R*_k), loss = front distance minus full's; one-sided paired t.
--subsets --table REFERENCE TEST gives the pre-registered reading (the test set is read only if the reference is > 0).
"""
import argparse
import json
import pathlib

import numpy as np
import pandas as pd
from scipy.stats import ttest_1samp

import data as D
from data import C
from front import flat_front, own_front_distance
from headroom import test_rows
from mro.qoffset import round_cio_matrix
from mro.simulator import simulate as episode

VERSIONS = ("full", "sym_lo", "sym_hi", "anti")
PRIMARY = ("sym_lo", "sym_hi")
K_RANDOM = 10
CRE_VERSIONS = ("full", "cre")
SUBSET_VERSIONS = ("full", "sym_dstar") + tuple(f"sym_rstar{k}" for k in range(1, K_RANDOM + 1))


def pairs_of(edges):
    """Unordered pairs (i < j) of a graph whose edges come in both directions (graph "full")."""
    e = {(int(i), int(j)) for i, j in zip(*edges)}
    if any((j, i) not in e for i, j in e):
        raise ValueError("direction ablation needs both directions of every pair on the graph")
    return sorted((i, j) for i, j in e if i < j)


def nearest_level(m, frac):
    """The value L with L - frac whole that is nearest to m; ties toward 0."""
    lo = np.floor(m - frac) + frac
    hi = lo + 1.0
    return lo if (abs(m - lo), abs(lo)) < (abs(m - hi), abs(hi)) else hi


def symmetrise(w, pairs, f=np.ceil):
    """w with both directions of each pair in `pairs` set to f(s), s = (W_ij + W_ji) / 2; other pairs unchanged."""
    v = w.copy()
    for p in pairs:
        v[p] = v[p[::-1]] = f((w[p] + w[p[::-1]]) / 2)
    return v


def check_grid(out):
    for name, v in out.items():
        if not np.array_equal(round_cio_matrix(v), v):
            raise ValueError(f"{name}: offsets off the Q-OffsetRange grid")
    return out


def matched_subsets(w, edges, boosted, net, k=K_RANDOM):
    """R90 section 2: D, D* and the per-|a|-level matched non-D subsets R*_1..R*_k of one network.
    Levels are in half-dB units, 2|a| = |W_ij - W_ji| (whole dB on the grid); seeds rng([90, net, 0 or k, level])."""
    pairs = pairs_of(edges)
    if not np.array_equal(round_cio_matrix(w), w):
        raise ValueError("final offsets off the Q-OffsetRange grid")
    level = {p: int(abs(w[p] - w[p[::-1]])) for p in pairs}
    in_d = {p: (p[0] in boosted) != (p[1] in boosted) for p in pairs}

    def pick(group, m, seed):
        idx = np.random.default_rng(seed).choice(len(group), m, replace=False)
        return [group[i] for i in sorted(idx)]

    dstar, rstar, m_v = [], [[] for _ in range(k)], {}
    for v in sorted({level[p] for p in pairs if level[p] > 0}):
        d = [p for p in pairs if in_d[p] and level[p] == v]
        nd = [p for p in pairs if not in_d[p] and level[p] == v]
        m_v[v] = min(len(d), len(nd))
        if m_v[v]:
            dstar += pick(d, m_v[v], [90, net, 0, v])
            for i in range(k):
                rstar[i] += pick(nd, m_v[v], [90, net, i + 1, v])
    d_all = [p for p in pairs if in_d[p]]
    abs_a = sum(level[p] for p in d_all) / 2
    return {"D": d_all, "dstar": sorted(dstar), "rstar": [sorted(r) for r in rstar],
            "m_per_level_dB": {str(v / 2): m for v, m in m_v.items()},
            "dstar_pairs": len(dstar), "dstar_share_of_D_abs_a": sum(level[p] for p in dstar) / 2 / abs_a if abs_a else 0.0,
            "distinct_rstar": len({tuple(sorted(r)) for r in rstar})}


def subset_versions(w, edges, boosted, net):
    """full, SYM_hi on D* and SYM_hi on each R*_k (R90), with the subsets' description."""
    sub = matched_subsets(w, edges, boosted, net)
    out = {"full": w.copy(), "sym_dstar": symmetrise(w, sub["dstar"])}
    out |= {f"sym_rstar{k + 1}": symmetrise(w, r) for k, r in enumerate(sub["rstar"])}
    return check_grid(out), sub


def versions(w, edges):
    """full, sym_lo, sym_hi and anti offset matrices of one network's final offsets w (N x N, dB)."""
    pairs = pairs_of(edges)
    s = {p: (w[p] + w[p[::-1]]) / 2 for p in pairs}
    m = float(np.mean(list(s.values())))
    out = {"full": w.copy()}
    for name, f in (("sym_lo", np.floor), ("sym_hi", np.ceil)):
        out[name] = symmetrise(w, pairs, f)
    v = w.copy()
    for p in pairs:
        a = (w[p] - w[p[::-1]]) / 2
        level = nearest_level(m, a % 1.0)
        v[p], v[p[::-1]] = level + a, level - a
    out["anti"] = v
    return check_grid(out)


CRE_TOST_MARGIN = 0.49  # R100 prereg amendment (review W5): 10 % of the PC 110-129 pair loop gain, -4.93 (L2)


def cre_biases(w, pairs, n):
    """Least-squares c (sum 0) with c_j - c_i closest to a_ij = (W_ij - W_ji) / 2 over the pairs (i, j)."""
    a = np.zeros((len(pairs) + 1, n))
    b = np.zeros(len(pairs) + 1)
    for k, (i, j) in enumerate(pairs):
        a[k, j], a[k, i], b[k] = 1.0, -1.0, (w[i, j] - w[j, i]) / 2
    a[-1] = 1.0  # sum c = 0 fixes the common shift
    return np.linalg.lstsq(a, b, rcond=None)[0]


def half_toward_zero(x):
    """x rounded to whole dB, an exact half toward 0 (R100 amendment, found at G4: the least-squares biases are
    multiples of 1/26, so +-0.5 is common, and np.round's half-to-even then depends on float noise). Rounding to
    6 decimals first removes that noise."""
    x = np.round(np.asarray(x, dtype=float), 6)
    return np.sign(x) * np.ceil(np.abs(x) - 0.5) + 0.0  # + 0.0: no -0.0 (cache keys hash the bytes)


def cre_versions(w, edges):
    """full and cre offset matrices of one network's final offsets w (R100), with the fitted biases."""
    pairs = pairs_of(edges)
    m = round(float(np.mean([(w[p] + w[p[::-1]]) / 2 for p in pairs])), 6)
    c = half_toward_zero(cre_biases(w, pairs, w.shape[0]))
    level = nearest_level(m, 0.0)
    v = w.copy()
    for i, j in pairs:
        v[i, j], v[j, i] = level + c[j] - c[i], level + c[i] - c[j]
    return check_grid({"full": w.copy(), "cre": v}), c


def cre_fit(w, edges, v):
    """How well one bias per cell explains the learned border shifts a_ij (R100, review W6): the share of sum a_ij^2
    left by the unrounded least-squares fit, and the cre offsets beyond the loop's range and the common sweep's."""
    pairs = pairs_of(edges)
    c = cre_biases(w, pairs, w.shape[0])
    a = np.array([(w[i, j] - w[j, i]) / 2 for i, j in pairs])
    fit = np.array([c[j] - c[i] for i, j in pairs])
    vals = v[edges[0], edges[1]]
    return {"residual_share": float(((a - fit) ** 2).sum() / (a ** 2).sum()) if (a ** 2).sum() else 0.0,
            "beyond_loop_range": int((np.abs(vals) > D.W_MAX_DB).sum()),
            "beyond_common_sweep": int(((vals < -3) | (vals > 5)).sum())}


def contrast(x, y):
    """x - y per network: mean with its 95 % t interval, one-sided p for x worse (larger) than y."""
    d = np.asarray(x) - np.asarray(y)
    p = 1.0 if np.allclose(d, d[0]) else float(ttest_1samp(d, 0.0, alternative="greater").pvalue)
    return {"mean_ci": C.mean_ci(d), "p_greater": p}


def tost(d, margin):
    """Equivalence of d to 0 within +-margin: the larger of the two one-sided t test p values."""
    d = np.asarray(d)
    if np.allclose(d, d[0]):
        return 0.0 if abs(d[0]) < margin else 1.0
    return float(max(ttest_1samp(d, -margin, alternative="greater").pvalue,
                     ttest_1samp(d, margin, alternative="less").pvalue))


def cache_dir(args):
    tag = "r90" if args.subsets else "r100" if getattr(args, "cre", False) else "r86"
    return D.ROOT / "experiments" / "results" / args.model / "cache" / f"{tag}_{args.graph}_{args.features}_{args.run}"


def outputs(args):
    """(runs csv, simulated json, result json) file names of the mode."""
    stem = "direction_subsets" if args.subsets else "cre_ablation" if getattr(args, "cre", False) else "direction_ablation"
    return f"{stem}_runs.csv", f"{stem}_simulated.json", f"{stem}.json"


def boosted_cells(net):
    """The cells the simulator boosts in network `net` (interference_weight > 1; as screen.py's "pa" direction)."""
    w = episode(C.LARGE, C.obs_traffic(net, 1)[0], 0, channel=C.CHANNEL, network_seed=net).interference_weight
    cells = set(np.flatnonzero(w > 1.0).tolist())
    if len(cells) != C.CHANNEL.interference_boost_cells:
        raise ValueError(f"net {net}: {len(cells)} boosted cells, model sets {C.CHANNEL.interference_boost_cells}")
    return cells


def simulate(args):
    """All four versions in an empty cache, and the identity check of "full" against the loop's test rows."""
    cache = cache_dir(args)
    if any(cache.glob("*.pkl")) and not args.resume:
        raise SystemExit(f"{cache} is not empty: the identity check needs fresh runs (use --resume after a restart)")
    D.setup(args.model, args.graph, args.features, early_window_s=args.early_window, cache=cache)
    folder = D.RESULTS / "closed_loop" / args.run
    loop = json.load(open(folder / "summary.json"))
    rows, beyond, half_level, subsets, biases = [], {}, 0, {}, {}
    for net in loop["summary"]["args"]["nets"]:
        final = loop["finals"][str(net)]
        edges = np.array(final["edges"])
        w = np.zeros((D.N, D.N))
        w[edges[0], edges[1]] = final["dirgnn_offsets"]
        half_level += sum(int((w[p] - w[p[::-1]]) % 2 == 1) for p in pairs_of(edges))
        if args.subsets:
            versions_of_net, sub = subset_versions(w, edges, boosted_cells(net), net)
            subsets[str(net)] = {k: v for k, v in sub.items() if k not in ("D", "rstar")} | {"D_pairs": len(sub["D"])}
        elif args.cre:
            versions_of_net, c = cre_versions(w, edges)
            biases[str(net)] = {"rounded_dB": [float(x) for x in c], **cre_fit(w, edges, versions_of_net["cre"])}
        else:
            versions_of_net = versions(w, edges)
        for name, v in versions_of_net.items():
            beyond[name] = beyond.get(name, 0) + int((np.abs(v[edges[0], edges[1]]) > D.W_MAX_DB).sum())
            rows += test_rows(net, name, C.runs(C.jobs_for(C.LARGE, net, C.test_traffic(net), D.HYS_DB, D.TTT, v)))
    test = pd.DataFrame(rows)
    cols = ["too_late", "too_early", "wrong_cell", "ping_pong", "problems", "handovers"]
    full = test[test.method == "full"].set_index(["net", "traffic"])[cols].sort_index()
    old = pd.read_csv(folder / "test_runs.csv")
    old = old[old.method == "dirgnn"].set_index(["net", "traffic"])[cols].sort_index()
    if not np.array_equal(full.to_numpy(dtype=float), old.to_numpy(dtype=float)) or not full.index.equals(old.index):
        raise SystemExit("identity check failed: fresh 'full' runs differ from the loop's dirgnn test rows; R86 stops")
    runs_csv, simulated, _ = outputs(args)
    test.to_csv(folder / runs_csv, index=False)
    info = {"identity_check": "passed (fresh cache)", "cache": str(cache), "rows": len(test),
            "offsets_beyond_loop_range": beyond}
    if args.subsets:
        info["subsets"] = subsets
    elif args.cre:
        info["cre_biases_dB"] = biases
    else:
        info["pairs_with_half_dB_level_in_anti"] = half_level
    with open(folder / simulated, "w") as fh:
        json.dump(info, fh, indent=1)
    print("identity check passed;", len(test), "rows")


def score(args):
    D.setup(args.model, args.graph, args.features, early_window_s=args.early_window)
    folder = D.RESULTS / "closed_loop" / args.run
    runs_csv, simulated, result = outputs(args)
    sim = json.load(open(folder / simulated))
    test = pd.read_csv(folder / runs_csv)
    nets = sorted(test.net.unique().tolist())
    flat = flat_front(nets)
    test["attempts"] = test.handovers + test.hof_state2  # handovers + state-2 failures (R86 section 6, A2)
    per = test.groupby(["method", "net"])[["problems", "handovers", "attempts", "too_late"]].mean()
    out = {"run": args.run, "model": args.model, "nets": nets} | sim | {"versions": {}}
    names = SUBSET_VERSIONS if args.subsets else CRE_VERSIONS if args.cre else VERSIONS
    dist = {}
    for name in names:
        g = per.loc[name].loc[nets]
        dist[name], outside = own_front_distance(flat, g.problems.to_numpy(), g.handovers.to_numpy())
        out["versions"][name] = {"problems_per_run": float(g.problems.mean()),
                                 "handovers_per_run": float(g.handovers.mean()),
                                 "attempts_per_run": float(g.attempts.mean()), "too_late_per_run": float(g.too_late.mean()),
                                 "minus_own_front_at_same_handovers": C.mean_ci(dist[name]),
                                 "minus_own_front_per_net": [float(x) for x in dist[name]], "outside_front": outside}
    out["minus_full"] = {name: contrast(dist[name], dist["full"]) for name in names[1:]}
    full = per.loc["full"].loc[nets]
    out["raw_minus_full"] = {name: {key: C.mean_ci(per.loc[name].loc[nets][key].to_numpy() - full[key].to_numpy())
                                    for key in ("problems", "handovers", "attempts", "too_late")}
                             | {"handovers_below_full": bool(per.loc[name].loc[nets].handovers.mean() < full.handovers.mean())}
                             for name in names[1:]}
    out["minus_full_per_net"] = {name: [float(a - b) for a, b in zip(dist[name], dist["full"])] for name in names[1:]}
    if args.cre:  # R100 (review W5): equivalence of cre and full within 0.49 problems/run, 10 % of the 110-129 gain (L2)
        out["cre_minus_full_tost"] = {"margin": CRE_TOST_MARGIN, "p": tost(out["minus_full_per_net"]["cre"], CRE_TOST_MARGIN)}
    r86 = folder / "direction_ablation.json"
    if args.cre and r86.exists():
        anti = json.load(open(r86))["versions"]["anti"]["minus_own_front_per_net"]
        out["cre_minus_anti_r86"] = contrast(dist["cre"], anti) | {"per_net": [float(a - b) for a, b in
                                                                              zip(dist["cre"], anti)]}
    if args.subsets:
        ho = {name: per.loc[name].loc[nets].handovers.to_numpy() for name in names}
        out["primary"] = subset_primary(out["minus_full_per_net"], ho)
    with open(folder / result, "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps({k: out[k] for k in ("run", "identity_check", "primary" if args.subsets else "minus_full")}, indent=1))


def subset_primary(loss, handovers):
    """R90 section 4: per network loss(D*) - mean_k loss(R*_k), one-sided paired t (H1: D* costs more); also the
    spread of loss(R*_k) over k and the handover change of D* against the R* mean (the size confound)."""
    rstar = np.array([loss[f"sym_rstar{k}"] for k in range(1, K_RANDOM + 1)])  # K x nets
    dstar = np.asarray(loss["sym_dstar"])
    ho_r = np.mean([handovers[f"sym_rstar{k}"] for k in range(1, K_RANDOM + 1)], axis=0)
    return {"dstar_minus_mean_rstar": contrast(dstar, rstar.mean(axis=0)),
            "dstar_minus_mean_rstar_per_net": [float(x) for x in dstar - rstar.mean(axis=0)],
            "loss_dstar_per_net": [float(x) for x in dstar],
            "loss_rstar_mean_per_net": [float(x) for x in rstar.mean(axis=0)],
            "loss_rstar_sd_over_k_per_net": [float(x) for x in rstar.std(axis=0, ddof=1)],
            "loss_rstar_min_max_per_net": [[float(a), float(b)] for a, b in zip(rstar.min(axis=0), rstar.max(axis=0))],
            "handovers_dstar_minus_mean_rstar": C.mean_ci(handovers["sym_dstar"] - ho_r)}


def subset_table(reference, test):
    """R90 reading: the test set is interpreted only if the reference set's contrast is > 0 at p < 0.05."""
    ref, tst = (json.load(open(p))["primary"]["dstar_minus_mean_rstar"] for p in (reference, test))
    out = {"reference": {"file": str(reference)} | ref, "test": {"file": str(test)} | tst}
    if ref["p_greater"] >= 0.05:
        out["reading"] = "not interpreted: the reference set does not show a known direction under this design"
    elif tst["p_greater"] < 0.05:
        out["reading"] = "the test set's symmetrisation loss sits in the geometry-defined pairs (discovery)"
    else:
        out["reading"] = "not shown (low power; not evidence of no direction in the finals)"
    return out


def table(paths, pooled=()):
    """The pre-registered reading over the primary sets (paths); `pooled`: the sets whose networks are pooled for the
    "not needed" equivalence test."""
    res = {str(p): json.load(open(p)) for p in paths}
    rows = [{"run": f"{r['model']}/{r['run']}", "version": v, "minus_full": r["minus_full"][v]["mean_ci"],
             "p_greater": r["minus_full"][v]["p_greater"]} for r in res.values() for v in VERSIONS[1:]]
    per_set = {k: max(r["minus_full"][v]["p_greater"] for v in PRIMARY) for k, r in res.items()}
    out = {"rows": rows, "intersection_union_p": per_set}
    if all(p < 0.05 for p in per_set.values()):
        out["reading"] = "the learned controller's gain depends on its antisymmetric part"
        return out
    if pooled:
        pool = [json.load(open(p)) for p in pooled]
        gain = -np.mean([x for r in pool for x in r["versions"]["full"]["minus_own_front_per_net"]])
        margin = 0.1 * gain
        tost_p = {v: tost([x for r in pool for x in r["minus_full_per_net"][v]], margin) for v in PRIMARY}
        out |= {"tost_margin": float(margin), "tost_p": tost_p}
        if max(tost_p.values()) < 0.05:
            out["reading"] = "direction not needed (equivalent within 10 % of the gain)"
            return out
    out["reading"] = "undecided"
    return out


def main():
    p = argparse.ArgumentParser()
    D.add_arguments(p)
    p.add_argument("--run", help="folder name under closed_loop/")
    p.add_argument("--simulate", action="store_true", help="step 1: simulate the versions in an empty cache")
    p.add_argument("--resume", action="store_true", help="step 1 after a restart: keep the runs already simulated")
    p.add_argument("--table", nargs="+", type=pathlib.Path, help="direction_ablation.json files of the primary sets")
    p.add_argument("--pooled", nargs="*", type=pathlib.Path, default=[], help="sets pooled for the equivalence test")
    p.add_argument("--subsets", action="store_true", help="R90: SYM_hi on D* and on matched random subsets R*")
    p.add_argument("--cre", action="store_true", help="R100: the CRE form of the final offsets (full and cre only)")
    args = p.parse_args()
    if args.table and args.subsets:
        if len(args.table) != 2:
            raise SystemExit("--subsets --table needs two files: REFERENCE TEST")
        print(json.dumps(subset_table(*args.table), indent=1))
    elif args.table:
        print(json.dumps(table(args.table, args.pooled), indent=1))
    elif args.simulate:
        simulate(args)
    else:
        score(args)


if __name__ == "__main__":
    main()
