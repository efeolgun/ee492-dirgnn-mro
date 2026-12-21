"""Sparse edges against the proposal's rule (c) and the other rivals of the Dir-GNN loop (run register R113,
proposal criterion 3: "at least as well as the empirical risk rule, and better on edges with little data").

Run from the repository root, once per chunk of networks, with the stored R104 folders (loop.py and cheap_rivals.py
results, summary.json + test_runs.csv) in experiments/results/dirgnn_pc/graph_full/features_rsrq/closed_loop/:
    uv run python experiments/dirgnn/sparse_rivals.py --model dirgnn_pc --graph full --features rsrq \\
        --loop nets110-129_directed_iid_greedy_delta1_pair_lam1 --rivals nets110-114_cheap_rivals --nets 110 ... 114
Per network, on its 10 test runs (+50..59, Hys 3 dB, TTT 0, as loop.py and cheap_rivals.py score):
  stored finals, no new decision: dirgnn and rule (loop.py summary), column, obs_edge_budget, obs_cre_budget
  (cheap_rivals.py summary);
  recomputed: rule_eb (loop.py's direction rule on empirical Bayes rates; loop.py keeps no finals for it) and
  obs_edge_eb_budget (cheap_rivals.obs_edge_eb_proposer, R112, stopped at the Dir-GNN loop's decision runs);
  the zero setting and the flat front (front.FRONT_HYS, CIO 0).
Per edge, kpi.py's problems (too late, too early, wrong cell, ping-pong; hof_on_target belongs to no edge) and
attempts (handovers + too-late failures). The sparse edges are kpi.py's: fewer than kpi.SPARSE attempts over the
network's test runs under the zero setting, one fixed set for every method (run register R52 amendment).
Identity: the per-run totals of every stored method (and of rule_eb) must equal the stored test_runs.csv rows, or the
run stops. Writes closed_loop/r113_sparse/nets<first>-<last>.json.
"""
import argparse
import json
import subprocess

import numpy as np
import pandas as pd

import cheap_rivals as R
import data as D
import loop as L
from data import C
from front import FRONT_HYS
from headroom import TYPES, direction_loop
from kpi import SPARSE

EDGE_PROBLEMS = ("too_late", "too_early", "wrong_cell", "ping_pong")
FROM_LOOP = {"dirgnn": "dirgnn_offsets", "rule": "rule_offsets"}
FROM_RIVALS = ("column", "obs_edge_budget", "obs_cre_budget")
RECOMPUTED = ("rule_eb", "obs_edge_eb_budget")


def edge_problems(rec):
    """Matrix of a run's problems per directed edge (kpi.py's four types)."""
    return sum(rec["counts"][k] for k in EDGE_PROBLEMS)


def edge_attempts(rec):
    return rec["counts"]["handovers"] + rec["counts"]["too_late"]


def sparse_set(zero_recs):
    """Boolean matrix of the sparse directed edges (off the diagonal) from the zero setting's test runs."""
    s = sum(edge_attempts(r) for r in zero_recs) < SPARSE
    np.fill_diagonal(s, False)
    return s


def summarize(recs, sparse):
    """Per-run means of a setting's test runs: problems on sparse and on the other edges, handovers, problems."""
    n = len(recs)
    prob = sum(edge_problems(r) for r in recs)
    other = ~sparse
    np.fill_diagonal(other, False)
    return {"sparse_edge_per_run": float(prob[sparse].sum() / n), "other_edge_per_run": float(prob[other].sum() / n),
            "handovers_per_run": float(np.mean([C.totals(r)["handovers"] for r in recs])),
            "problems_per_run": float(np.mean([C.totals(r)["problems"] for r in recs]))}


def check_identity(stored, net, method, recs):
    """Each of the setting's runs must give exactly its stored test_runs.csv row."""
    rows = stored[(stored["net"] == net) & (stored["method"] == method)].set_index("traffic")
    assert len(rows) == len(recs), f"net {net} {method}: {len(rows)} stored rows, {len(recs)} runs"
    for r in recs:
        t = C.totals(r)
        for k in TYPES:
            if k in rows.columns and k in t:
                assert rows.loc[r["traffic"], k] == t[k], f"net {net} {method} traffic {r['traffic']}: {k} differs"


def test_recs(net, cio, hys):
    return C.runs(C.jobs_for(D.ENV, net, C.test_traffic(net), hys, D.TTT, cio))


def main():
    p = argparse.ArgumentParser()
    D.add_arguments(p)
    p.add_argument("--loop", required=True, help="closed_loop/ folder of the stored Dir-GNN loop (loop.py)")
    p.add_argument("--rivals", required=True, help="closed_loop/ folder of the stored cheap rivals (cheap_rivals.py)")
    p.add_argument("--nets", type=int, nargs="+", required=True)
    args = p.parse_args()
    args.delta, args.backoff = 1.0, 0  # cheap_rivals.py's loop rivals
    D.setup(args.model, args.graph, args.features, early_window_s=args.early_window, obs_steps=args.obs_steps)
    assert args.graph == "full" and args.obs_steps is None, "R104's setting: full graph, full-length runs"
    root = D.RESULTS / "closed_loop"
    loop_sum = json.load(open(root / args.loop / "summary.json"))
    rival_sum = json.load(open(root / args.rivals / "summary.json"))
    loop_rows = pd.read_csv(root / args.loop / "test_runs.csv")
    rival_rows = pd.read_csv(root / args.rivals / "test_runs.csv")
    out_dir = root / "r113_sparse"
    out_dir.mkdir(parents=True, exist_ok=True)
    per_network, decision = {}, {}
    for net in args.nets:
        decide = set(C.obs_traffic(net, 5)) | {net * 100 + 85 + t for t in range(L.MAX_ITERATIONS)} | set(
            L.gate_traffic(net))
        assert not set(C.test_traffic(net)) & decide, f"net {net}: a scoring run would also decide"
        fin, rfin = loop_sum["finals"][str(net)], rival_sum["finals"][str(net)]
        g = np.array(fin["edges"])
        assert all(len(rfin[m]) == g.shape[1] for m in FROM_RIVALS), f"net {net}: rival finals on another graph"
        budget = R.decision_runs(loop_sum["traces"][str(net)])
        assert budget == rival_sum["decision_runs"][str(net)]["dirgnn"], f"net {net}: Dir-GNN budget differs"
        settings = {m: D.on_graph(g, np.array(fin[k])) for m, k in FROM_LOOP.items()}
        settings |= {m: D.on_graph(g, np.array(rfin[m])) for m in FROM_RIVALS}
        settings["rule_eb"], _ = direction_loop(D.ENV, net, D.HYS_DB, D.TTT, L.gate_traffic(net),
                                                log=lambda s: None, shrink=True)
        propose = R.obs_edge_eb_proposer(args)
        _, trace = L.dirgnn_loop(None, net, g, args, proposer=propose, log=lambda m: None)
        t = R.iterations_within(trace, budget)
        settings["obs_edge_eb_budget"], trace_b = L.dirgnn_loop(None, net, g, args, proposer=propose,
                                                                log=lambda m: None, max_iterations=t)
        decision[str(net)] = {"dirgnn": budget, "obs_edge_eb_budget": R.decision_runs(trace_b, t)}
        zero = test_recs(net, np.zeros((D.N, D.N)), D.HYS_DB)
        check_identity(loop_rows, net, "zero", zero)
        sparse = sparse_set(zero)
        crossed = sum(edge_attempts(r) for r in zero) > 0
        res = {"n_sparse_edges": int(sparse.sum()), "n_sparse_edges_attempted": int((sparse & crossed).sum()),
               "zero": summarize(zero, sparse)}
        for m, cio in settings.items():
            recs = test_recs(net, cio, D.HYS_DB)
            if m in FROM_LOOP or m == "rule_eb":
                check_identity(loop_rows, net, m, recs)
            elif m in FROM_RIVALS:
                check_identity(rival_rows, net, m, recs)
            res[m] = summarize(recs, sparse)
        for h in FRONT_HYS:
            res[f"flat_{h}"] = summarize(test_recs(net, np.zeros((D.N, D.N)), h), sparse)
        per_network[str(net)] = res
        print(f"net {net}: {int(sparse.sum())} sparse edges; sparse problems per run "
              + ", ".join(f"{m} {res[m]['sparse_edge_per_run']:.2f}" for m in ("zero", *settings)), flush=True)
    commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, cwd=D.ROOT).stdout.strip()
    with open(out_dir / f"nets{min(args.nets)}-{max(args.nets)}.json", "w") as fh:
        json.dump({"args": vars(args), "commit": commit, "sparse_threshold": SPARSE, "front_hys": FRONT_HYS,
                   "identity": "stored methods and rule_eb identical to test_runs.csv", "decision_runs": decision,
                   "per_network": per_network}, fh, indent=1)


if __name__ == "__main__":
    main()
