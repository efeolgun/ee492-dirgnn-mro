"""The re-run plan of every Dir-GNN result of an earlier definitions version (backtest after a definition fix).

Run from the repository root:
    uv run python experiments/dirgnn/backtest_plan.py --tag defs-v1 > /tmp/plan.tsv
    bash experiments/dirgnn/backtest_run.sh /tmp/plan.tsv
Reads the result files of the git tag (experiments/results/dirgnn*), maps each to the command that writes it and
prints one line per command: stage, key, command (tab-separated), in run order. Training comes before the loops that
use it, loops before their checks, the source model's training before a transfer. Stages (07.12.2026: the
headline claims first): 1 dirgnn_umi_meas and dirgnn_pc, 2 the other PC models (transfer, +3 dB), 3 every other screen,
asymmetry and per-cell or direct search, 4 the scenario family's Dir-GNN, 5 everything else, 6 the summaries, 7 the
Phase 3 results of 17.11.2026 (experiments/results/phase3: baseline, headroom gate and its variants, edge signal).
Files no command writes are listed on stderr; folders named *superseded* are skipped. A loop of the validation
networks (old prefix val_) re-runs under the current name nets232-239_.
"""
import argparse
import json
import re
import subprocess
import sys

PY = ".venv/bin/python experiments/dirgnn"
FIRST = ("dirgnn_umi_meas", "dirgnn_pc")
PC = ("dirgnn_pc_load70", "dirgnn_pc3")
P3 = ".venv/bin/python experiments/phase3"
PHASE3 = [("phase3 baseline", f"{P3}/baseline.py"), ("phase3 headroom", f"{P3}/headroom.py"),
          ("phase3 headroom alizadeh", f"{P3}/headroom.py --rule-weights alizadeh"),
          ("phase3 headroom centre network", f"{P3}/headroom.py --centre network"),
          ("phase3 headroom centre row", f"{P3}/headroom.py --centre row"),
          ("phase3 headroom nmin10", f"{P3}/headroom.py --n-min 10"),
          ("phase3 headroom start 2", f"{P3}/headroom.py --start-hys 2"),
          ("phase3 headroom start 3", f"{P3}/headroom.py --start-hys 3"),
          ("phase3 headroom tau 0.02", f"{P3}/headroom.py --tau 0.02"),
          ("phase3 headroom window 2 s", f"{P3}/headroom.py --window-s 2"),
          ("phase3 headroom window 5 s", f"{P3}/headroom.py --window-s 5"),
          ("phase3 edge signal", f"{P3}/edge_signal.py"), ("phase3 summary", f"{P3}/summary.py")]
RUN = re.compile(r"^(?P<val>val_)?(?:seeds(?P<s0>\d+)-(?P<s1>\d+)_)?(?:from_(?P<src>.+?)_(?=nets|directed|undirected|no_mp))?"
                 r"(?:nets(?P<n0>\d+)-(?P<n1>\d+)_)?(?P<variant>directed|undirected|no_mp)_(?P<sampler>iid|shift)_"
                 r"(?P<update>greedy|eq8)_(?:eta(?P<eta>[\d.]+)|delta(?P<delta>[\d.]+)(?P<pair>_pair)?"
                 r"(?:_backoff(?P<backoff>\d+))?)_lam(?P<lam>[\d.]+)$")
PREDICTION = re.compile(r"^prediction_(?P<sampler>iid|shift)(?:_seeds(?P<s0>\d+)-(?P<s1>\d+))?\.json$")


def git_files(tag):
    out = subprocess.run(["git", "ls-tree", "-r", "--name-only", tag, "experiments/results/"], check=True,
                         capture_output=True, text=True).stdout.split()
    return [f for f in out if f.split("/")[2].startswith("dirgnn") and "superseded" not in f]


def old_json(tag, path):
    return json.loads(subprocess.run(["git", "show", f"{tag}:{path}"], check=True, capture_output=True,
                                     text=True).stdout)


def where(parts):
    """model, --graph/--features arguments and the remaining path parts of a result file."""
    model, rest, graph, features = parts[0], parts[1:], "attempts", "draft"
    if rest and rest[0].startswith("graph_"):
        graph, rest = rest[0][6:], rest[1:]
    if rest and rest[0].startswith("features_"):
        features, rest = rest[0][9:], rest[1:]
    return model, f"--model {model} --graph {graph} --features {features}", rest


def loop_args(run):
    m = RUN.match(run)
    if m is None:
        return None
    g = m.groupdict()
    if g["val"]:  # validation networks, named val_ by the loop of 04-05.12.2026 and nets232-239_ now
        g["n0"], g["n1"] = "232", "239"
    a = f"--variant {g['variant']} --sampler {g['sampler']} --update {g['update']} --lam {g['lam']}"
    a += f" --eta {g['eta']}" if g["update"] == "eq8" else f" --delta {g['delta']}"
    a += " --pair" if g["pair"] else ""
    a += f" --backoff {g['backoff']}" if g["backoff"] else ""
    a += f" --nets {' '.join(map(str, range(int(g['n0']), int(g['n1']) + 1)))}" if g["n0"] else ""
    a += f" --trained-on {g['src']}" if g["src"] else ""
    a += f" --seeds {' '.join(map(str, range(int(g['s0']), int(g['s1']) + 1)))}" if g["s0"] else ""
    nets = f" --nets {' '.join(map(str, range(int(g['n0']), int(g['n1']) + 1)))}" if g["n0"] else ""
    return a, nets, g["src"]


def stage(model, family):
    if model in FIRST:
        return 1
    if model in PC:
        return 2
    return 4 if model in family else 5


def plan(tag):
    files = git_files(tag)
    family = {f.split("/")[2] for f in files if f.split("/")[2].startswith("dirgnn_umi_meas_load")
              and "/closed_loop/" in f}
    rows, unknown = [], []
    for f in files:
        parts = f.split("/")[2:]
        model, base, rest = where(parts)
        name = rest[-1] if rest else ""
        s = stage(model, family)
        if len(parts) == 2 and name == "screen.json":
            sign = old_json(tag, f).get("directed", {}).get("sign", "load")
            rows.append((min(s, 3), 0, f"screen {model}", f"{PY}/screen.py --model {model} --sign {sign}"))
        elif len(parts) == 2 and name == "asymmetry.json":
            rows.append((min(s, 3), 0, f"asymmetry {model}", f"{PY}/asymmetry.py --model {model}"))
        elif len(parts) == 2 and name.startswith("per_cell_"):
            axis = name[len("per_cell_"):].split(".")[0].split("_")[0]
            rows.append((min(s, 3), 1, f"per_cell {model} {axis}", f"{PY}/per_cell.py --model {model} --axis {axis}"))
        elif len(parts) == 2 and name == "direct_search.json":
            rows.append((min(s, 3), 1, f"direct_search {model}", f"{PY}/direct_search.py --model {model}"))
        elif len(parts) == 2 and name == "summary_table.json":
            rows.append((6, 0, f"summarize {model}", f"{PY}/summarize.py {model}"))
        elif len(rest) == 1 and PREDICTION.match(name):
            g = PREDICTION.match(name).groupdict()
            seeds = f" --seeds {' '.join(map(str, range(int(g['s0']), int(g['s1']) + 1)))}" if g["s0"] else ""
            rows.append((s, 2, f"train {base} {g['sampler']}{seeds}",
                         f"{PY}/train.py {base} --sampler {g['sampler']}{seeds}"))
        elif len(rest) == 1 and name.startswith("checks_"):
            sampler = name[len("checks_"):-5]
            rows.append((s, 3, f"checks {base} {sampler}", f"{PY}/checks.py {base} --sampler {sampler}"))
        elif len(rest) == 1 and name.startswith("diagnose_"):
            variant = name[len("diagnose_"):-5]
            sign = "flow" if "flow" in model else "load"
            rows.append((s, 5, f"diagnose {base} {variant}", f"{PY}/diagnose.py {base} --sign {sign} --variant {variant}"))
        elif len(rest) == 3 and rest[0] == "closed_loop":
            run, parsed = rest[1], loop_args(rest[1])
            if parsed is None:
                unknown.append(f)
                continue
            args, nets, src = parsed
            if src and src not in FIRST + PC:
                unknown.append(f)
            if name == "summary.json":
                rows.append((s, 4 if not src else 4.5, f"loop {base} {run}", f"{PY}/loop.py {base} {args}"))
            elif name.startswith("front_"):
                method = name[len("front_"):-5]
                rows.append((s, 5, f"front {base} {run} {method}",
                             f"{PY}/front.py {base} --run {run} --method {method}{nets}"))
            elif name == "kpi.json":
                flat = " --flat-front" if "flat_0.0" in old_json(tag, f)["per_method"] else ""
                rows.append((s, 5, f"kpi {base} {run}", f"{PY}/kpi.py {base} --run {run}{flat}"))
            elif name == "hocost.json":
                rows.append((s, 5, f"hocost {base} {run}", f"{PY}/hocost.py {base} --run {run}"))
            elif name not in ("test_runs.csv", "trace.csv", "final_cio.npz") and not name.endswith((".csv", ".png")):
                unknown.append(f)
        elif not name.endswith((".csv", ".png", ".pt", ".log", ".npz")):
            unknown.append(f)
    rows.append((6, 1, "stats", f"{PY}/stats.py"))
    rows += [(7, i, key, cmd) for i, (key, cmd) in enumerate(PHASE3)]
    rows.append((6, 2, "backtest reference", f"{PY}/backtest.py"))
    seen, out = set(), []
    for st, order, key, cmd in sorted(rows, key=lambda r: (r[0], r[1])):
        if key not in seen:
            seen.add(key)
            out.append((st, key, cmd))
    return out, unknown


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--tag", default="defs-v1", help="git tag of the earlier results")
    args = p.parse_args()
    rows, unknown = plan(args.tag)
    for st, key, cmd in rows:
        print(f"{st}\t{key}\t{cmd}")
    for f in unknown:
        print(f"no command writes {f}", file=sys.stderr)


if __name__ == "__main__":
    main()
