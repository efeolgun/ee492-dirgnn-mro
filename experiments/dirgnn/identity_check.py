"""Identity check of an option added with its default off (docs/parameter_registry.json options_added_off, rule o3 of
the project rules): the current code, simulating into an EMPTY cache, must give the stored raw results again,
cell by cell.

One unit per call (the run settings are fixed per process):
  --loops FOLDER   FOLDER under experiments/results holding closed_loop/*/test_runs.csv (e.g. dirgnn_pc/graph_full/
                   features_rsrq). For every loop: the first and the last network of its test_runs.csv x its 10 test
                   traffic seeds, the rows "zero" (W = 0, Hys 3, TTT 0) and "dirgnn" (the loop's stored final offsets,
                   summary.json finals); every column compared as written.
  --phase3 MODEL   phase3 or phase3_v2: every headroom*/test_runs.csv, networks 100 and 109, rows "common" (W = 0 at
                   the network-tuned setting) and "per_edge" (final_cio.npz).
  --screen MODEL   the W = 0 row of the common sweep (Hys_eff 3 dB) of screen.json over all test networks and seeds.
  --asym MODEL     asymmetry.json (one W = 0 run per test network).
--cache DIR must not exist or be empty. Prints one JSON line; exit code 1 if any cell differs.
Run from the repository root:  uv run python experiments/dirgnn/identity_check.py --loops dirgnn_pc --cache /tmp/x
"""
import argparse
import csv
import io
import json
import pathlib
import sys

import numpy as np
import pandas as pd

import data as D
from data import C
from headroom import test_rows

RESULTS = D.ROOT / "experiments" / "results"
LOOP_METHODS = ("zero", "dirgnn")
PHASE3_METHODS = ("common", "per_edge")


def empty_cache(path):
    path = pathlib.Path(path)
    assert not path.exists() or not any(path.iterdir()), f"{path} is not empty"
    return path


def as_text(rows):
    """Rows as test_runs.csv writes them (pandas to_csv), read back as strings."""
    buf = io.StringIO()
    pd.DataFrame(rows).to_csv(buf, index=False)
    return list(csv.DictReader(io.StringIO(buf.getvalue())))


def compare(stored, new, methods, nets):
    """Cells of the stored rows (method in `methods`, net in `nets`) that the new rows do not repeat exactly."""
    key = lambda r: (r["net"], r["method"], r["traffic"])  # noqa: E731
    fresh = {key(r): r for r in new}
    rows = [r for r in stored if r["method"] in methods and int(r["net"]) in nets]
    diffs, cells = [], 0
    for r in rows:
        n = fresh.get(key(r))
        for col, value in r.items():
            cells += 1
            if n is None or n.get(col) != value:
                diffs.append({"row": key(r), "column": col, "stored": value, "new": None if n is None else n.get(col)})
    missing = sorted(set(fresh) - {key(r) for r in rows})
    return {"rows": len(rows), "cells": cells, "diffs": diffs, "new_rows_not_stored": missing}


def parse_folder(folder):
    parts = pathlib.Path(folder).parts
    graph = next((p[len("graph_"):] for p in parts if p.startswith("graph_")), "attempts")
    features = next((p[len("features_"):] for p in parts if p.startswith("features_")), "draft")
    layout = next((p[len("layout_"):] for p in parts if p.startswith("layout_")), "large")
    assert not any(p.startswith("early_") for p in parts), "relabelled folders are not covered"
    return parts[0], graph, features, layout


def loops(folder, cache):
    model, graph, features, layout = parse_folder(folder)
    D.setup(model, graph, features, layout=layout, cache=cache)
    zero = {}
    out = {"unit": f"loops {folder}", "model": model, "files": []}
    for path in sorted((RESULTS / folder / "closed_loop").glob("*/test_runs.csv")):
        stored = list(csv.DictReader(open(path)))
        all_nets = sorted({int(r["net"]) for r in stored})
        nets = [all_nets[0], all_nets[-1]]
        finals = json.load(open(path.parent / "summary.json"))["finals"]
        new = []
        for net in nets:
            if net not in zero:
                zero[net] = test_rows(net, "zero", C.runs(C.jobs_for(D.ENV, net, C.test_traffic(net), D.HYS_DB,
                                                                       D.TTT, np.zeros((D.N, D.N)))))
            f = finals[str(net)]
            cio = np.zeros((D.N, D.N))
            edges = np.asarray(f["edges"], dtype=int)
            cio[edges[0], edges[1]] = f["dirgnn_offsets"]
            new += zero[net] + test_rows(net, "dirgnn", C.runs(C.jobs_for(D.ENV, net, C.test_traffic(net), D.HYS_DB,
                                                                          D.TTT, cio)))
        res = compare(stored, as_text(new), LOOP_METHODS, nets)
        out["files"].append({"file": str(path.relative_to(D.ROOT)), "nets": nets, **res})
    return out


def phase3(model, cache):
    C.configure(model, cache, "fresh-phase3-v1")
    base = RESULTS / model
    best = json.load(open(base / "baseline" / "best.json"))["network_tuned"]
    n = C.CELLS[C.LARGE]
    nets = [C.TEST_NETS[0], C.TEST_NETS[-1]]
    out = {"unit": f"phase3 {model}", "model": model, "files": []}
    for path in sorted(base.glob("headroom*/test_runs.csv")):
        stored = list(csv.DictReader(open(path)))
        finals = np.load(path.parent / "final_cio.npz")
        tag = path.parent.name
        new = []
        for net in nets:
            hys, ttt = best[str(net)]["hys_eff_db"], best[str(net)]["ttt_steps"]
            start = float(tag.split("start_hys")[1]) if "start_hys" in tag else hys
            new += test_rows(net, "common", C.runs(C.jobs_for(C.LARGE, net, C.test_traffic(net), hys, ttt,
                                                                np.zeros((n, n)))))
            new += test_rows(net, "per_edge", C.runs(C.jobs_for(C.LARGE, net, C.test_traffic(net), start, ttt,
                                                                  finals[str(net)])))
        res = compare(stored, as_text(new), PHASE3_METHODS, nets)
        out["files"].append({"file": str(path.relative_to(D.ROOT)), "nets": nets, **res})
    return out


def screen(model, cache):
    import screen as S
    D.setup(model, cache=cache)
    stored = json.load(open(D.RESULTS / "screen.json"))["sweep"]["3"]
    new = json.loads(json.dumps(S.sweep_table(S.sweep_runs([3]), [3]), default=float))["3"]
    diffs = [{"key": k, "stored": v, "new": new.get(k)} for k, v in stored.items() if new.get(k) != v]
    return {"unit": f"screen {model}", "model": model, "nets": D.TEST_NETS, "cells": len(stored), "diffs": diffs,
            "new_keys_not_stored": sorted(set(new) - set(stored))}


def asym(model, cache):
    import asymmetry as A
    D.setup(model, "full", "rsrq", cache=cache)
    stored = json.load(open(RESULTS / model / "asymmetry.json"))
    new = json.loads(json.dumps({"model": model, **A.measure()}))
    keys = sorted(set(stored) | set(new))
    diffs = [{"key": k, "stored": stored.get(k), "new": new.get(k)} for k in keys if stored.get(k) != new.get(k)]
    return {"unit": f"asym {model}", "model": model, "nets": D.TEST_NETS, "cells": len(keys), "diffs": diffs}


def main():
    p = argparse.ArgumentParser()
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--loops", metavar="FOLDER")
    g.add_argument("--phase3", choices=["phase3", "phase3_v2"])
    g.add_argument("--screen", metavar="MODEL", choices=D.MODELS)
    g.add_argument("--asym", metavar="MODEL", choices=D.MODELS)
    p.add_argument("--cache", required=True)
    args = p.parse_args()
    cache = empty_cache(args.cache)
    if args.loops:
        out = loops(args.loops, cache)
    elif args.phase3:
        out = phase3(args.phase3, cache)
    elif args.screen:
        out = screen(args.screen, cache)
    else:
        out = asym(args.asym, cache)
    out["code_digest"] = C.CODE
    print(json.dumps(out))
    parts = out.get("files", [out])
    sys.exit(int(any(f["diffs"] for f in parts)))


if __name__ == "__main__":
    main()
