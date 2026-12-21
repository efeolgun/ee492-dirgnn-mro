"""Table of the headroom test and its robustness checks (reads experiments/results/phase3/headroom*/gate.json).

Run from the repository root:  uv run python experiments/phase3/summary.py
"""
import argparse
import json
import pathlib
import sys

import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as C  # noqa: E402



def main():
    parser = argparse.ArgumentParser()
    C.add_model_argument(parser)
    C.use_model(parser.parse_args().model)
    RES = C.RESULTS
    rows = []
    for d in sorted(RES.glob("headroom*")):
        if not (d / "gate.json").exists():
            continue
        g = json.load(open(d / "gate.json"))
        m = g["main"]
        trace = pd.read_csv(d / "trace.csv")
        kept = trace[(trace.iteration > 0) & trace.accepted].groupby("net").size().reindex(C.TEST_NETS, fill_value=0)
        test = pd.read_csv(d / "test_runs.csv")
        e = test[test.method == "per_edge"]
        c = test[test.method == "common"]
        rows.append({"variant": d.name.replace("headroom_", "").replace("headroom", "main"),
                     "common_rate": m["rate_common"], "per_edge_rate": m["rate_per_edge"],
                     "relative_reduction": m["relative_reduction"], "diff": m["mean_diff"],
                     "ci_low": m["ci_low"], "ci_high": m["ci_high"], "go": g.get("go"),
                     "networks_with_a_kept_step": int((kept > 0).sum()), "steps_kept": int(kept.sum()),
                     "too_late_change": e.too_late.mean() - c.too_late.mean(),
                     "early_change": (e.too_early + e.wrong_cell).mean() - (c.too_early + c.wrong_cell).mean(),
                     "ping_pong_change": e.ping_pong.mean() - c.ping_pong.mean()})
        if "per_edge_vs_start_common" in g:
            s = g["per_edge_vs_start_common"]
            rows[-1]["vs_start_common_relative"] = s["relative_reduction"]
            rows[-1]["start_common_vs_tuned_relative"] = g["start_common_vs_network_tuned"]["relative_reduction"]
    df = pd.DataFrame(rows)
    df.to_csv(RES / "headroom_summary.csv", index=False)
    pd.set_option("display.width", 250)
    print(df.round(4).to_string(index=False))


if __name__ == "__main__":
    main()
