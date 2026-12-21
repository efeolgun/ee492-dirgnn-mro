"""Fig. 2 (v3): forest plot of front distances (problems per run vs the network's own flat front at equal handovers;
mean and 95 % t interval over networks). Data: fig_results_data.csv (every row carries the source tag of
paper_v3_traced.md). Usage: /tmp/mpl/bin/python -I plot_results.py fig_results_data.csv OUT_STEM"""
import csv
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7})
rows = list(csv.DictReader(open(sys.argv[1])))
INK, GRID = "#222222", "#e6e6e6"
COL = {"PC probe": "#2a6fdb", "umi_meas (in-standard)": "#6b6b6b"}
NETS = {"100-109": "exploration (10)", "110-129": "confirmation (20)"}  # network sets 100-109 and 110-129
HEAD = {"PC probe": "PC probe (planted +6 dB, Hata)", "umi_meas (in-standard)": "umi_meas (UMi, RSRP error)"}

fig, ax = plt.subplots(figsize=(3.5, 2.55))
y, ticks, labels, heads = 0, [], [], []
prev = None
for r in rows:
    if r["group"] != prev:
        if prev is not None:
            y -= 0.6
        heads.append((y, r["group"]))
        y -= 1
        prev = r["group"]
    m, lo, hi = float(r["mean"]), float(r["ci_low"]), float(r["ci_high"])
    c = COL[r["group"]]
    ax.plot([lo, hi], [y, y], color=c, lw=1.3, solid_capstyle="butt")
    ax.plot(m, y, "o", color=c, ms=4, mec="white", mew=0.8, zorder=3)
    ax.text(1.03, y, f"{r['mean']} [{r['ci_low']}, {r['ci_high']}]", va="center", ha="left", fontsize=5.8,
            color=INK, transform=ax.get_yaxis_transform())
    lab = r["label"] + (f", {NETS[r['networks']]}" if r["networks"] else "")
    ticks.append(y)
    labels.append(lab)
    y -= 1
for yh, g in heads:
    ax.annotate(HEAD[g], xy=(0.01, yh), xycoords=("figure fraction", "data"), fontsize=6.6, fontweight="bold",
                color=COL[g], va="center", ha="left", annotation_clip=False)
ax.axvline(0, color=INK, lw=0.8)
ax.set_yticks(ticks)
ax.set_yticklabels(labels, fontsize=6.0)
ax.set_xlim(-6.6, 2.2)
ax.set_ylim(y + 0.4, 0.6)
ax.set_xticks([-6, -4, -2, 0, 2])
ax.tick_params(axis="x", labelsize=6.2)
ax.set_xlabel("front distance (problems per run)\n" + r"$\leftarrow$ better than any flat setting", fontsize=6.4)
ax.xaxis.grid(True, color=GRID, lw=0.6)
ax.set_axisbelow(True)
ax.tick_params(axis="y", length=0)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
fig.subplots_adjust(left=0.50, right=0.74, top=0.985, bottom=0.175)
fig.savefig(sys.argv[2] + ".pdf")
fig.savefig(sys.argv[2] + ".png", dpi=250)
