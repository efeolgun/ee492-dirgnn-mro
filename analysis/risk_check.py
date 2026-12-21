"""How the prototype's edge "risk" is built and how it turns into CIO values.

Runs the prototype unchanged with the large-environment settings from
`prototype/README.md` and records, for every iteration, the candidate CIO
matrix and the matrix the safety gate accepted. With `--flip` the sign of the
candidate step is reversed before the safety gate, to test whether the update
direction explains the higher failure rate.

Run from the repository root:
    uv run python analysis/risk_check.py
    uv run python analysis/risk_check.py --flip
"""
import argparse
import pathlib
import sys

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import prototype.recursive_gnn_cio_optimization as P  # noqa: E402

PROTOTYPE_ARGS = [
    "--env-name", "mobile-large-central-v0", "--num-episodes", "1", "--max-steps", "80",
    "--iterations", "5", "--min-train-graphs", "10", "--epochs-per-iteration", "3",
    "--hidden-dim", "16", "--num-layers", "2", "--batch-size", "16",
    "--parameter-preset", "auto", "--fixed-scenario", "--device", "cpu",
]


def run(output_dir, flip):
    gate_calls = []
    original_update = P.update_cio_from_risk
    original_gate = P.choose_safe_cio_update

    def update(cio, risk, activity, args):
        candidate = original_update(cio, risk, activity, args)
        return cio - (candidate - cio) if flip else candidate

    def gate(current, candidate, fallback, args, baseline):
        accepted, handovers, corrected = original_gate(current, candidate, fallback, args, baseline)
        gate_calls.append((current.copy(), candidate.copy(), accepted.copy()))
        return accepted, handovers, corrected

    P.update_cio_from_risk = update
    P.choose_safe_cio_update = gate
    sys.argv = ["risk_check", "--output-dir", str(output_dir)] + PROTOTYPE_ARGS
    P.run_recursive_optimization(P.parse_args())
    P.update_cio_from_risk = original_update
    P.choose_safe_cio_update = original_gate
    return gate_calls


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--flip", action="store_true")
    parser.add_argument("--output-dir", default=None)
    opts = parser.parse_args()
    out = pathlib.Path(opts.output_dir or ROOT / "results" / ("risk_check_flip" if opts.flip else "risk_check"))
    gate_calls = run(out, opts.flip)

    edges = pd.read_csv(out / "recursive_edge_features.csv")
    comparison = pd.read_csv(out / "gnn_vs_baseline_comparison.csv")
    n = int(edges.src_bs.max()) + 1
    off = ~np.eye(n, dtype=bool)

    print("\nRun:", "update sign flipped" if opts.flip else "prototype unchanged")
    print(comparison[["method", "handover_count", "failure_rate"]].to_string(index=False))

    active = edges[edges.handover_count > 0]
    target = (active.handover_count - active.normal_handovers) / active.handover_count.clip(lower=1)
    observed = active.failure_count / active.handover_count.clip(lower=1)
    print("\nTarget vs input features")
    print(f"  edge-step rows: {len(edges)}, with a handover: {len(active)} ({len(active) / len(edges):.2%})")
    print(f"  rows where target == (handover_count - normal_handovers) / handover_count: "
          f"{int(np.isclose(target, observed).sum())} of {len(active)}")

    print("\nPer iteration")
    for k, (current, candidate, accepted) in enumerate(gate_calls):
        it = edges[edges.iteration == k]
        agg = it.groupby(["src_bs", "dst_bs"])[["handover_count", "failure_count"]].sum()
        agg = agg[agg.handover_count > 0]
        last_step = it[it.step == it.step.max()]
        risk = pd.read_csv(out / f"predicted_risk_matrix_iteration_{k:03d}.csv", header=None).values
        pred = np.array([risk[i, j] for i, j in agg.index])
        ratio = (agg.failure_count / agg.handover_count).values
        corr = np.corrcoef(pred, ratio)[0, 1] if len(agg) > 1 and ratio.std() > 0 else float("nan")
        step = candidate - current
        change = accepted - current
        nz = np.abs(step[off]) > 1e-12
        scale = float(np.median(change[off][nz] / step[off][nz])) if nz.any() else float("nan")
        print(f"  iter {k}: directed edges with handovers {len(agg)}, active edges at the last step "
              f"{int((last_step.handover_count > 0).sum())}, predicted risk std {risk[off].std():.4f}, "
              f"corr(predicted, observed f/h) {corr:+.2f}, candidate step entries changed {int(nz.sum())}, "
              f"max |step| {np.abs(step[off]).max():.3f}, gate scale {scale:g}")
    final = pd.read_csv(out / "final_cio_matrix.csv", header=None).values
    print(f"\nFinal CIO: {int((np.abs(final[off]) > 1e-12).sum())} nonzero entries, "
          f"min {final[off].min():.3f}, max {final[off].max():.3f}")


if __name__ == "__main__":
    main()
