"""How different the two directions of a border are, in one unit for every model: the crossing SINR (the source cell's
SINR on the step before the strongest cell changes, mro.dirgnn.sample.crossing_sinr) of i->j minus that of j->i, in dB.

Per test network, the first closed-loop observation run (traffic net*100 + 85, W = 0); pairs crossed at least
MIN_CROSSINGS times each way. Reported: mean and quantiles of |difference|, share of pairs above 1 and 3 dB, and the
mean signed difference with the pair ordered by served user-steps (busier cell second; the load sign of screen.py);
and the mean crossing SINR over all crossings (how close the borders are to radio link failure).
Writes experiments/results/MODEL/asymmetry.json.
Run from the repository root:  uv run python experiments/dirgnn/asymmetry.py --model MODEL
"""
import argparse
import json

import numpy as np

import data as D
import common as C

MIN_CROSSINGS = 3


def measure():
    """The asymmetry of the model set up in data.py (without its name)."""
    diffs, signed, level = [], [], []
    for net in D.TEST_NETS:
        rec = C.runs(C.jobs_for(C.LARGE, net, [net * 100 + 85], D.HYS_DB, D.TTT, np.zeros((D.N, D.N))))[0]
        n = rec["crossings"]
        s = rec["crossing_sinr"] / np.maximum(n, 1)
        load = rec["load_user_steps"].astype(float)
        level.append(rec["crossing_sinr"].sum() / max(n.sum(), 1))
        for i in range(D.N):
            for j in range(i + 1, D.N):
                if min(n[i, j], n[j, i]) >= MIN_CROSSINGS:
                    diffs.append(s[i, j] - s[j, i])
                    if load[i] != load[j]:  # i -> j into the busier cell counts as +
                        signed.append((s[i, j] - s[j, i]) * np.sign(load[j] - load[i]))
    a = np.abs(diffs)
    return {"mean_crossing_sinr_db": float(np.mean(level)), "pairs": len(a),
            "mean_abs_db": float(a.mean()),
            "quantiles_abs_db": {q: float(np.quantile(a, q)) for q in (0.5, 0.9)},
            "share_above_1db": float((a > 1).mean()), "share_above_3db": float((a > 3).mean()),
            # over pairs; pairs of one network are not independent, so the interval is a rough guide only
            "into_busier_minus_reverse_db": C.mean_ci(signed)}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model", choices=D.MODELS, required=True)
    args = p.parse_args()
    D.setup(args.model, "full", "rsrq")
    out = {"model": args.model, **measure()}
    (D.RESULTS.parents[1] / "asymmetry.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out))


if __name__ == "__main__":
    main()
