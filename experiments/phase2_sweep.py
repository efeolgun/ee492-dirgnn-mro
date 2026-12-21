"""CIO sensitivity study with the Phase 2 channel model and failure labels (proposal, Phase 2, Weeks 5-7).

The Milestone 1 sweep (`sensitivity_sweep.py`) could not record "the share of
each failure type", because the simulator had no radio link failures. This
sweep repeats it with the Phase 2 simulator:

- path loss: mobile-env's Hata model with the distance in km (`hata-km`);
- shadowing: TR 38.901 UMa NLOS, 6 dB, 50 m, one fixed map per cell and seed;
- A3 metric: SINR under full load (Eq. 4), L3 filter k = 4 (Eq. 3; fc4 is the
  TS 36.331 default);
- movement over the whole layout, half of the users at 30 km/h, half at 1.5 m/s;
- one step = 200 ms, 400 steps (80 s);
- radio link failure: serving SINR below -8 dB for 5 steps (1 s); too-early /
  wrong-cell window 5 steps (1 s). These three values are provisional and are
  checked in the threshold sensitivity part below, as the proposal asks.

Grid: large layout, seeds 42-51, common CIO -6 ... +6 dB on all pairs and then
on the busiest single pair, hysteresis 3 and 6 dB, time-to-trigger 0 and 3
steps (600 ms, the whole number of steps closest to the standard 640 ms).
Threshold sensitivity: Hys 3 dB, TTT 0, common CIO -6 / 0 / +6 dB, Qout
-10 / -8 / -6 dB, RLF duration 3 / 5 / 10 steps; the window (which does not
change the simulation, only the labels) is re-applied afterwards at 3 / 5 / 10
steps.

Run from the repository root:  uv run python experiments/phase2_sweep.py
(about an hour on 4 cores). `--plots-only` redraws from the saved CSV files.
"""
import itertools
import pathlib
import sys
from multiprocessing import Pool

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from mro.labels import FAILURE_TYPES, RlfConfig, classify_rlf  # noqa: E402
from mro.simulator import ChannelConfig, count_ping_pongs, simulate  # noqa: E402

ENV = "mobile-large-central-v0"
N = 13
STEP_S = 0.2
STEPS = 400
PING_PONG_STEPS = 15  # 3 s, the Milestone 1 window of 3 steps of (inferred) 1 s each
SEEDS = list(range(42, 52))
OFFSETS = list(range(-6, 7))
HYS = [3.0, 6.0]
TTT = [0, 3]
CHANNEL = ChannelConfig(pathloss="hata-km", shadowing_std_db=6.0, shadowing_dcorr_m=50.0, metric="sinr", filter_k=4,
                        whole_map=True, vehicle_share=0.5, step_s=STEP_S)
RLF = RlfConfig(q_out_db=-8.0, rlf_steps=5, window_steps=5)
SENS_OFFSETS = [-6, 0, 6]
SENS_QOUT = [-10.0, -8.0, -6.0]
SENS_RLF_STEPS = [3, 5, 10]
SENS_WINDOWS = [3, 5, 10]
OUT = ROOT / "experiments" / "results" / "phase2"
FAIL = ["too_late", "too_early", "wrong_cell"]


def summarize_run(res, rlf, pair=None):
    events = res.events
    us = pd.DataFrame(res.user_steps)
    types = pd.Series([f["type"] for f in res.failures], dtype=object)
    row = {
        "handovers": len(events),
        "ping_pongs": count_ping_pongs(events, PING_PONG_STEPS),
        "rlfs": len(res.failures),
        "mean_serving_sinr_db": float(us.serving_sinr_db.mean()),
        "outage_share": float((us.serving_sinr_db < rlf.q_out_db).mean()),
        "not_on_best_cell": float((us.serving_bs != us.best_bs).mean()),
    }
    for t in FAILURE_TYPES:
        row[t] = int((types == t).sum())
    mobility = sum(row[t] for t in FAIL)
    row["mobility_failures"] = mobility
    # Failure rate as in the proposal's risk r = f / h: mobility failures per handover attempt.
    # A too-late failure is a handover that should have happened, so it counts as an attempt too.
    row["failure_rate"] = mobility / max(row["handovers"] + row["too_late"], 1)
    if pair is not None:
        i, j = pair
        row["pair"] = f"{i}->{j}"
        row["handovers_on_pair"] = sum(1 for e in events if (e["from_bs"], e["to_bs"]) == (i, j))
        row["handovers_on_reverse"] = sum(1 for e in events if (e["from_bs"], e["to_bs"]) == (j, i))
        for t in FAIL:
            row[f"{t}_on_pair"] = sum(1 for f in res.failures if f["type"] == t and (f["edge_from"], f["edge_to"]) == (i, j))
            row[f"{t}_on_reverse"] = sum(1 for f in res.failures if f["type"] == t and (f["edge_from"], f["edge_to"]) == (j, i))
    return row


def run_main(job):
    mode, pair, offset, hys, ttt, seed = job
    cio = np.zeros((N, N))
    if mode == "all":
        cio[:] = offset
    else:
        cio[pair] = offset
    res = simulate(ENV, seed, STEPS, cio_db=cio, hys_db=hys, ttt_steps=ttt, channel=CHANNEL, rlf=RLF)
    row = {"mode": mode, "offset_db": offset, "hys_db": hys, "ttt_steps": ttt, "seed": seed}
    row.update(summarize_run(res, RLF, pair if mode == "pair" else None))
    return row


def run_sensitivity(job):
    offset, q_out, rlf_steps, seed = job
    rlf = RlfConfig(q_out_db=q_out, rlf_steps=rlf_steps, window_steps=RLF.window_steps)
    res = simulate(ENV, seed, STEPS, cio_db=np.full((N, N), float(offset)), hys_db=3.0, ttt_steps=0,
                   channel=CHANNEL, rlf=rlf)
    rows = []
    for window in SENS_WINDOWS:
        counts = dict.fromkeys(FAILURE_TYPES, 0)
        for f in res.failures:
            last = None if f["last_ho_step"] is None else (f["last_ho_step"], f["last_ho_from"], f["last_ho_to"])
            kind, _ = classify_rlf(f["step"], f["failed_bs"], f["reestablished_bs"], last, window)
            counts[kind] += 1
        rows.append({"offset_db": offset, "q_out_db": q_out, "rlf_steps": rlf_steps, "window_steps": window,
                     "seed": seed, "handovers": len(res.events), "rlfs": len(res.failures), **counts})
    return rows


def busiest_pair(pool):
    jobs = [(ENV, s, STEPS, None, 3.0, 0.0, 0, CHANNEL, RLF) for s in SEEDS]
    counts = np.zeros((N, N), dtype=int)
    for res in pool.starmap(simulate, jobs):
        for e in res.events:
            counts[e["from_bs"], e["to_bs"]] += 1
    i, j = np.unravel_index(np.argmax(counts), counts.shape)
    return (int(i), int(j)), counts


def summarize(df, keys, cols):
    g = df.groupby(keys)[cols]
    return pd.concat([g.mean().add_suffix("_mean"), g.min().add_suffix("_min"), g.max().add_suffix("_max")],
                     axis=1).reset_index()


def style_axes(ax, xlabel, ylabel, title):
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title(title, fontsize=10)
    ax.grid(True, color="#e6e6e3", linewidth=0.6)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)


def plot_lines(summary, value, ylabel, title, path, logy=False):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    colors = {3.0: "#eb6834", 6.0: "#1baf7a"}
    styles = {0: ("-", "o"), 3: ("--", "s")}
    fig, ax = plt.subplots(figsize=(6.4, 4.0), dpi=150)
    for hys, ttt in itertools.product(HYS, TTT):
        s = summary[(summary.hys_db == hys) & (summary.ttt_steps == ttt)].sort_values("offset_db")
        ls, mk = styles[ttt]
        ax.plot(s.offset_db, s[f"{value}_mean"], ls, marker=mk, markersize=4, linewidth=1.6, color=colors[hys],
                label=f"Hys {hys:g} dB, TTT {ttt * STEP_S * 1000:.0f} ms")
        ax.fill_between(s.offset_db, s[f"{value}_min"], s[f"{value}_max"], color=colors[hys], alpha=0.10, linewidth=0)
    style_axes(ax, "CIO offset (dB)", ylabel, title)
    ax.set_xticks(OFFSETS)
    if logy:
        ax.set_yscale("symlog", linthresh=10)
        ax.set_ylim(bottom=0)
    ax.legend(fontsize=7, frameon=False, ncol=2)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def plot_types(summary, prefix, suffix, title, path, hys=3.0, ttt=0):
    """Failures of each type per run against the CIO offset, for one hysteresis / TTT setting."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    colors = {"too_late": "#2a78d6", "too_early": "#eb6834", "wrong_cell": "#8a63d2"}
    s = summary[(summary.hys_db == hys) & (summary.ttt_steps == ttt)].sort_values("offset_db")
    fig, ax = plt.subplots(figsize=(6.4, 4.0), dpi=150)
    for t in FAIL:
        col = f"{prefix}{t}{suffix}"
        ax.plot(s.offset_db, s[f"{col}_mean"], "-", marker="o", markersize=4, linewidth=1.6, color=colors[t],
                label=t.replace("_", "-"))
        ax.fill_between(s.offset_db, s[f"{col}_min"], s[f"{col}_max"], color=colors[t], alpha=0.10, linewidth=0)
    style_axes(ax, "CIO offset (dB)", "Failures per run", title)
    ax.set_xticks(OFFSETS)
    ax.legend(fontsize=8, frameon=False)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def plot_tradeoff(summary, path):
    """Too-late failures against ping-pongs per run as the common CIO moves, one panel per Hys / TTT setting."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 4, figsize=(13.0, 3.6), dpi=150, sharey=True)
    for ax, (hys, ttt) in zip(axes, itertools.product(HYS, TTT)):
        s = summary[(summary.hys_db == hys) & (summary.ttt_steps == ttt)].sort_values("offset_db")
        ax.plot(s.offset_db, s["too_late_mean"], "-o", markersize=3.5, linewidth=1.6, color="#2a78d6", label="too-late")
        ax.plot(s.offset_db, s["ping_pongs_mean"], "-s", markersize=3.5, linewidth=1.6, color="#eb6834", label="ping-pong")
        style_axes(ax, "CIO offset (dB)", "Per run (mean of 10 seeds)" if ax is axes[0] else "",
                   f"Hys {hys:g} dB, TTT {ttt * STEP_S * 1000:.0f} ms")
        ax.set_yscale("symlog", linthresh=10)
        ax.set_xticks(OFFSETS[::2])
    axes[0].legend(fontsize=8, frameon=False)
    fig.suptitle("Same CIO on all pairs: a low CIO gives too-late failures, a high CIO gives ping-pongs", fontsize=10)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    if "--plots-only" in sys.argv:
        df = pd.read_csv(OUT / "runs.csv")
        sens = pd.read_csv(OUT / "threshold_sensitivity_runs.csv")
        i, j = df.loc[df["mode"] == "pair", "pair"].iloc[0].split("->")
        pair = (int(i), int(j))
    else:
        with Pool() as pool:
            pair, counts = busiest_pair(pool)
            print(f"Busiest pair with zero CIO, Hys 3 dB, TTT 0 (seeds {SEEDS[0]}-{SEEDS[-1]}): {pair[0]}->{pair[1]} "
                  f"with {counts[pair]} handovers; reverse {counts[pair[::-1]]}", flush=True)
            jobs = [("all", None, o, h, t, s) for o, h, t, s in itertools.product(OFFSETS, HYS, TTT, SEEDS)]
            jobs += [("pair", pair, o, h, t, s) for o, h, t, s in itertools.product(OFFSETS, HYS, TTT, SEEDS)]
            df = pd.DataFrame(pool.map(run_main, jobs, chunksize=4))
            df.to_csv(OUT / "runs.csv", index=False)
            print("main grid done", flush=True)
            sjobs = list(itertools.product(SENS_OFFSETS, SENS_QOUT, SENS_RLF_STEPS, SEEDS))
            sens = pd.DataFrame([r for rows in pool.map(run_sensitivity, sjobs, chunksize=4) for r in rows])
            sens.to_csv(OUT / "threshold_sensitivity_runs.csv", index=False)
    keys = ["offset_db", "hys_db", "ttt_steps"]
    cols = ["handovers", "ping_pongs", "rlfs", "mobility_failures", "failure_rate", "outage_share",
            "mean_serving_sinr_db", "coverage"] + FAIL
    all_sum = summarize(df[df["mode"] == "all"], keys, cols)
    pair_cols = cols + ["handovers_on_pair", "handovers_on_reverse"] + [f"{t}_on_pair" for t in FAIL] + [f"{t}_on_reverse" for t in FAIL]
    pair_sum = summarize(df[df["mode"] == "pair"], keys, pair_cols)
    all_sum.to_csv(OUT / "all_pairs.csv", index=False)
    pair_sum.to_csv(OUT / "single_pair.csv", index=False)
    sens_sum = sens.groupby(["offset_db", "q_out_db", "rlf_steps", "window_steps"])[
        ["handovers", "rlfs"] + list(FAILURE_TYPES)].mean().reset_index()
    sens_sum.to_csv(OUT / "threshold_sensitivity.csv", index=False)

    p = f"{pair[0]}->{pair[1]}"
    plot_lines(all_sum, "handovers", "Handovers per run", "Same CIO on all pairs: handovers (mean, min-max over 10 seeds)",
               OUT / "all_handovers.png", logy=True)
    plot_lines(all_sum, "failure_rate", "Mobility failures per handover attempt",
               "Same CIO on all pairs: failure rate", OUT / "all_failure_rate.png")
    plot_tradeoff(all_sum, OUT / "all_tradeoff.png")
    plot_lines(all_sum, "ping_pongs", "Ping-pongs per run", "Same CIO on all pairs: ping-pongs", OUT / "all_pingpongs.png", logy=True)
    for hys, ttt in itertools.product(HYS, TTT):
        tag = f"hys{hys:g}_ttt{ttt}"
        plot_types(all_sum, "", "", f"Same CIO on all pairs: failures by type (Hys {hys:g} dB, TTT {ttt * STEP_S * 1000:.0f} ms)",
                   OUT / f"all_failure_types_{tag}.png", hys, ttt)
        plot_types(pair_sum, "", "_on_pair", f"CIO on {p} only: failures on {p} (Hys {hys:g} dB, TTT {ttt * STEP_S * 1000:.0f} ms)",
                   OUT / f"pair_failure_types_{tag}.png", hys, ttt)
    plot_lines(pair_sum, "handovers_on_pair", f"Handovers {p} per run", f"CIO on {p} only: handovers on that pair",
               OUT / "pair_handovers.png")
    plot_lines(pair_sum, "handovers_on_reverse", f"Handovers {pair[1]}->{pair[0]} per run",
               f"CIO on {p} only: handovers in the reverse direction", OUT / "pair_reverse.png")
    pd.set_option("display.width", 250)
    print(all_sum[keys + [c + "_mean" for c in cols]].round(3).to_string(index=False))
    print(pair_sum[keys + [c + "_mean" for c in ["handovers_on_pair", "handovers_on_reverse"]
                           + [f"{t}_on_pair" for t in FAIL] + [f"{t}_on_reverse" for t in FAIL]]].round(2).to_string(index=False))
    print(sens_sum.round(2).to_string(index=False))


if __name__ == "__main__":
    main()
