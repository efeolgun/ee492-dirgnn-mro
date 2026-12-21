"""Checks around the Dir-GNN: is there direction asymmetry to learn, how much of the labels is learnable,
and does the model's response to an offset match the simulator's?

Run from the repository root (after train.py):  uv run python experiments/dirgnn/checks.py [--sampler shift]

H2b, direction asymmetry (pre-stated in the hypothesis log, 04.12.2026): test networks, observation traffic
net*100 + 80..99, Hys 3 dB, the same offset on every edge: -1 dB (Hys_eff 4) for too-late, +3 dB (Hys_eff 0)
for ping-pong [choice: settings with enough events]. Per pair {i, j}, conditional on the pair's total
n = c_ij + c_ji, symmetry means c_ij ~ Bin(n, f_ij / (f_ij + f_ji)), f = offset-free boundary crossings
(exposure). Statistic: sum over pairs of the chi-square terms; p-value by Monte Carlo under symmetry
(the counts are small, so no chi-square approximation). Power: the same test on counts drawn with a rate ratio
r between the two directions (the larger rate on the direction chosen at random per pair), at the observed n.
Replication [added after the first result]: does the direction repeat in two independent halves (runs 80-89,
90-99)? Spearman correlation of the per-pair log rate ratios, pairs with >= 5 crossings each way and >= 3 events
in each half (0.5 added to the counts).
Per-edge constant: on the same runs, the deviance of each run's counts against the per-edge mean over all 20 runs
(in-sample, so optimistic): the best any predictor can do that gives each edge one rate at that W. A predictor
that uses the run's own features (its crossings) can do better.
Counterfactual: features observed on one run at W = 0, offsets set to c on every edge, predicted totals,
against the simulated totals at W = c (traffic + 80..84), c = -3..+3.
"""
import argparse
import json

import numpy as np
from scipy.stats import binomtest, spearmanr

import data as D
from data import C
from loop import load_models, predictor
from train import deviance
from mro.dirgnn.sample import label_matrix
from mro.dirgnn.update import with_offsets

MC = 20000
LABEL = {"too_late": 0, "ping_pong": 2}
SETTING = {"too_late": -1.0, "ping_pong": 3.0}


def setting_runs(net, c, traffic):
    return C.runs(C.jobs_for(C.LARGE, net, traffic, D.HYS_DB, D.TTT, np.full((D.N, D.N), c)))


def pairs_of(counts, cross):
    """Per unordered pair with exposure both ways: (c_ij, n, p0)."""
    out = []
    for i in range(D.N):
        for j in range(i + 1, D.N):
            n = counts[i, j] + counts[j, i]
            if n > 0 and cross[i, j] + cross[j, i] > 0:
                out.append((counts[i, j], n, cross[i, j] / (cross[i, j] + cross[j, i])))
    return np.array(out, dtype=float).reshape(-1, 3)


def chi2_stat(c, n, p):
    v = n * p * (1 - p)
    ok = v > 0
    return float((((c - n * p) ** 2)[ok] / v[ok]).sum())


def mc_pvalue(c, n, p, rng):
    obs = chi2_stat(c, n, p)
    sims = rng.binomial(n.astype(int)[None, :], p[None, :], size=(MC, len(n)))
    v = n * p * (1 - p)
    ok = v > 0
    stats = (((sims - n * p) ** 2)[:, ok] / v[ok]).sum(1)
    return obs, float((stats >= obs).mean()), np.quantile(stats, 0.95)


def power(n, p, ratio, crit, rng, reps=2000):
    hits = 0
    for _ in range(reps):
        flip = rng.random(len(n)) < 0.5
        r = np.where(flip, ratio, 1.0 / ratio)
        q = p * r / (p * r + (1 - p))  # the ij direction's share of the events when its rate is r times the other's
        c = rng.binomial(n.astype(int), q)
        hits += chi2_stat(c, n, p) > crit
    return hits / reps


def pooled(recs, k):
    """Label k's counts and the crossings, summed over runs."""
    counts = label_matrix({key: sum(r["counts"][key].astype(int) for r in recs)
                           for key in ("too_late", "too_early", "wrong_cell", "ping_pong")})[..., k]
    return counts, sum(r["crossings"] for r in recs)


def log_ratio(c, f, i, j):
    return np.log((c[i, j] + 0.5) / f[i, j]) - np.log((c[j, i] + 0.5) / f[j, i])


def replication(halves):
    a, b = [], []
    for (c1, f1), (c2, f2) in halves:
        for i in range(D.N):
            for j in range(i + 1, D.N):
                if (min(f1[i, j], f1[j, i], f2[i, j], f2[j, i]) >= 5 and c1[i, j] + c1[j, i] >= 3
                        and c2[i, j] + c2[j, i] >= 3):
                    a.append(log_ratio(c1, f1, i, j))
                    b.append(log_ratio(c2, f2, i, j))
    rho, p = spearmanr(a, b) if len(a) > 2 else (float("nan"), float("nan"))
    return {"pairs": len(a), "spearman": float(rho), "p_value": float(p)}


def asymmetry(rng):
    out = {}
    for name, k in LABEL.items():
        rows, halves = [], []
        for net in D.TEST_NETS:
            recs = setting_runs(net, SETTING[name], C.obs_traffic(net))
            rows.append(pairs_of(*pooled(recs, k)))
            halves.append((pooled(recs[:10], k), pooled(recs[10:], k)))
        a = np.concatenate(rows)
        c, n, p = a.T
        stat, pval, crit = mc_pvalue(c, n, p, rng)
        single = [binomtest(int(ci), int(ni), pi).pvalue < 0.05 for ci, ni, pi in a]
        out[name] = {"pairs": len(a), "events": int(n.sum()), "chi2": stat, "p_value_mc": pval,
                     "pairs_p_below_0.05": int(sum(single)),
                     "power": {str(r): power(n, p, r, crit, rng) for r in (1.5, 2.0, 3.0)},
                     "replication": replication(halves)}
        print(name, out[name], flush=True)
    return out


def constant_and_model(models, sampler):
    """Per-edge constant and the directed model's D2 on the fixed-W runs (null = training label means)."""
    train_s, _, _ = D.datasets(sampler)
    null = np.concatenate([s.y for s in train_s]).mean(0)
    out = {}
    for name, k in LABEL.items():
        y_all, mu_mean, mu_model = [], [], []
        for net in D.TEST_NETS:
            g = D.graph(net)
            samples = [D.sample(r, g) for r in setting_runs(net, SETTING[name], C.obs_traffic(net))]
            y = np.stack([s.y[:, k] for s in samples]).astype(float)  # (runs, edges)
            y_all.append(y.ravel())
            mu_mean.append(np.broadcast_to(y.mean(0), y.shape).ravel())
            mu_model.append(np.stack([predictor(models, s)(s.edge_attr)[:, k] for s in samples]).ravel())
        y, mm, mg = map(np.concatenate, (y_all, mu_mean, mu_model))
        d0 = deviance(y, np.full_like(y, null[k])).sum()
        out[name] = {"edge_intervals": len(y), "events": int(y.sum()),
                     "D2_per_edge_constant_in_sample": float(1 - deviance(y, mm).sum() / d0),
                     "D2_directed_model": float(1 - deviance(y, mg).sum() / d0)}
        print(name, out[name], flush=True)
    return out


def counterfactual(models):
    out = {}
    for c in range(-D.W_MAX_DB, D.W_MAX_DB + 1):
        pred, sim = np.zeros(3), np.zeros(3)
        for net in D.TEST_NETS:
            g = D.graph(net)
            s0 = D.sample(setting_runs(net, 0.0, [net * 100 + 80])[0], g)
            pred += predictor(models, s0)(with_offsets(s0.edge_attr, g, np.full((D.N, D.N), float(c)))).sum(0)
            sim += np.mean([D.sample(r, g).y.sum(0) for r in setting_runs(net, float(c), C.obs_traffic(net, 5))],
                           axis=0)
        out[c] = {"predicted_per_run": (pred / len(D.TEST_NETS)).tolist(),
                  "simulated_per_run": (sim / len(D.TEST_NETS)).tolist()}
        print("W", c, {k: np.round(v, 3).tolist() for k, v in out[c].items()}, flush=True)
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--sampler", choices=["iid", "shift"], default="iid", help="W sampler of the training data")
    D.add_arguments(p)
    args = p.parse_args()
    D.setup(args.model, args.graph, args.features)
    sampler = args.sampler
    models = load_models("directed", sampler)
    report = {"per_edge_constant": constant_and_model(models, sampler), "counterfactual": counterfactual(models)}
    if sampler == "iid":  # the asymmetry test does not depend on the model
        report["asymmetry"] = asymmetry(np.random.default_rng(0))
    with open(D.RESULTS / f"checks_{sampler}.json", "w") as fh:
        json.dump(report, fh, indent=1)


if __name__ == "__main__":
    main()
