"""Step 6 of the revised plan: the closed loop with each estimator, and the share of the headroom it recovers.

For each test network (100-109), from its network-tuned common setting and
CIO = 0, each iteration t = 1, 2, ...:
  1. observe ONE run (observation traffic seed t) at the current CIO matrix;
  2. the estimator predicts the long-run late / early / attempt / event rates of
     each edge in scope, and the direction rule (same tau and N_MIN as the
     ceiling) gives +1 / 0 / -1 per edge;
  3. "checked": the candidate matrix goes through the ceiling's acceptance check
     on the network's 20 training traffic runs (problem rate must not rise,
     useful handovers at least 90% of the start), and the loop stops at the
     first rejected step; "unchecked": every step is kept.
At most ITERATIONS observations. The final matrix is run on the network's 10
test traffic runs, paired with the common setting and the ceiling
(experiments/phase3/headroom.py).

Share of the headroom recovered = (common - method) / (common - ceiling), on the
problem rate pooled over the test runs, per network and over all networks.
Simulator calls are counted (observations and check runs). Random CIO matrices
(entries uniform in [-r, r] dB, r = 1, 2, 3, the matrices of the offline data)
are the sanity check of baseline (b).

Edges in scope in the loop: the network's neighbour relation table, i.e. pairs
with an attempt or a late or early event in its 20 training runs at the common
setting (built from history before the loop starts, like ANR), plus any pair seen
in the current observation.

Run from the repository root:  uv run python experiments/phase3/closedloop.py [--methods raw eb line_gnn ...]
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
import offline as O  # noqa: E402
from headroom import N_MIN, USEFUL_SHARE  # noqa: E402
from mro.cio_update import late_early_counts, step_cio  # noqa: E402

OUT = C.ROOT / "experiments" / "results" / "phase3" / "closed_loop"
ITERATIONS = 5
LONG_RUN_RUNS = 19  # the estimators were trained to predict counts over 19 runs


def load_models(kind):
    fit, _ = O.build(C.LARGE, O.FIT_NETS[:1], O.best_settings(), 1)
    d = E.to_data(fit[0])
    f_edge, f_cell = d.x.shape[1], d.cell_x.shape[1]
    ms = []
    for seed in O.MODEL_SEEDS:
        m = {"mlp": lambda: E.MLP(f_edge, f_cell), "cell_gnn": lambda: E.CellGNN(f_edge, f_cell),
             "line_gnn": lambda: E.LineGNN(f_edge, f_cell),
             "line_gnn_nodir": lambda: E.LineGNN(f_edge, f_cell, relations=1)}[kind]()
        m.load_state_dict(torch.load(O.OUT / "models" / f"{kind}_seed{seed}.pt"))
        m.eval()
        ms.append(m)
    return ms


def observation_sample(obs, table):
    """A sample with the loop's scope and no truth (only the features are used)."""
    _, _, attempts, events = late_early_counts(obs["counts"])
    scope = table | (attempts > 0) | (events > 0)
    np.fill_diagonal(scope, False)
    src, dst = np.nonzero(scope)
    return {"n": obs["cio"].shape[0], "src": src, "dst": dst, "obs": obs,
            "target": np.zeros((len(src), 4)), "exposure": LONG_RUN_RUNS * obs["user_minutes"]}


def decide(method, s, strength, models):
    if method == "raw":
        rates = E.raw_rates(s)
    elif method == "eb":
        rates = E.eb_rates(s, strength)
    else:
        rates = E.predict_model(models[method], [E.to_data(s)])[0]
    dec = E.decisions(rates, s["exposure"], N_MIN)
    step = np.zeros((s["n"], s["n"]), dtype=int)
    step[s["src"], s["dst"]] = dec
    return step


def loop(env, net, hys, ttt, method, checked, strength, models, log):
    n = C.CELLS[env]
    cio = np.zeros((n, n))
    train = C.runs(C.jobs_for(env, net, C.train_traffic(net), hys, ttt, cio))
    pooled = C.pooled(train)
    _, _, att, ev = late_early_counts(pooled)
    table = (att > 0) | (ev > 0)
    rate, base_useful = C.problem_rate(train), C.useful_handovers(train)
    calls = {"observation": 0, "check": 0}
    trace = []
    for t in range(ITERATIONS):
        obs = C.runs([(env, net, C.obs_traffic(net)[t], hys, ttt, cio)])[0]
        calls["observation"] += 1
        step = decide(method, observation_sample(obs, table), strength, models)
        if not step.any():
            trace.append({"iteration": t + 1, "moved": 0, "accepted": None})
            continue
        cand = step_cio(cio, step)
        if checked:
            c_recs = C.runs(C.jobs_for(env, net, C.train_traffic(net), hys, ttt, cand))
            calls["check"] += len(c_recs)
            c_rate, c_useful = C.problem_rate(c_recs), C.useful_handovers(c_recs)
            ok = c_rate <= rate and c_useful >= USEFUL_SHARE * base_useful
            trace.append({"iteration": t + 1, "moved": int(np.abs(step).sum()), "accepted": bool(ok),
                          "problem_rate_train": c_rate})
            if not ok:
                break
            rate = c_rate
        else:
            trace.append({"iteration": t + 1, "moved": int(np.abs(step).sum()), "accepted": True})
        cio = cand
    log(f"net {net} {method} {'checked' if checked else 'unchecked'}: "
        f"{sum(1 for x in trace if x.get('accepted'))} steps kept, calls {calls}")
    return cio, trace, calls


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--methods", nargs="+", default=["raw", "eb", *O.MODEL_KINDS])
    parser.add_argument("--env", choices=["large", "medium"], default="large")
    args = parser.parse_args()
    env = C.LARGE if args.env == "large" else C.MEDIUM
    nets = C.TEST_NETS if env == C.LARGE else C.MEDIUM_NETS
    out = OUT if env == C.LARGE else OUT.parent / "transfer"
    out.mkdir(parents=True, exist_ok=True)
    logf = open(out / f"log_{'_'.join(args.methods)}.txt", "w")

    def log(msg):
        print(msg, flush=True)
        logf.write(msg + "\n")
        logf.flush()

    best = O.best_settings()
    strength = json.load(open(O.OUT / "meta.json"))["eb_strength"]
    models = {k: load_models(k) for k in args.methods if k in O.MODEL_KINDS}
    headroom_dir = C.ROOT / "experiments" / "results" / "phase3" / ("headroom" if env == C.LARGE else "transfer")
    ceiling = dict(np.load(headroom_dir / "final_cio.npz"))
    rows, traces = [], []
    for net in nets:
        hys, ttt = O.setting_for(net, best, env)
        n = C.CELLS[env]
        test = C.test_traffic(net)
        ref = {"common": np.zeros((n, n)), "ceiling": ceiling[str(net)]}
        for r in (1, 2, 3):
            ref[f"random_r{r}"] = O.matrix(net, r, n)
        for label, cio in ref.items():
            for rec in C.runs(C.jobs_for(env, net, test, hys, ttt, cio)):
                rows.append({"net": net, "method": label, "checked": None, "traffic": rec["traffic"],
                             **C.totals(rec), "calls_observation": 0, "calls_check": 0})
        for method in args.methods:
            for checked in (True, False):
                cio, trace, calls = loop(env, net, hys, ttt, method, checked, strength, models, log)
                for x in trace:
                    traces.append({"net": net, "method": method, "checked": checked, **x})
                for rec in C.runs(C.jobs_for(env, net, test, hys, ttt, cio)):
                    rows.append({"net": net, "method": method, "checked": checked, "traffic": rec["traffic"],
                                 **C.totals(rec), "calls_observation": calls["observation"],
                                 "calls_check": calls["check"]})
    df = pd.DataFrame(rows)
    tag = "_".join(args.methods)
    df.to_csv(out / f"test_runs_{tag}.csv", index=False)
    pd.DataFrame(traces).to_csv(out / f"trace_{tag}.csv", index=False)
    log(summarise(df).round(3).to_string(index=False))


def summarise(df):
    """Problem rate, share of the headroom recovered, failure types and calls per method."""
    df = df.copy()
    df["variant"] = df.method + df.checked.map({True: " (checked)", False: " (unchecked)"}).fillna("")
    pooled = df.groupby(["variant", "net"]).apply(lambda g: g.problems.sum() / g.user_minutes.sum(),
                                                  include_groups=False).unstack()
    common, ceiling = pooled.loc["common"], pooled.loc["ceiling"]
    rows = []
    for v in pooled.index:
        share = ((common - pooled.loc[v]).sum() / (common - ceiling).sum())
        per_net = (pooled.loc[v] - common).to_numpy()
        m, lo, hi = C.mean_ci(per_net)
        g = df[df.variant == v]
        rows.append({"variant": v, "problem_rate": g.problems.sum() / g.user_minutes.sum(),
                     "share_of_headroom": share, "diff_vs_common": m, "ci_low": lo, "ci_high": hi,
                     **{k: g[k].mean() for k in ("too_late", "too_early", "wrong_cell", "ping_pong",
                                                 "hof_on_target", "handovers", "useful_handovers")},
                     "calls_per_net": (g.groupby("net").calls_observation.first()
                                       + g.groupby("net").calls_check.first()).mean()})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    main()
