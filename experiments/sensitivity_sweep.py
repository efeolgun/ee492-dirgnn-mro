"""CIO sensitivity study (proposal, Phase 1; Table II, Weeks 3-4; Milestone 1).

"A common offset from -6 dB to +6 dB is applied first to all cell pairs and then
to a single pair, and the number of handovers and the share of each failure type
are recorded. This checks that the CIO changes the decisions in the expected
direction before any learning is done."

Setup: large layout (mobile-large-central-v0, 13 cells, 30 users), 80 steps,
the prototype's fixed scenarios, seeds 42-51. The sweep is repeated for
hysteresis 0, 3 and 6 dB and time-to-trigger 0 and 2 steps, because a common
positive offset only makes sense together with hysteresis (see README).

Failure types: the TS 36.300 too-early / too-late labels come in Phase 2, so
this sweep records the handover count, ping-pongs, and two offset-free measures
of lateness: the share of user-steps not on the strongest cell and how far, in
dB, the serving cell is below the strongest cell on average.

Single pair: the directed pair with the most handovers with zero CIO, no
hysteresis and no time-to-trigger, summed over the seeds.

Run from the repository root:  uv run python experiments/sensitivity_sweep.py
(about 22 minutes on 4 cores). `--plots-only` redraws the tables and figures
from a saved `experiments/results/sweep_runs.csv`.
"""
import itertools
import pathlib
import sys
from multiprocessing import Pool

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from mro.simulator import count_ping_pongs, simulate  # noqa: E402

ENV = "mobile-large-central-v0"
N = 13
STEPS = 80
SEEDS = list(range(42, 52))
OFFSETS = list(range(-6, 7))
HYS = [0.0, 3.0, 6.0]
TTT = [0, 2]
OUT = ROOT / "experiments" / "results"


def run_one(job):
    mode, pair, offset, hys, ttt, seed = job
    cio = np.zeros((N, N))
    if mode == "all":
        cio[:] = offset
    else:
        cio[pair] = offset
    res = simulate(ENV, seed, STEPS, cio_db=cio, hys_db=hys, ttt_steps=ttt)
    us = pd.DataFrame(res.user_steps)
    events = res.events
    row = {
        "mode": mode, "offset_db": offset, "hys_db": hys, "ttt_steps": ttt, "seed": seed,
        "handovers": len(events),
        "ping_pongs": count_ping_pongs(events, 3),
        "not_on_best_cell": float((us.serving_bs != us.best_bs).mean()),
        "db_below_best": float((us.best_snr_db - us.serving_snr_db).mean()),
    }
    if pair is not None:
        i, j = pair
        row["pair"] = f"{i}->{j}"
        row["handovers_on_pair"] = sum(1 for e in events if (e["from_bs"], e["to_bs"]) == (i, j))
        row["handovers_on_reverse"] = sum(1 for e in events if (e["from_bs"], e["to_bs"]) == (j, i))
    return row


def busiest_pair(pool):
    counts = np.zeros((N, N), dtype=int)
    for res in pool.starmap(simulate, [(ENV, s, STEPS) for s in SEEDS]):
        for e in res.events:
            counts[e["from_bs"], e["to_bs"]] += 1
    i, j = np.unravel_index(np.argmax(counts), counts.shape)
    return (int(i), int(j)), counts


def summarize(df, keys, cols):
    g = df.groupby(keys)[cols]
    mean = g.mean().add_suffix("_mean")
    lo = g.min().add_suffix("_min")
    hi = g.max().add_suffix("_max")
    return pd.concat([mean, lo, hi], axis=1).reset_index()


def plot(summary, value, ylabel, title, path, logy=False):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    colors = {0.0: "#2a78d6", 3.0: "#eb6834", 6.0: "#1baf7a"}
    styles = {0: ("-", "o"), 2: ("--", "s")}
    fig, ax = plt.subplots(figsize=(6.4, 4.0), dpi=150)
    for hys in HYS:
        for ttt in TTT:
            s = summary[(summary.hys_db == hys) & (summary.ttt_steps == ttt)].sort_values("offset_db")
            ls, mk = styles[ttt]
            ax.plot(s.offset_db, s[f"{value}_mean"], ls, marker=mk, markersize=4, linewidth=1.6,
                    color=colors[hys], label=f"Hys {hys:g} dB, TTT {ttt} steps")
            ax.fill_between(s.offset_db, s[f"{value}_min"], s[f"{value}_max"], color=colors[hys], alpha=0.10, linewidth=0)
    ax.set_xlabel("CIO offset (dB)")
    ax.set_ylabel(ylabel)
    ax.set_title(title, fontsize=10)
    ax.set_xticks(OFFSETS)
    if logy:
        ax.set_yscale("symlog", linthresh=10)
        ax.set_ylim(bottom=0)
    ax.grid(True, color="#e6e6e3", linewidth=0.6)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.legend(fontsize=7, frameon=False, ncol=2)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    if "--plots-only" in sys.argv:
        # Redraw the tables and figures from a saved sweep_runs.csv without re-running the simulations.
        df = pd.read_csv(OUT / "sweep_runs.csv")
        i, j = df.loc[df["mode"] == "pair", "pair"].iloc[0].split("->")
        pair = (int(i), int(j))
    else:
        with Pool() as pool:
            pair, counts = busiest_pair(pool)
            print(f"Busiest pair with zero CIO (seeds {SEEDS[0]}-{SEEDS[-1]}): {pair[0]}->{pair[1]} "
                  f"with {counts[pair]} handovers; reverse {counts[pair[::-1]]}")
            jobs = [("all", None, o, h, t, s) for o, h, t, s in itertools.product(OFFSETS, HYS, TTT, SEEDS)]
            jobs += [("pair", pair, o, h, t, s) for o, h, t, s in itertools.product(OFFSETS, HYS, TTT, SEEDS)]
            rows = pool.map(run_one, jobs, chunksize=4)
        df = pd.DataFrame(rows)
        df.to_csv(OUT / "sweep_runs.csv", index=False)
    keys = ["offset_db", "hys_db", "ttt_steps"]
    cols = ["handovers", "ping_pongs", "not_on_best_cell", "db_below_best"]
    all_sum = summarize(df[df["mode"] == "all"], keys, cols)
    pair_sum = summarize(df[df["mode"] == "pair"], keys, cols + ["handovers_on_pair", "handovers_on_reverse"])
    all_sum.to_csv(OUT / "sweep_all_pairs.csv", index=False)
    pair_sum.to_csv(OUT / "sweep_single_pair.csv", index=False)
    p = f"{pair[0]}->{pair[1]}"
    plot(all_sum, "handovers", "Handovers per run", "Same CIO on all pairs: handovers (mean, min-max over 10 seeds)",
         OUT / "sweep_all_handovers.png", logy=True)
    plot(all_sum, "ping_pongs", "Ping-pongs per run", "Same CIO on all pairs: ping-pongs", OUT / "sweep_all_pingpongs.png", logy=True)
    plot(all_sum, "db_below_best", "Mean dB below strongest cell", "Same CIO on all pairs: serving cell vs strongest cell",
         OUT / "sweep_all_db_below_best.png")
    plot(pair_sum, "handovers_on_pair", f"Handovers {p} per run", f"CIO on pair {p} only: handovers on that pair",
         OUT / "sweep_pair_handovers.png")
    plot(pair_sum, "handovers_on_reverse", f"Handovers {pair[1]}->{pair[0]} per run",
         f"CIO on pair {p} only: handovers in the reverse direction", OUT / "sweep_pair_reverse.png")
    pd.set_option("display.width", 200)
    print(all_sum[keys + [c + "_mean" for c in cols]].round(3).to_string(index=False))
    print(pair_sum[keys + ["handovers_on_pair_mean", "handovers_on_reverse_mean", "handovers_mean"]].round(2).to_string(index=False))


if __name__ == "__main__":
    main()
