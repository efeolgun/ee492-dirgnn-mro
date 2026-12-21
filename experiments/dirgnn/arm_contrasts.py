"""Directed Dir-GNN minus its undirected and no-message-passing (MLP) twins at equal handovers (run register R89; the
formal test of ledger L12 / L13 / L14 under defs-v2, pre-registration in the development records).

Run from the repository root after the closed loops and their front checks (front.py):
    uv run python experiments/dirgnn/arm_contrasts.py
Per closed-loop folder with a front_dirgnn.json, the per-network distance to the network's own flat front at the run's
handovers (front.py). A contrast is directed minus a twin of the same model, features, update rule and networks (and
the same transfer source), per network: mean, 95 % t interval, two-sided t test p, and TOST equivalence within
+-10 % of the directed arm's own front gain (project convention, as R86 / R87).
Primary family (Holm over its 8 tests, pre-registration section 3): L12 and L13 on the rsrq pair rule for dirgnn_pc
(the independent nets 110-129) and dirgnn_pc_load70 (100-109, discovery), and on the backoff3 rule for dirgnn_pc
(nets 110-129); L14 = the transferred (from dirgnn_pc)
directed minus MLP on dirgnn_pc_load70, pair and backoff3 rules, nets 110-129. Descriptive: the PC-based tests with
nets 100-129 pooled (no Holm; the discovery nets 100-109 included), and every available contrast with Holm over all of
them (secondary). Writes experiments/results/arm_contrasts.json and prints a Markdown table.
"""
import json
import pathlib
import re

import numpy as np
from scipy import stats

from stats import holm

RESULTS = pathlib.Path(__file__).resolve().parents[1] / "results"
NAME = re.compile(r"^(?P<src>from_\w+?_)?(?P<nets>nets\d+-\d+_)?(?P<var>directed|undirected|no_mp)_iid_(?P<rule>.+)$")
TWINS = ("undirected", "no_mp")
MARGIN_SHARE = 0.10
PAIR, BACKOFF = "greedy_delta1_pair_lam1", "greedy_delta1_backoff3_lam1"
PRIMARY = [  # (label, model, features, transfer source, rule, twin, net sets pooled)
    ("L12 pc", "dirgnn_pc", "rsrq", "", PAIR, "undirected", ("nets110-129_",)),
    ("L12 pc_load70", "dirgnn_pc_load70", "rsrq", "", PAIR, "undirected", ("",)),
    ("L13 pc", "dirgnn_pc", "rsrq", "", PAIR, "no_mp", ("nets110-129_",)),
    ("L13 pc_load70", "dirgnn_pc_load70", "rsrq", "", PAIR, "no_mp", ("",)),
    ("L12 pc backoff3", "dirgnn_pc", "rsrq", "", BACKOFF, "undirected", ("nets110-129_",)),
    ("L13 pc backoff3", "dirgnn_pc", "rsrq", "", BACKOFF, "no_mp", ("nets110-129_",)),
    ("L14 transfer pair", "dirgnn_pc_load70", "rsrq", "from_dirgnn_pc_", PAIR, "no_mp", ("nets110-129_",)),
    ("L14 transfer backoff3", "dirgnn_pc_load70", "rsrq", "from_dirgnn_pc_", BACKOFF, "no_mp", ("nets110-129_",)),
]
POOLED = [(label + " (nets 100-129 pooled)", model, feat, src, rule, twin, ("", "nets110-129_"))
          for label, model, feat, src, rule, twin, sets in PRIMARY if sets == ("nets110-129_",)]


def load(results=RESULTS):
    """{(model, features, source, nets, variant, rule): (network ids, per-network front distances)}. Paths with a
    part that starts with "early_" or "seeds" (other labels or training seeds, pre-registration section 6) are skipped."""
    out = {}
    for f in results.glob("*/graph_full/**/closed_loop/*/front_dirgnn.json"):
        m = NAME.match(f.parent.name)
        rel = f.relative_to(results).parts
        feats = [p.removeprefix("features_") for p in rel if p.startswith("features_")]
        d = json.loads(f.read_text())
        if not m or "minus_own_front_per_net" not in d or any(p.startswith(("early_", "seeds")) for p in rel):
            continue
        out[(rel[0], feats[0] if feats else "draft", m["src"] or "", m["nets"] or "", m["var"], m["rule"])] = \
            (list(d["nets"]), np.array(d["minus_own_front_per_net"]))
    return out


def tost(d, margin):
    """Larger of the two one-sided t test p values for |mean d| < margin (1 if the margin is not positive)."""
    if margin <= 0:
        return 1.0
    if np.allclose(d, d[0]):
        return 0.0 if abs(d[0]) < margin else 1.0
    return float(max(stats.ttest_1samp(d, -margin, alternative="greater").pvalue,
                     stats.ttest_1samp(d, margin, alternative="less").pvalue))


def contrast(own, twin):
    """Directed minus twin per network, with the directed arm's own front gain for the margin."""
    d = own - twin
    t = stats.t.ppf(0.975, len(d) - 1)
    se = d.std(ddof=1) / np.sqrt(len(d))
    p = 1.0 if se == 0 else float(2 * stats.t.sf(abs(d.mean() / se), len(d) - 1))
    margin = MARGIN_SHARE * max(0.0, -float(own.mean()))
    return {"n": len(d), "mean": float(d.mean()), "ci": [float(d.mean() - t * se), float(d.mean() + t * se)], "p": p,
            "directed_front": float(own.mean()), "margin": margin, "tost_p": tost(d, margin)}


def reading(row):
    if row["p_holm"] < 0.05:
        return "directed better" if row["mean"] < 0 else "directed worse"
    return "equivalent within 10 %" if row["tost_p"] < 0.05 else "undecided"


def primary(fronts, tests=PRIMARY, adjust=True):
    """The pre-registered tests with Holm over them; with adjust False (the pooled sets) no Holm and no reading."""
    rows = []
    for label, model, feat, src, rule, twin, sets in tests:
        pairs = [(fronts.get((model, feat, src, n, "directed", rule)), fronts.get((model, feat, src, n, twin, rule)))
                 for n in sets]
        if any(a is None or b is None for a, b in pairs):
            rows.append({"test": label, "missing": True})
            continue
        if any(a[0] != b[0] for a, b in pairs):
            rows.append({"test": label, "missing": True, "nets_differ": True})
            continue
        own, other = np.concatenate([a[1] for a, _ in pairs]), np.concatenate([b[1] for _, b in pairs])
        rows.append({"test": label, "twin": twin, **contrast(own, other)})
    done = [r for r in rows if not r.get("missing")]
    for r, a in zip(done, holm([r["p"] for r in done]) if done and adjust else []):
        r["p_holm"] = float(a)
        r["reading"] = reading(r)
    return rows


def secondary(fronts):
    rows, skipped = [], []
    for (model, feat, src, nets, var, rule), (ids, own) in sorted(fronts.items()):
        if var != "directed":
            continue
        for twin in TWINS:
            other = fronts.get((model, feat, src, nets, twin, rule))
            if other is None:
                continue
            key = {"model": model, "features": feat, "source": src, "nets": nets, "rule": rule, "twin": twin}
            if other[0] != ids:
                skipped.append(key)
                continue
            rows.append({**key, **contrast(own, other[1])})
    for r, a in zip(rows, holm([r["p"] for r in rows]) if rows else []):
        r["p_holm"] = float(a)
        r["reading"] = reading(r)
    return rows, skipped


def main():
    fronts = load()
    rows, skipped = secondary(fronts)
    out = {"primary": primary(fronts), "pooled_descriptive": primary(fronts, POOLED, adjust=False),
           "secondary": rows, "secondary_skipped_nets_differ": skipped}
    (RESULTS / "arm_contrasts.json").write_text(json.dumps(out, indent=1))
    print("| test | n | directed - twin | 95 % CI | p | Holm | margin | TOST p | reading |")
    print("|---|---|---|---|---|---|---|---|---|")
    for r in out["primary"]:
        if r.get("missing"):
            print(f"| {r['test']} | {'networks differ' if r.get('nets_differ') else 'missing'} | | | | | | | |")
            continue
        print(f"| {r['test']} | {r['n']} | {r['mean']:+.2f} | [{r['ci'][0]:+.2f}, {r['ci'][1]:+.2f}] | {r['p']:.3g} | "
              f"{r['p_holm']:.3g} | {r['margin']:.2f} | {r['tost_p']:.3g} | {r['reading']} |")
    print(f"\nsecondary: {len(rows)} contrasts, Holm over all of them; {len(skipped)} skipped, networks differ "
          "(arm_contrasts.json)")


if __name__ == "__main__":
    main()
