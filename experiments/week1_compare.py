"""Week 1 check: the prototype's handover logic against the new one, same scenarios.

Both run the large layout (mobile-large-central-v0, 13 cells, 30 users) for 80
steps with zero CIO, on the prototype's fixed scenarios. The prototype side is
its own baseline simulation (`simulate_with_cio`, iteration 0, README presets),
used unchanged. The new side is `mro.simulator.simulate`. Seed 42 is the one in
the prototype's README; seeds 42-51 show how much the numbers vary.

Also checks that both sides move the users identically, and runs the new
simulator with all CIOs at -6, 0 and +6 dB as a first direction check (the full
sensitivity study is Weeks 3-4).

Run from the repository root:  uv run python experiments/week1_compare.py
"""
import contextlib
import io
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import prototype.recursive_gnn_cio_optimization as proto  # noqa: E402
from mro.simulator import count_ping_pongs, simulate  # noqa: E402

ENV = "mobile-large-central-v0"
STEPS = 80
SEEDS = list(range(42, 52))
PROTO_ARGS = [
    "--output-dir", "/dev/null", "--env-name", ENV, "--num-episodes", "1",
    "--max-steps", str(STEPS), "--parameter-preset", "auto", "--fixed-scenario", "--device", "cpu",
]


def run_prototype(seed):
    """Prototype baseline; records connections and positions through a wrapped helper."""
    rows = []
    orig = proto.get_serving_bs

    def wrapped(core, ue, stations_sorted):
        result = orig(core, ue, stations_sorted)
        rows.append({"ue_id": ue.ue_id, "connected": result is not None, "x": ue.x, "y": ue.y})
        return result

    proto.get_serving_bs = wrapped
    try:
        sys.argv = ["week1_compare"] + PROTO_ARGS + ["--seed", str(seed)]
        args = proto.parse_args()
        n = proto.detect_num_stations(args.env_name, args.num_stations)
        with contextlib.redirect_stdout(io.StringIO()):
            _, _, _, events, _, stats = proto.simulate_with_cio(np.zeros((n, n)), args, 0)
    finally:
        proto.get_serving_bs = orig
    return events, stats, rows


def metrics(events, user_steps_total, connected_steps):
    involving0 = sum(1 for e in events if e["from_bs"] == 0 or e["to_bs"] == 0)
    return {
        "user-steps with a serving cell": connected_steps / user_steps_total,
        "handovers": len(events),
        "handovers involving cell 0": involving0 / max(len(events), 1),
        "ping-pongs (return within 3 steps)": count_ping_pongs(events, 3),
    }


def main():
    table = {"old": [], "new": []}
    extra = {"new: user-steps above mobile-env's connection threshold": [], "old: failures (prototype labels)": []}
    for seed in SEEDS:
        old_events, old_stats, old_rows = run_prototype(seed)
        new = simulate(ENV, seed, STEPS)
        table["old"].append(metrics(old_events, len(old_rows), sum(r["connected"] for r in old_rows)))
        table["new"].append(metrics(new.events, len(new.user_steps), len(new.user_steps)))
        extra["new: user-steps above mobile-env's connection threshold"].append(
            np.mean([r["serving_snr_db"] > r["snr_threshold_db"] for r in new.user_steps]))
        extra["old: failures (prototype labels)"].append(old_stats["failure_count"])
        if seed == SEEDS[0]:
            # The prototype records positions after each step's movement, the new code before it,
            # so prototype step t matches new step t + 1.
            old_xy = np.array([(r["x"], r["y"]) for r in old_rows]).reshape(STEPS, -1, 2)
            new_xy = np.array([(r["ue_x"], r["ue_y"]) for r in new.user_steps]).reshape(STEPS, -1, 2)
            same_paths = np.allclose(old_xy[:-1], new_xy[1:])

    print(f"Layout {ENV}, {STEPS} steps, zero CIO. Seed 42 first, then mean [min, max] over seeds {SEEDS[0]}-{SEEDS[-1]}.")
    print(f"Users move identically in both simulations (seed 42): {same_paths}\n")
    print(f"| Quantity | Old, seed 42 | New, seed 42 | Old, 10 seeds | New, 10 seeds |")
    print("|---|---|---|---|---|")
    for key in table["old"][0]:
        cells = []
        for side in ("old", "new"):
            cells.append(table[side][0][key])
        for side in ("old", "new"):
            vals = [m[key] for m in table[side]]
            cells.append((np.mean(vals), min(vals), max(vals)))
        def fmt(v):
            if isinstance(v, tuple):
                return " ".join(fmt(x) if i == 0 else "" for i, x in enumerate(v)).strip() + f" [{fmt(v[1])}, {fmt(v[2])}]"
            return f"{v:.1%}" if isinstance(v, float) and v <= 1 and key != "handovers" and "ping" not in key else f"{v:g}" if isinstance(v, (int, np.integer)) else f"{v:.1f}"
        print(f"| {key} | " + " | ".join(fmt(c) for c in cells) + " |")
    for key, vals in extra.items():
        print(f"\n{key}: seed 42 = {vals[0]:.3g}, mean over seeds = {np.mean(vals):.3g}")

    print("\nDirection check, new simulator, seed 42, same CIO on every pair:")
    n = 13
    for c in (-6, -3, 0, 3, 6):
        res = simulate(ENV, 42, STEPS, cio_db=np.full((n, n), float(c)))
        print(f"  CIO {c:+d} dB: {len(res.events)} handovers, {count_ping_pongs(res.events, 3)} ping-pongs")


if __name__ == "__main__":
    main()
