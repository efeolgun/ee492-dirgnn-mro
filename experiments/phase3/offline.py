"""Step 5 of the revised plan: offline comparison of the failure-ratio estimators.

Data. For each network, four CIO matrices around its common setting: every
entry drawn uniformly from the whole numbers in [-r, r] dB for r = 0, 1, 2, 3
(seeded by network and r), the range the direction rule visits in the ceiling
runs of experiments/phase3/headroom.py (within +-3 dB). For each (network,
matrix) the 20 observation traffic runs are simulated; each run is one
observation and the other 19 are its long-run truth (estimators.py).
- Test networks 100-109 at their network-tuned common setting: all 20
  observations of each set are scored (800 samples).
- Training networks 200-239: networks 200-229 fit the models, 230-239 are the
  validation set for early stopping. Their common setting is that of one of the
  training networks 200-209 tuned in experiments/phase3/baseline.py, taken in
  turn (network 200 + k uses the setting of network 200 + k mod 10), so the
  models see the range of settings that tuning gives. Five observations per set
  enter training (the 20 observations of a set share most of their truth).

Score: decision agreement with the long-run decisions, Cohen's kappa, the share
of long-run moves found, wrong-direction decisions, moves where the long run
stays, and the Poisson deviance of the late and early counts. "No change"
(every decision 0) is listed as the floor every estimator must beat on kappa.

Run from the repository root:  uv run python experiments/phase3/offline.py
(`--data-only [--nets ...]` only simulates the observation sets.)
"""
import argparse
import json
import pathlib
import sys

import numpy as np
import pandas as pd
import torch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as C  # noqa: E402
import estimators as E  # noqa: E402
from headroom import N_MIN  # noqa: E402

OUT = C.ROOT / "experiments" / "results" / "phase3" / "offline"
RADII = [0, 1, 2, 3]
FIT_NETS = C.TRAIN_NETS[:30]
VAL_NETS = C.TRAIN_NETS[30:]
TRAIN_OBS_PER_SET = 5
MODEL_KINDS = ["mlp", "cell_gnn", "line_gnn", "line_gnn_nodir"]
MODEL_SEEDS = [0, 1, 2]
NAMES = {"zero": "no change", "raw": "raw f/h", "eb": "empirical Bayes f/h", "mlp": "MLP",
         "cell_gnn": "cell GNN (undirected)", "line_gnn": "edge-centred directed GNN",
         "line_gnn_nodir": "edge-centred GNN, direction removed"}


def best_settings():
    return json.load(open(C.ROOT / "experiments" / "results" / "phase3" / "baseline" / "best.json"))


def setting_for(net, best, env=C.LARGE):
    if env == C.LARGE and str(net) in best["network_tuned"]:
        b = best["network_tuned"][str(net)]
    elif env == C.MEDIUM:
        b = best["medium_network_tuned"][str(net)]
    else:
        tr = best["training_networks_best"]
        keys = sorted(tr, key=int)
        b = tr[keys[(net - C.TRAIN_NETS[0]) % len(keys)]]
    return b["hys_eff_db"], b["ttt_steps"]


def matrix(net, r, n):
    m = np.random.default_rng([7, net, r]).integers(-r, r + 1, size=(n, n)).astype(float)
    np.fill_diagonal(m, 0.0)
    return m


def obs_set(env, net, r, best):
    hys, ttt = setting_for(net, best, env)
    n = C.CELLS[env]
    return C.runs(C.jobs_for(env, net, C.obs_traffic(net), hys, ttt, matrix(net, r, n)))


def all_jobs(env, nets, best):
    jobs = []
    for net in nets:
        hys, ttt = setting_for(net, best, env)
        for r in RADII:
            jobs += C.jobs_for(env, net, C.obs_traffic(net), hys, ttt, matrix(net, r, C.CELLS[env]))
    return jobs


def build(env, nets, best, per_set=None):
    samples, meta = [], []
    for net in nets:
        for r in RADII:
            s = E.samples_leave_one_out(obs_set(env, net, r, best), N_MIN)
            if per_set:
                s = s[:per_set]
            samples += s
            meta += [(net, r)] * len(s)
    return samples, meta


def evaluate(test, meta, strength, models):
    """Scores of every estimator on `test` samples; returns (overall rows, rows per radius)."""
    truth = [s["truth_decision"] for s in test]
    preds = {"zero": ([np.zeros_like(t) for t in truth], None)}
    raw = [E.raw_rates(s) for s in test]
    preds["raw"] = ([E.decisions(r, s["exposure"], N_MIN) for r, s in zip(raw, test)], raw)
    eb = [E.eb_rates(s, strength) for s in test]
    preds["eb"] = ([E.decisions(r, s["exposure"], N_MIN) for r, s in zip(eb, test)], eb)
    for kind, ms in models.items():
        datas = [E.to_data(s) for s in test]
        rates = E.predict_model(ms, datas)
        preds[kind] = ([E.decisions(r, s["exposure"], N_MIN) for r, s in zip(rates, test)], rates)
    rows, by_r = [], []
    radii = np.array([m[1] for m in meta])
    for name, (dec, rates) in preds.items():
        rows.append({"estimator": NAMES[name], "key": name, **E.score(dec, truth, rates, test if rates else None)})
        for r in RADII:
            idx = np.nonzero(radii == r)[0]
            sub = E.score([dec[i] for i in idx], [truth[i] for i in idx])
            by_r.append({"estimator": NAMES[name], "key": name, "radius_db": r, **sub})
    return pd.DataFrame(rows), pd.DataFrame(by_r)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-only", action="store_true")
    parser.add_argument("--nets", type=int, nargs="+", default=None)
    args = parser.parse_args()
    best = best_settings()
    if args.data_only:
        nets = args.nets or (C.TEST_NETS + C.TRAIN_NETS)
        C.runs(all_jobs(C.LARGE, nets, best))
        return
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "models").mkdir(exist_ok=True)
    logf = open(OUT / "log.txt", "w")

    def log(msg):
        print(msg, flush=True)
        logf.write(msg + "\n")
        logf.flush()

    C.runs(all_jobs(C.LARGE, C.TEST_NETS + C.TRAIN_NETS, best))
    fit, _ = build(C.LARGE, FIT_NETS, best, TRAIN_OBS_PER_SET)
    val, _ = build(C.LARGE, VAL_NETS, best, TRAIN_OBS_PER_SET)
    test, meta = build(C.LARGE, C.TEST_NETS, best)
    log(f"samples: fit {len(fit)}, validation {len(val)}, test {len(test)}; "
        f"edges in scope per test sample {np.mean([len(s['src']) for s in test]):.1f}; "
        f"long-run moves on {np.mean(np.concatenate([s['truth_decision'] != 0 for s in test])):.1%} of test edges")
    strength = E.eb_strength(fit)
    log(f"empirical Bayes prior strength (pseudo-attempts): {strength}")
    torch.set_num_threads(4)
    fit_d, val_d = [E.to_data(s) for s in fit], [E.to_data(s) for s in val]
    models = {}
    for kind in MODEL_KINDS:
        models[kind] = []
        for seed in MODEL_SEEDS:
            path = OUT / "models" / f"{kind}_seed{seed}.pt"
            m = E.train_model(kind, fit_d, val_d, seed, log=log)
            torch.save(m.state_dict(), path)
            models[kind].append(m)
    overall, by_r = evaluate(test, meta, strength, models)
    overall.to_csv(OUT / "scores.csv", index=False)
    by_r.to_csv(OUT / "scores_by_radius.csv", index=False)
    json.dump({"eb_strength": strength, "fit": len(fit), "val": len(val), "test": len(test)},
              open(OUT / "meta.json", "w"), indent=1)
    pd.set_option("display.width", 250)
    log(overall.round(3).to_string(index=False))
    log(by_r.pivot(index="estimator", columns="radius_db", values="kappa").round(3).to_string())


if __name__ == "__main__":
    main()
