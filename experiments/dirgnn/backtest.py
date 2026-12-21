"""Backtest: re-simulate a fixed set of reference runs with the current code and compare them with the cached records.

Run from the repository root after any change to the simulator or the models:
    uv run python experiments/dirgnn/backtest.py [--models dirgnn dirgnn_admission ...] [--features draft rsrq]
Each cached record was written by the code of its time, so a match shows that later changes left that model's
results unchanged; a mismatch names the fields that moved. Reference runs per model: networks 100 and 101, test
traffic + 50 and + 51, at W = 0 and at the common offset +2 dB (Hys 3 dB, TTT 0). A run that is not in the cache is
reported as such (never simulated before). Fields added after a record was written are skipped and listed.
Each model is checked under every feature set given (default draft and rsrq: the rsrq runs have their own cache
tag; setup audit 07.12.2026). Writes experiments/results/backtest.json.
"""
import argparse
import json
import pickle

import numpy as np

import data as D
from data import C
from mro.simulator import simulate

NETS, OFFSETS = (100, 101), (0.0, 2.0)


def reference_jobs():
    return [(C.LARGE, net, t, D.HYS_DB, D.TTT, np.full((D.N, D.N), w))
            for net in NETS for t in C.test_traffic(net, 2) for w in OFFSETS]


def same(a, b):
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if a is None or b is None:
        return a is b
    return np.array_equal(np.asarray(a), np.asarray(b))


def check(model, features="draft"):
    D.setup(model, features=features)
    out = {"model": model, "features": features, "runs": 0, "match": 0, "not_cached": 0, "moved_fields": {},
           "new_fields": set()}
    for job in reference_jobs():
        path = C.CACHE / f"{C._key(*job)}.pkl"
        if not path.exists():
            out["not_cached"] += 1
            continue
        with open(path, "rb") as fh:
            old = pickle.load(fh)
        env, net, traffic, hys, ttt, cio = job
        res = simulate(env, traffic, C.STEPS, cio_db=cio, hys_db=hys, ttt_steps=ttt, channel=C.CHANNEL, rlf=C.RLF,
                       execution=C.EXECUTION, network_seed=net)
        new = C.record(*job, res)
        out["runs"] += 1
        out["new_fields"] |= set(new) - set(old)
        moved = [k for k in old if k in new and not same(old[k], new[k])]
        out["match"] += not moved
        for k in moved:
            out["moved_fields"][k] = out["moved_fields"].get(k, 0) + 1
    out["new_fields"] = sorted(out["new_fields"])
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--models", nargs="*", default=list(D.MODELS))
    p.add_argument("--features", nargs="*", default=["draft", "rsrq"], choices=D.FEATURE_SETS)
    args = p.parse_args()
    report = [check(m, f) for m in args.models for f in args.features]
    with open(D.ROOT / "experiments" / "results" / "backtest.json", "w") as fh:
        json.dump(report, fh, indent=1)
    for r in report:
        print(r)


if __name__ == "__main__":
    main()
