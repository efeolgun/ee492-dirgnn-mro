"""Backtest table: every Dir-GNN result of an earlier definitions tag next to its re-run under the current code.

Run from the repository root, after (part of) backtest_run.sh:
    uv run python experiments/dirgnn/backtest_table.py [--tag defs-v1]
One row per result and quantity: the old value (git tag), the new value (working tree) and, for a paired difference
with a 95 % interval, its class in each (below: interval under 0; above: over 0; n.s.; zero (no information): the
exact interval [0, 0, 0]) and whether the class held.
Levels (problems, handovers, shares) have no class; their change is given. A result not re-run yet is "pending".
Quantities: screen.json calibration as two ratios, each with its own scope (07.12.2026, ledger L59): state-2 HOF %
at W = 0 / 3.705 % (TR 36.839 Table 5.5.1.2.1, hotspot calibration, Set 2, 3 km/h, macro/pico handovers only) and
(state-2 + state-3) HOF % / 2.446505 % (Table 5.5.2.2.1, legacy macro-only large-area calibration, Set 3, 30 km/h);
neither is a like-for-like reference for our model. Best flat setting (Hys_eff,
problems, handovers, too-late), directed gate and per-edge headroom; asymmetry.json share of pairs above 3 dB and
signed gap; per_cell / direct_search minus common and minus own front; each loop's Dir-GNN problems and handovers,
minus the flat front at equal handovers (front_dirgnn.json) and minus the tuned common rivals (summary.json: problems
per user-minute, network-paired), and minus common_fine at the sensitivity columns of test_runs.csv (too-early window
2 / 5 s, ping-pong weight 0.1 / 2). A loop of the validation networks (old prefix val_) is compared with its re-run
under the current name nets232-239_.
Writes experiments/results/backtest_table.json and .md (--name, --models: one stage's result folders).
"""
import argparse
import io
import json
import pathlib
import subprocess

import numpy as np
import pandas as pd
from scipy import stats

ROOT = pathlib.Path(__file__).resolve().parents[2]
HOTSPOT_SET2 = 3.705  # TR 36.839 Table 5.5.1.2.1, Set 2, 3 km/h: state-2 HOF %
MACRO_SET3 = 2.446505  # TR 36.839 Table 5.5.2.2.1, legacy macro-macro, Set 3, 30 km/h: state-2 + state-3 HOF %


def old(tag, path):
    r = subprocess.run(["git", "show", f"{tag}:{path}"], capture_output=True, text=True, cwd=ROOT)
    return json.loads(r.stdout) if r.returncode == 0 else None


def new(path):
    f = ROOT / path
    return json.loads(f.read_text()) if f.exists() else None


def current_name(folder):
    """The folder a loop result is written to now: the validation-network loops of 04-05.12.2026 (prefix val_) re-run
    under nets232-239_ (backtest_plan.py); their rows keep the old name."""
    return folder.replace("/closed_loop/val_", "/closed_loop/nets232-239_")


def cls(ci):
    """An exact [0, 0, 0] interval (every network identical) is "zero (no information)", not "n.s." (K21 / G3)."""
    if ci is None:
        return None
    if all(v == 0 for v in ci):
        return "zero (no information)"
    return "below" if ci[2] < 0 else "above" if ci[1] > 0 else "n.s."


def screen_values(d):
    """Older screens lack some parts (calibration from 07.12.2026, the gate from 05.12.2026): those are None."""
    sweep = d["sweep"]
    h, best = min(sweep.items(), key=lambda kv: kv[1]["problems"])
    cal = d.get("calibration", {})
    s2, s3 = cal.get("hof_state2_pct"), cal.get("hof_state3_pct")
    return {"calibration ratio, hotspot Set 2": None if s2 is None else s2 / HOTSPOT_SET2,
            "calibration ratio, macro-only Set 3": None if s3 is None else (s2 + s3) / MACRO_SET3,
            "best flat Hys_eff": float(h),
            "best flat problems/run": best["problems"], "best flat HO/run": best["handovers"],
            "best flat too-late/run": best["too_late"], "best flat too-early/run": best["too_early"],
            "gate (directed - common)": d.get("directed", {}).get("directed_minus_common_per_run"),
            "per-edge headroom": d.get("headroom", {}).get("per_edge_minus_common_per_run")}


SENSITIVITY = {"window 2 s": "problem_rate_window2s", "window 5 s": "problem_rate_window5s",
               "ping-pong weight 0.1": "problem_rate_pp0.1", "ping-pong weight 2": "problem_rate_pp2"}


def old_csv(tag, path):
    r = subprocess.run(["git", "show", f"{tag}:{path}"], capture_output=True, text=True, cwd=ROOT)
    return pd.read_csv(io.StringIO(r.stdout)) if r.returncode == 0 else None


def new_csv(path):
    f = ROOT / path
    return pd.read_csv(f) if f.exists() else None


def paired_ci(runs, column, rival="common_fine"):
    """Dir-GNN minus the rival on one problem-rate column of test_runs.csv: per network the mean over its test runs,
    then the mean and t-based 95 % interval over the networks (the comparison of loop.py's summary)."""
    if runs is None or column not in runs:
        return None
    per_net = runs.pivot_table(index="net", columns="method", values=column, aggfunc="mean")
    if "dirgnn" not in per_net or rival not in per_net:
        return None
    d = (per_net["dirgnn"] - per_net[rival]).to_numpy()
    half = stats.t.ppf(0.975, len(d) - 1) * d.std(ddof=1) / np.sqrt(len(d)) if d.std() > 0 else 0.0
    return [float(d.mean()), float(d.mean() - half), float(d.mean() + half)]


def sensitivity_values(runs):
    """The run register's sensitivity columns (too-early window 2 / 5 s, ping-pong weight 0.1 / 2) against the
    finest flat rival."""
    out = {f"minus common_fine ({name})": paired_ci(runs, col) for name, col in SENSITIVITY.items()}
    return {k: v for k, v in out.items() if v is not None}


def loop_values(summary, front):
    out = {}
    if summary is not None:
        s = summary["summary"]
        m = s.get("mean_per_run", {})
        for k in ("problems", "too_late", "too_early", "handovers"):
            if "dirgnn" in m.get(k, {}):
                out[f"Dir-GNN {k}/run"] = m[k]["dirgnn"]
        for rival in ("common", "common_graph", "common_fine"):
            g = s.get(f"dirgnn_vs_{rival}")
            if g is not None:
                out[f"minus {rival} (problem rate)"] = [g["mean_diff"], g["ci_low"], g["ci_high"]]
    if front is not None:
        out["minus flat front at equal HO"] = front.get("minus_own_front_at_same_handovers")  # since 06.12.2026
    return out


def as_ci(v):
    return v if isinstance(v, list) and len(v) == 3 else None


def rows_for(name, a, b):
    out = []
    for q in dict.fromkeys(list(a or {}) + list(b or {})):
        x, y = (a or {}).get(q), (b or {}).get(q)
        row = {"result": name, "quantity": q, "old": x, "new": y}
        if as_ci(x) or as_ci(y):
            row["old_class"], row["new_class"] = cls(as_ci(x)), cls(as_ci(y))
            row["held"] = None if x is None or y is None else row["old_class"] == row["new_class"]  # None: new or pending
        out.append(row)
    return out


def table(tag):
    files = subprocess.run(["git", "ls-tree", "-r", "--name-only", tag, "experiments/results/"], check=True,
                           capture_output=True, text=True, cwd=ROOT).stdout.split()
    files = [f for f in files if f.split("/")[2].startswith("dirgnn") and "superseded" not in f]
    rows = []
    for f in files:
        rel, name = f[len("experiments/results/"):], f.rsplit("/", 1)[1]
        if name == "screen.json" and rel.count("/") == 1:
            a, b = old(tag, f), new(f)
            rows += rows_for(rel, screen_values(a), b and screen_values(b))
        elif name == "asymmetry.json":
            a, b = old(tag, f), new(f)
            pick = (lambda d: d and {"share > 3 dB": d["share_above_3db"], "mean abs gap dB": d["mean_abs_db"],
                                     "signed gap dB": d.get("into_busier_minus_reverse_db")})
            rows += rows_for(rel, pick(a), pick(b))
        elif name.startswith(("per_cell_", "direct_search")) and name.endswith(".json"):
            a, b = old(tag, f), new(f)
            key = "per_cell_minus_common" if name.startswith("per_cell") else "search_minus_common"
            def pick(d):  # direct_search gives minus common per measure (problems, ping-pong, handovers)
                if not d:
                    return d
                common = d[key] if isinstance(d[key], list) else d[key]["problems"]
                out = {"minus common (problems)": common, "minus own front": d["minus_own_front"]}
                if isinstance(d[key], dict):
                    out |= {f"minus common ({m})": v for m, v in d[key].items() if m != "problems"}
                return out
            rows += rows_for(rel, pick(a), pick(b))
        elif name == "summary.json" and "/closed_loop/" in f:
            d = f.rsplit("/", 1)[0]
            a = loop_values(old(tag, f), old(tag, d + "/front_dirgnn.json"))
            a |= sensitivity_values(old_csv(tag, d + "/test_runs.csv"))
            n = current_name(d)
            b = loop_values(new(n + "/summary.json"), new(n + "/front_dirgnn.json")) if new(n + "/summary.json") else None
            if b is not None:
                b |= sensitivity_values(new_csv(n + "/test_runs.csv"))
            rows += rows_for(rel.rsplit("/", 1)[0], a, b)
    return rows


def fmt(v):
    if v is None:
        return "pending"
    if isinstance(v, list) and len(v) == 3:
        return f"{v[0]:+.2f} [{v[1]:+.2f}, {v[2]:+.2f}]"
    return f"{v:.2f}" if isinstance(v, float) else str(v)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--tag", default="defs-v1")
    p.add_argument("--models", nargs="*", help="only these result folders (one backtest stage); default all")
    p.add_argument("--name", default="backtest_table", help="output file name without extension")
    args = p.parse_args()
    rows = [r for r in table(args.tag) if not args.models or r["result"].split("/")[0] in args.models]
    out = ROOT / "experiments" / "results"
    (out / f"{args.name}.json").write_text(json.dumps(rows, indent=1))
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True, cwd=ROOT).stdout.strip()
    tag_sha = subprocess.run(["git", "rev-parse", "--short", f"{args.tag}^{{commit}}"], capture_output=True, text=True,
                             cwd=ROOT).stdout.strip()
    v2 = subprocess.run(["git", "rev-parse", "--short", "defs-v2^{commit}"], capture_output=True, text=True,
                            cwd=ROOT).stdout.strip()
    lines = [f"Old = git tag {args.tag} ({tag_sha}); new = the result files in the working tree, run under defs-v2 "
             f"(tag {v2}); table written at commit {head}. Each new file's run commit is in the run register "
             f"(R82 row) and the backtest progress log.", "",
             "| result | quantity | old | new | class old -> new | held |", "|---|---|---|---|---|---|"]
    for r in rows:
        c = f"{r['old_class']} -> {r['new_class']}" if "old_class" in r else ""
        held = "" if r.get("held") is None else ("yes" if r["held"] else "NO")
        lines.append(f"| {r['result']} | {r['quantity']} | {fmt(r['old'])} | {fmt(r['new'])} | {c} | {held} |")
    (out / f"{args.name}.md").write_text("\n".join(lines) + "\n")
    done = sum(r["new"] is not None for r in rows)
    print(f"{len(rows)} rows, {done} re-run, {sum(r.get('held') is True for r in rows)} classes held, "
          f"{sum(r.get('held') is False for r in rows)} changed, "
          f"{sum('old_class' in r and r['old'] is None and r['new'] is not None for r in rows)} new (no old value)")


if __name__ == "__main__":
    main()
