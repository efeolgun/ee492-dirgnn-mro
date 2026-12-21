"""Statistics table over every stored paired test of the Dir-GNN study (run register R65, R66; gap review G1-G4).

Run from the repository root:  uv run python experiments/dirgnn/stats.py
Reads experiments/results/*/screen.json (directed gate and per-edge headroom, per network, minus the best common
setting) and every front_*.json (a closed loop's distance to the network's own flat front, per network). Per test:
n, mean and 95 % t interval, the t test p, an exact sign test p over the networks that are not exactly 0 (the
gates are zero-inflated: most networks give exactly 0), Holm and Benjamini-Hochberg adjusted p over all tests, the
smallest TOST equivalence margin at alpha 0.05 (the larger end of the 90 % interval), the effect a test of this
size detects with 80 % power (MDE80), and 10 % of the model's best common problems per run (the equivalence margin
of the register). Per model: the calibration label, the state-2 HOF % at W = 0 over TR 36.839 Set 2's 3.705 %
(0.5-2x "calibrated", above "stress test", below "under"; our labelling rule, agreed with 07.12.2026, not a
3GPP tolerance). Writes experiments/results/stats_table.json and prints a Markdown table.
"""
import json
import pathlib

import numpy as np
from scipy import stats

RESULTS = pathlib.Path(__file__).resolve().parents[1] / "results"
CALIBRATED = (0.5, 2.0)


def calibration_label(calibration):
    """State-2 HOF % over TR 36.839's Set 2 value (Table 5.5.1.2.1, 3.705 %, as screen.py stores it) and its label."""
    if not calibration or "hof_state2_pct" not in calibration:
        return None, None
    ratio = calibration["hof_state2_pct"] / calibration["tr36839_set2_pct"][0]
    label = "calibrated" if CALIBRATED[0] <= ratio <= CALIBRATED[1] else ("stress test" if ratio > 1 else "under")
    return round(ratio, 2), label


def paired_test(d):
    d = np.asarray(d, dtype=float)
    n, m = len(d), float(d.mean())
    se = float(d.std(ddof=1) / np.sqrt(n))
    t975, t95, t80 = (float(stats.t.ppf(q, n - 1)) for q in (0.975, 0.95, 0.80))
    p = (1.0 if m == 0 else 0.0) if se == 0 else float(2 * stats.t.sf(abs(m / se), n - 1))
    nonzero = d[d != 0]
    sign_p = float(stats.binomtest(int((nonzero < 0).sum()), len(nonzero)).pvalue) if len(nonzero) else 1.0
    return {"n": n, "mean": m, "ci95": [m - t975 * se, m + t975 * se], "p": p, "sign_p": sign_p,
            "negative": int((d < 0).sum()), "zeros": int((d == 0).sum()), "positive": int((d > 0).sum()),
            "tost_margin": max(abs(m - t95 * se), abs(m + t95 * se)), "mde80": (t975 + t80) * se}


def holm(p):
    order = np.argsort(p)
    adj, running = np.empty(len(p)), 0.0
    for k, i in enumerate(order):
        running = max(running, min(1.0, (len(p) - k) * p[i]))
        adj[i] = running
    return adj


def benjamini_hochberg(p):
    order = np.argsort(p)[::-1]
    adj, running = np.empty(len(p)), 1.0
    for k, i in enumerate(order):
        running = min(running, p[i] * len(p) / (len(p) - k))
        adj[i] = running
    return adj


def collect():
    tests, models = [], {}
    for path in sorted(RESULTS.glob("*/screen.json")):
        s = json.loads(path.read_text())
        model = path.parent.name
        best = min(v["problems"] for v in s["sweep"].values()) if s.get("sweep") else None
        ratio, label = calibration_label(s.get("calibration"))
        models[model] = {"best_common_problems": best, "set2_ratio": ratio, "calibration": label}
        for kind, key, field in (("directed gate", "directed", "directed"), ("per-edge headroom", "headroom",
                                                                               "per_edge")):
            rows = (s.get(key) or {}).get("per_network")
            if rows and len(rows) >= 3:
                tests.append({"model": model, "test": kind, **paired_test([r[field] - r["common"] for r in rows])})
    for path in sorted(RESULTS.glob("*/graph_full/**/front_*.json")):
        f = json.loads(path.read_text())
        per = f.get("minus_own_front_per_net")
        if per and len(per) >= 3:
            model = path.relative_to(RESULTS).parts[0]
            features = "rsrq" if "features_rsrq" in path.parts else "draft"
            tests.append({"model": model, "test": f"front: {features}/{path.parent.name}/{f.get('method')}",
                          **paired_test(per)})
    p = np.array([t["p"] for t in tests])
    for t, h, b in zip(tests, holm(p), benjamini_hochberg(p)):
        best = models.get(t["model"], {}).get("best_common_problems")
        t.update(holm=float(h), bh=float(b), margin_10pct=None if best is None else 0.1 * best)
    return tests, models


def main():
    tests, models = collect()
    (RESULTS / "stats_table.json").write_text(json.dumps({"models": models, "tests": tests}, indent=1))
    print(f"{len(tests)} tests\n")
    print("| model | calibration | test | n | mean [95 % CI] | p | sign p (-/0/+) | Holm | BH | TOST margin | "
          "10 % margin | MDE80 |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for t in tests:
        m = models.get(t["model"], {})
        cal = f"{m.get('calibration')} ({m.get('set2_ratio')}x)" if m.get("calibration") else "-"
        margin = "-" if t["margin_10pct"] is None else f"{t['margin_10pct']:.2f}"
        print(f"| {t['model']} | {cal} | {t['test']} | {t['n']} | {t['mean']:+.2f} [{t['ci95'][0]:+.2f}, "
              f"{t['ci95'][1]:+.2f}] | {t['p']:.3g} | {t['sign_p']:.3g} ({t['negative']}/{t['zeros']}/"
              f"{t['positive']}) | {t['holm']:.3g} | {t['bh']:.3g} | {t['tost_margin']:.2f} | {margin} | "
              f"{t['mde80']:.2f} |")


if __name__ == "__main__":
    main()
