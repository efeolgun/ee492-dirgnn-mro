"""Why is there (no) room for a directed per-edge correction? Diagnostic table over scenarios (run register R85).

Run from the repository root:
    uv run python experiments/dirgnn/room_diagnostic.py --models M ... [--done FILE]
--models lists the models whose R82 stage has passed the independent review's G4 (pre-registration amendment O1); a model whose
screen key is not in the backtest done file is "pending". Reads only existing files of experiments/results/MODEL/:
screen.json, asymmetry.json, the rsrq directed pair loop's front_dirgnn.json, and notes which oracle files exist.
Writes experiments/results/diagnostics/r85_room/room_table.json and .md.
Columns D1-D12 and the category rule: the development records (12:34Z, amended 12:36Z, section 6):
  ROOM: directed gate (D7) or the fixed Dir-GNN arm (D12) has a 95 % interval below 0;
  FLOOR: else, at least 5 of 10 networks have 0 problems at the chosen common setting (sign test cannot reach 0.05);
  ROOM OFF BEST FLAT: else, a fixed-h gate passes (Holm over h, p < 0.05, mean < 0) and the directed problems there are
      below the chosen common setting's problems; STRUCTURE WITHOUT USABLE ROOM: a fixed h passes but they are not;
  NO DIRECTION: otherwise.
The table is descriptive (ÖLÇÜM / KEŞİF): Holm controls the error within a model only.
"""
import argparse
import collections
import json
import pathlib

import numpy as np
from scipy.stats import t as student_t

from stats import holm, paired_test

RESULTS = pathlib.Path(__file__).resolve().parents[1] / "results"
OUT = RESULTS / "diagnostics" / "r85_room"
T_975_DF9 = 2.262  # the table value common.mean_ci uses for 10 networks
SET2_STATE2_PCT = 3.705  # TR 36.839 V11.1.0 Table 5.5.1.2.1, hotspot calibration, Set 2, state 2, 3 km/h
SET3_MACRO_TOTAL_PCT = 2.446505  # Table 5.5.2.2.1, macro-only, Set 3, 30 km/h, state 2 + state 3
FLOOR_MAJORITY = 5  # of 10 networks: with <= 5 informative networks an exact sign test cannot reach p < 0.05
TYPES = ("too_late", "too_early", "wrong_cell", "ping_pong", "hof_on_target")
PAIR_ARM = "graph_full/features_rsrq/closed_loop/directed_iid_greedy_delta1_pair_lam1"


def p_from_ci(mean, upper):
    """Two-sided t-test p from a stored mean and the upper end of its 95 % t interval over 10 networks."""
    se = (upper - mean) / T_975_DF9
    if se <= 0:
        return 1.0
    return float(2 * student_t.sf(abs(mean / se), 9))


def ci(test):
    return [round(test["mean"], 3), round(test["ci95"][0], 3), round(test["ci95"][1], 3)]


def best_flat(sweep):
    """Integer-grid best flat point: fewest problems; ties to the higher Hys_eff, then fewer handovers."""
    return min(sweep, key=lambda h: (sweep[h]["problems"], -float(h), sweep[h]["handovers"]))


def fixed_h_rows(directed):
    fixed = directed["fixed_h"]
    p = [p_from_ci(f["directed_minus_common_per_run"][0], f["directed_minus_common_per_run"][2]) for f in fixed]
    p_holm = holm(np.array(p)) if fixed else []
    rows = []
    for f, pi, qi in zip(fixed, p, p_holm):
        diff = f["directed_minus_common_per_run"]
        d_mode = collections.Counter(f["chosen_d"]).most_common(1)[0][0]
        pareto = next((q for q in directed["pareto"] if q["h_eff"] == f["h_eff"] and q["d"] == d_mode), None)
        rows.append({"h_eff": f["h_eff"], "common_problems_per_run": round(f["common_problems_per_run"], 3),
                     "directed_minus_common": [round(x, 3) for x in diff], "p": round(pi, 4), "p_holm": round(float(qi), 4),
                     "directed_problems_per_run": round(f["common_problems_per_run"] + diff[0], 3),
                     "modal_d": d_mode, "handovers_per_run_at_modal_d": pareto and round(pareto["handovers_per_run"], 2)})
    return rows


def screen_columns(screen):
    sweep, cal, dirs = screen["sweep"], screen["calibration"], screen["directed"]
    h = best_flat(sweep)
    flat = sweep[h]
    ties = [k for k in sweep if k != h and sweep[k]["problems"] == flat["problems"]]
    head = screen["headroom"]["per_network"]
    gate_diff = [r["directed"] - r["common"] for r in dirs["per_network"]]
    asym = screen["asymmetry_w0"]
    return {
        "D1_best_flat_integer_grid": {"hys_eff": h, "tied_with": ties, "problems_per_run": flat["problems"],
                                      "handovers_per_run": flat["handovers"]},
        "D2_type_share": {t: (flat[t] / flat["problems"] if flat["problems"] else None) for t in TYPES}
        | {"hof_state2_per_run": flat["hof_state2"], "hof_state3_per_run": flat["hof_state3"]},
        "D3_calibration": {"state2_over_set2_hotspot": cal["hof_state2_pct"] / SET2_STATE2_PCT,
                           "state2_plus_3_over_set3_macro": (cal["hof_state2_pct"] + cal["hof_state3_pct"])
                           / SET3_MACRO_TOTAL_PCT, "scope": "not like-for-like (other TR 36.839 scenarios); L55, L59"},
        "D4_floor": {"floor_networks": dirs["floor_networks"],
                     "informative_networks": int(sum(d != 0 for d in gate_diff))},
        "D5_edge_concentration": {
            "share_of_active_edges_with_problems": float(np.mean(
                [r["active_edges_with_problems_at_common"] / r["active_edges"] for r in head])),
            "problems_per_problem_edge_per_run": float(np.mean(
                [r["common"] / r["active_edges_with_problems_at_common"] for r in head
                 if r["active_edges_with_problems_at_common"]] or [0.0]))},
        "D6_undirected_per_edge_minus_common": ci(paired_test([r["per_edge"] - r["common"] for r in head])),
        "D7_directed_gate": ci(paired_test(gate_diff)) + [float(np.mean([r["common"] for r in dirs["per_network"]]))],
        "D8_fixed_h": fixed_h_rows(dirs),
        "D9_attempt_asymmetry": {"significant_pairs": asym["significant_attempts"], "pairs": asym["pairs"],
                                 "share": asym["significant_attempts"] / asym["pairs"], "note": "descriptive, no test"},
    }


def category(row):
    d12 = row.get("D12_pair_arm_minus_front")
    if row["D7_directed_gate"][2] < 0 or (d12 and d12[2] < 0):
        return "ROOM"
    if row["D4_floor"]["floor_networks"] >= FLOOR_MAJORITY:
        return "FLOOR"
    passing = [f for f in row["D8_fixed_h"] if f["p_holm"] < 0.05 and f["directed_minus_common"][0] < 0]
    if not passing:
        return "NO DIRECTION"
    best_common = row["D7_directed_gate"][3]
    if any(f["directed_problems_per_run"] < best_common for f in passing):
        return "ROOM OFF BEST FLAT"
    return "STRUCTURE WITHOUT USABLE ROOM"


def row_for(model, done, results=RESULTS):
    if f"screen {model}" not in done:
        return {"model": model, "status": "pending"}
    folder = results / model
    row = {"model": model, "status": "done", "sources": [f"experiments/results/{model}/screen.json"]}
    row |= screen_columns(json.loads((folder / "screen.json").read_text()))
    if f"asymmetry {model}" in done and (folder / "asymmetry.json").exists():
        a = json.loads((folder / "asymmetry.json").read_text())
        row["D10_crossing_sinr_gap"] = {"share_above_3db": a["share_above_3db"], "mean_abs_db": a["mean_abs_db"],
                                        "into_busier_minus_reverse_db": a["into_busier_minus_reverse_db"]}
        row["sources"].append(f"experiments/results/{model}/asymmetry.json")
    row["D11_oracle_files"] = [n for n in ("direct_search", "per_cell_row", "per_cell_column")
                               if (folder / f"{n}.json").exists()]
    front = folder / PAIR_ARM / "front_dirgnn.json"
    if front.exists():
        f = json.loads(front.read_text())
        row["D1b_best_flat_front_0p5db"] = min(f["front"], key=lambda p: p["problems_per_run"])
        row["D12_pair_arm_minus_front"] = [round(x, 3) for x in f["minus_own_front_at_same_handovers"]]
        row["sources"].append(f"experiments/results/{model}/{PAIR_ARM}/front_dirgnn.json")
    row["category"] = category(row)
    return row


def markdown(rows):
    lines = ["| model | category | D1 h / prob / HO | TL share | floor / informative | D5 edges w/ prob | D6 undirected | "
             "D7 gate (+ common) | D8 fixed h: mean (p_holm) -> directed prob | D9 sig. pairs | D10 >3 dB | D12 pair arm |",
             "|" + "---|" * 12]
    for r in rows:
        if r["status"] != "done":
            lines.append(f"| {r['model']} | pending |" + " |" * 10)
            continue
        d1, d9, tl = r["D1_best_flat_integer_grid"], r["D9_attempt_asymmetry"], r["D2_type_share"]["too_late"]
        fx = "; ".join(f"h{f['h_eff']}: {f['directed_minus_common'][0]:+.2f} ({f['p_holm']:.3f}) -> "
                       f"{f['directed_problems_per_run']:.2f}" for f in r["D8_fixed_h"])
        d10 = r.get("D10_crossing_sinr_gap", {}).get("share_above_3db")
        lines.append(
            f"| {r['model']} | {r['category']} | {d1['hys_eff']} / {d1['problems_per_run']:.2f} / "
            f"{d1['handovers_per_run']:.1f} | {'-' if tl is None else f'{tl:.2f}'} | "
            f"{r['D4_floor']['floor_networks']} / {r['D4_floor']['informative_networks']} | "
            f"{r['D5_edge_concentration']['share_of_active_edges_with_problems']:.2f} | "
            f"{r['D6_undirected_per_edge_minus_common']} | {[round(x, 2) for x in r['D7_directed_gate']]} | {fx} | "
            f"{d9['significant_pairs']}/{d9['pairs']} | {'-' if d10 is None else f'{d10:.2f}'} | "
            f"{r.get('D12_pair_arm_minus_front', '-')} |")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs="+", required=True, help="models of R82 stages that passed the independent review's G4")
    ap.add_argument("--done", default=str(RESULTS / "backtest_done.txt"))
    ap.add_argument("--out", default=str(OUT), help="output folder (R98: its own, so the R85 table stays)")
    args = ap.parse_args()
    out = pathlib.Path(args.out)
    done = set(pathlib.Path(args.done).read_text().split("\n"))
    rows = [row_for(m, done) for m in args.models]
    out.mkdir(parents=True, exist_ok=True)
    (out / "room_table.json").write_text(json.dumps(
        {"preregistration": "the development records (12:34Z, amended 12:36Z)", "rows": rows}, indent=1))
    (out / "room_table.md").write_text(markdown(rows) + "\n")
    print(markdown(rows))


if __name__ == "__main__":
    main()
