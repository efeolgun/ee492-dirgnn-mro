"""Chained handovers (run register R114): handover i -> j followed by the same user's j -> k, k not i or j, within the
ping-pong window (C.PING_PONG_STEPS steps). The score counts only i -> j -> i ping-pongs; per-pair offsets could move
problems into such 3-cell chains, which a common offset avoids (literature round 3, IEEE TCOM).

Re-simulates the 10 test runs (+50..59) of each network at the stored final settings of a closed-loop run and of its
cheap rivals (summary.json "finals", read from a git ref), checks that problems and handovers equal the stored
test_runs.csv rows (identity), and counts chains and ping-pongs per run from the event log.

    uv run python experiments/dirgnn/chain_check.py --model dirgnn_zone_cycle --ref r112-few-data \
        --loop nets110-114_directed_iid_greedy_delta1_pair_lam1 --rivals nets110-114_cheap_rivals --nets 110 ... 114
"""
import argparse
import io
import json
import multiprocessing
import subprocess

import numpy as np
import pandas as pd

import data as D
from data import C
from mro.simulator import simulate

METHODS = ("zero", "dirgnn", "column", "obs_edge_budget", "obs_cre_level_budget")


def chains_and_ping_pongs(events, window):
    """Chains i -> j -> k (k not in {i, j}) and ping-pongs i -> j -> i, each second handover within `window` steps."""
    last, chains, pp = {}, 0, 0
    for e in sorted(events, key=lambda e: (e["ue_id"], e["step"])):
        prev = last.get(e["ue_id"])
        if prev is not None and prev["to_bs"] == e["from_bs"] and e["step"] - prev["step"] <= window:
            if e["to_bs"] == prev["from_bs"]:
                pp += 1
            else:
                chains += 1
        last[e["ue_id"]] = e
    return chains, pp


def run(job):
    net, traffic, method, cio = job
    res = simulate(D.ENV, traffic, C.STEPS, cio_db=np.asarray(cio), hys_db=D.HYS_DB, ttt_steps=D.TTT,
                   channel=C.CHANNEL, rlf=C.RLF, execution=C.EXECUTION, network_seed=net)
    t = C.totals(C.record(D.ENV, net, traffic, D.HYS_DB, D.TTT, cio, res))
    chains, pp = chains_and_ping_pongs(res.events, C.PING_PONG_STEPS)
    return {"net": net, "traffic": traffic, "method": method, "problems": t["problems"],
            "handovers": t["handovers"], "chains": chains, "ping_pong_events": pp}


def git_file(ref, path):
    return subprocess.run(["git", "show", f"{ref}:{path}"], capture_output=True, text=True, check=True).stdout


def main():
    p = argparse.ArgumentParser(description=__doc__)
    D.add_arguments(p)
    p.add_argument("--ref", required=True, help="git ref holding the stored closed-loop folders")
    p.add_argument("--loop", required=True)
    p.add_argument("--rivals", required=True)
    p.add_argument("--nets", type=int, nargs="+", required=True)
    p.add_argument("--out", required=True)
    args = p.parse_args()
    D.setup(args.model, args.graph, args.features)
    base = str(D.RESULTS.relative_to(D.ROOT) / "closed_loop")
    loop = json.loads(git_file(args.ref, f"{base}/{args.loop}/summary.json"))["finals"]
    rivals = json.loads(git_file(args.ref, f"{base}/{args.rivals}/summary.json"))["finals"]
    stored = pd.concat([pd.read_csv(io.StringIO(git_file(args.ref, f"{base}/{f}/test_runs.csv")))
                        for f in (args.loop, args.rivals)])
    jobs = []
    for net in args.nets:
        g = D.graph(net)
        settings = {"zero": np.zeros((D.N, D.N)), "dirgnn": D.on_graph(g, loop[str(net)]["dirgnn_offsets"])}
        settings.update({m: D.on_graph(g, rivals[str(net)][m]) for m in METHODS[2:]})
        jobs += [(net, t, m, w.tolist()) for m, w in settings.items() for t in C.test_traffic(net)]
    with multiprocessing.get_context("fork").Pool() as pool:
        rows = pd.DataFrame(pool.map(run, jobs, chunksize=1))
    check = rows.merge(stored, on=["net", "traffic", "method"], suffixes=("", "_stored"))
    assert len(check) == len(rows), "a re-simulated run has no stored test row"
    same = (check.problems == check.problems_stored) & (check.handovers == check.handovers_stored)
    rows.to_csv(args.out, index=False)
    print(f"identity: {int(same.sum())} of {len(check)} runs equal the stored problems and handovers")
    print(rows.groupby(["method", "net"])[["chains", "ping_pong_events", "handovers", "problems"]].mean()
          .groupby("method").mean().round(2).to_string())


if __name__ == "__main__":
    main()
