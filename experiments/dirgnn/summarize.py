"""One table per model from the protocol's result files (screen.json, closed loops, front checks), problems and
handovers per run, for the report.

Run from the repository root:  uv run python experiments/dirgnn/summarize.py MODEL [MODEL ...]
Per model: the screen (best common setting, floor, separable headroom, directed gate) and, per closed loop, every
method's problems / handovers per run, the Dir-GNN minus each rival per run (network-paired mean, 95 % t interval over
the networks), the front check (problems minus the network's own flat front at the same handovers) and, per update rule,
the directed Dir-GNN minus the undirected and the no-message-passing one (same rule, same networks; problems, handovers
and the distance to the own flat front, which compares the two at equal handovers). Loops of every feature set
(graph_full/closed_loop, graph_full/features_*/closed_loop) are listed, the feature set in front of the run. Writes
experiments/results/MODEL/summary_table.json and prints a Markdown table.
"""
import argparse
import json
import re
import pathlib

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
import sys  # noqa: E402

sys.path.insert(0, str(ROOT / "experiments" / "phase3"))
from common import mean_ci  # noqa: E402

RIVALS = ("zero", "common", "common_fine", "rule_eb")


def paired(test, a, b, col):
    """b minus a per run: mean over each network's runs, then mean and 95 % t interval over the networks."""
    x = test[test.method == a].groupby("net")[col].mean()
    y = test[test.method == b].groupby("net")[col].mean()
    return [round(v, 3) for v in mean_ci((y - x).loc[x.index].to_numpy())]


def screen_row(path):
    s = json.loads(path.read_text())
    sweep = {float(h): r for h, r in s["sweep"].items()}
    best = min(sweep, key=lambda h: sweep[h]["problems"])
    d = s["directed"]
    return {"set2_hof_pct": round(s["calibration"]["hof_state2_pct"], 2), "best_common_h_eff": best,
            "best_common": [round(sweep[best]["problems"], 2), round(sweep[best]["handovers"], 1)],
            "floor_networks": d["floor_networks"],
            "separable_minus_common": [round(v, 2) for v in s["headroom"]["per_edge_minus_common_per_run"]],
            "directed_gate_minus_common": [round(v, 2) for v in d["directed_minus_common_per_run"]],
            "gate_sign": d["sign"], "fixed_h": {f["h_eff"]: [round(v, 2) for v in f["directed_minus_common_per_run"]]
                                                 for f in d["fixed_h"]},
            "asymmetric_attempt_pairs": [s["asymmetry_w0"]["significant_attempts"], s["asymmetry_w0"]["pairs"]]}


def loop_row(folder):
    test = pd.read_csv(folder / "test_runs.csv")
    means = test.groupby("method")[["problems", "handovers"]].mean().round(2)
    row = {"run": folder.name, "per_run": {m: [float(r.problems), float(r.handovers)] for m, r in means.iterrows()}}
    for rival in RIVALS:
        if rival in means.index:
            row[f"dirgnn_minus_{rival}"] = {c: paired(test, rival, "dirgnn", c) for c in ("problems", "handovers")}
    front = folder / "front_dirgnn.json"
    if front.exists():  # files written before 06.12.2026 have only the per-point comparison
        f = json.loads(front.read_text())
        if "minus_own_front_at_same_handovers" in f:
            row["minus_own_front"] = [round(v, 3) for v in f["minus_own_front_at_same_handovers"]]
            row["outside_front"] = f["outside_front"]
    return row


def variant_contrasts(loop_dir):
    """Directed minus undirected / no_mp Dir-GNN problems and handovers per run, per update rule run for both
    (also for runs on other networks, nets*_, transferred models, from_*_, and other training seeds, seeds*_)."""
    out = {}
    for folder in sorted(t.parent for t in loop_dir.glob("*directed_*/test_runs.csv")
                         if re.match(r"(seeds\d+-\d+_)?(from_\w+?_)?(nets\d+-\d+_)?directed_", t.parent.name)):
        own = pd.read_csv(folder / "test_runs.csv")
        for other in ("undirected", "no_mp"):
            twin = loop_dir / re.sub(r"(?<![a-z])directed_", f"{other}_", folder.name, count=1) / "test_runs.csv"
            if twin.exists():
                both = pd.concat([own[own.method == "dirgnn"], pd.read_csv(twin).query("method == 'dirgnn'")
                                  .assign(method="other")])
                row = {c: paired(both, "other", "dirgnn", c) for c in ("problems", "handovers")}
                fronts = [f.parent / "front_dirgnn.json" for f in (folder / "test_runs.csv", twin)]
                if all(f.exists() for f in fronts):
                    a, b = [json.loads(f.read_text()).get("minus_own_front_per_net") for f in fronts]
                    if a and b:
                        row["own_front_distance"] = [round(v, 3) for v in mean_ci(np.subtract(a, b))]
                out[f"{folder.name} - {other}"] = row
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("models", nargs="+")
    for model in p.parse_args().models:
        base = ROOT / "experiments" / "results" / model
        out = {"model": model}
        if (base / "screen.json").exists():
            out["screen"] = screen_row(base / "screen.json")
        out["loops"], out["directed_minus_variants"] = [], {}
        feature_loops = sorted((base / "graph_full").glob("features_*/closed_loop"))
        for loop_dir in [base / "graph_full" / "closed_loop", *feature_loops]:
            tag = loop_dir.parent.name.removeprefix("features_") if loop_dir.parent.name != "graph_full" else "draft"
            for t in sorted(loop_dir.glob("*/test_runs.csv")):
                out["loops"].append({"features": tag, **loop_row(t.parent)})
            out["directed_minus_variants"].update({f"{tag}: {k}": v for k, v in variant_contrasts(loop_dir).items()})
        (base / "summary_table.json").write_text(json.dumps(out, indent=1))
        print(f"## {model}\n")
        if "screen" in out:
            print(json.dumps(out["screen"]), "\n")
        print("| run | Dir-GNN prob / HO | common | common_fine | − common (prob) | − common_fine (prob) "
              "| − common_fine (HO) | − own front |")
        print("|---|---|---|---|---|---|---|---|")
        for r in out["loops"]:
            pr = r["per_run"]
            print(f"| {r['features']}: {r['run']} | {pr['dirgnn']} | {pr.get('common')} | {pr.get('common_fine')} | "
                  f"{r.get('dirgnn_minus_common', {}).get('problems')} | "
                  f"{r.get('dirgnn_minus_common_fine', {}).get('problems')} | "
                  f"{r.get('dirgnn_minus_common_fine', {}).get('handovers')} | {r.get('minus_own_front')} |")
        for k, v in out["directed_minus_variants"].items():
            print(f"- {k}: problems {v['problems']}, handovers {v['handovers']}, own-front distance "
                  f"{v.get('own_front_distance')}")
        print()


if __name__ == "__main__":
    main()
