"""Does the trained Dir-GNN see the directed gain the screen finds? (positive-control diagnosis, 06.12.2026)

Run from the repository root after screen.py and train.py --graph full:
    uv run python experiments/dirgnn/diagnose.py --model dirgnn_pc [--sign load] [--variant directed]
Per test network, on the directed screen's grid (screen.py step 5: W_ij = Hys - h + d s_ij, h 1..4, d -2..2):
  predicted  the model's total predicted L + E + P on the full graph, from the sample of the observation run + 85 at
             W = 0 with only the offset features set to each grid point (what the closed loop's first proposal sees);
  actual     the problems per run on the screen's scoring runs (test traffic + 55..59).
Reported: the Spearman rank correlation of predicted and actual over the grid per network; the setting the model picks
(lowest predicted) and its actual problems against the best common setting's (d = 0, chosen on runs + 50..54 as in the
screen); and per h, whether the model prefers some d != 0 over d = 0. If the model ranks the grid well, the closed
loop's search is what misses the gain; if not, the predictor is.
Writes experiments/results/MODEL/graph_full/diagnose_<variant>.json.
"""
import argparse
import json

import numpy as np
from scipy.stats import spearmanr

import data as D
from data import C
from loop import load_models, predictor
from mro.dirgnn.update import with_offsets
from screen import D_DIR, H_DIR, SCORE, SELECT, common, direction


def main():
    p = argparse.ArgumentParser()
    D.add_arguments(p)
    p.add_argument("--sign", choices=["load", "flow"], default="load")
    p.add_argument("--variant", default="directed")
    args = p.parse_args()
    D.setup(args.model, "full", args.features, early_window_s=args.early_window)
    models = load_models(args.variant)
    edges = D.graph(D.TEST_NETS[0])
    rows, picked_minus_common, rho = [], [], []
    for net in D.TEST_NETS:
        s = direction(net, args.sign)
        obs = C.runs(C.jobs_for(C.LARGE, net, [net * 100 + 85], D.HYS_DB, D.TTT, np.zeros((D.N, D.N))))[0]
        sample = D.sample(obs, edges)
        predict = predictor(models, sample)
        pred, act = {}, {}
        for h in H_DIR:
            for d in D_DIR:
                w = common(h) + d * s
                pred[h, d] = float(predict(with_offsets(sample.edge_attr, edges, w)).sum())
                tt = [C.totals(r) for r in C.runs(C.jobs_for(C.LARGE, net, C.test_traffic(net), D.HYS_DB, D.TTT, w))]
                act[h, d] = np.array([t["problems"] for t in tt], dtype=float)
        keys = list(pred)
        rho.append(spearmanr([pred[k] for k in keys], [act[k][SCORE].mean() for k in keys]).statistic)
        pick = min(keys, key=lambda k: (pred[k], abs(k[1])))
        hc = min(H_DIR, key=lambda h: act[h, 0][SELECT].sum())
        picked_minus_common.append(act[pick][SCORE].mean() - act[hc, 0][SCORE].mean())
        rows.append({"net": net, "picked": list(pick), "common_h": hc, "spearman": rho[-1],
                     "prefers_d_per_h": {h: min(D_DIR, key=lambda d: (pred[h, d], abs(d))) for h in H_DIR},
                     "predicted": {f"{h},{d}": pred[h, d] for h, d in keys},
                     "actual": {f"{h},{d}": float(act[h, d][SCORE].mean()) for h, d in keys}})
    out = {"model": args.model, "variant": args.variant, "sign": args.sign, "mean_spearman": float(np.mean(rho)),
           "picked_minus_common_per_run": C.mean_ci(picked_minus_common), "networks": rows}
    with open(D.RESULTS / f"diagnose_{args.variant}.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "networks"}, indent=1))
    for r in rows:
        print(r["net"], "picked", r["picked"], "common h", r["common_h"], "rho", round(r["spearman"], 2),
              "d per h", r["prefers_d_per_h"])


if __name__ == "__main__":
    main()
