"""Fig. 3 (v3): the direction map of plot_fig1.py redrawn at IEEE column width (same data, same categories, fewer
labels). Data: the development records
Usage: /tmp/mpl/bin/python -I plot_fig_map_col.py MAP_OUT_DIR OUT_STEM"""
import json
import pathlib
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7})
rows = json.loads((pathlib.Path(sys.argv[1]) / "direction_map.json").read_text())["rows"]
STYLE = {  # same colours, markers and names as plot_fig1.py
    "ROOM": ("#257de0", "o", "ROOM: directed room"),
    "STRUCTURE WITHOUT USABLE ROOM": ("#00b894", "D", "structure, no usable room"),
    "FLOOR": ("#f47230", "^", "FLOOR: almost no problems"),
    "NO DIRECTION": ("#9a9a9a", "o", "no directed room shown"),
}
LABEL = {"dirgnn_pc": ("pc (+6 dB, Hata)", (10, 7)), "dirgnn_pc_load70": ("pc_load70", (4, -8)),
         "dirgnn_umi_meas_pc6": ("pc6 (+6 dB, UMi)", (-47, 5)), "dirgnn_umi_meas_pa3m3": ("pa3m3", (-8, 6)),
         "dirgnn_umi_meas_pa3": ("pa3", (-14, -7)), "dirgnn_pc3": ("pc3 (+3 dB)", (4, 2)),
         "dirgnn_umi_meas": ("umi_meas", (-24, 26)), "dirgnn_flow": ("flow", (-8, 5))}
ARROW = {"dirgnn_umi_meas"}  # label moved off the crowded cluster; a thin line points to its marker
fig, ax = plt.subplots(figsize=(3.5, 2.35))
sub = [r for r in rows if r["X1"] is not None]
room = [r for r in sub if r["category"] == "ROOM"]
xm, ym = min(r["X1"] for r in room), min(r["Y1"] for r in room)
ax.fill_between([xm, 1.0], ym, 200, color="#257de0", alpha=0.08, lw=0, zorder=0)
ax.plot([xm, xm, 1.0], [200, ym, ym], color="#257de0", lw=0.7, ls="--", zorder=1)
for cat in ("NO DIRECTION", "FLOOR", "STRUCTURE WITHOUT USABLE ROOM", "ROOM"):
    c, m, _ = STYLE[cat]
    s = [r for r in sub if r["category"] == cat]
    for r in s:
        ax.plot(r["X1_ci_pairs"], [r["Y1"]] * 2, color=c, lw=0.6, alpha=0.5, zorder=2)
    ax.scatter([r["X1"] for r in s], [r["Y1"] for r in s], s=22 if cat != "NO DIRECTION" else 13, marker=m,
               color=c, edgecolors="white", linewidths=0.7, zorder=3)
for r in sub:
    if r["model"] in LABEL:
        name, off = LABEL[r["model"]]
        arrow = dict(arrowstyle="-", color="#555555", lw=0.5, shrinkA=0, shrinkB=2) if r["model"] in ARROW else None
        ax.annotate(name, (r["X1"], r["Y1"]), xytext=off, textcoords="offset points", fontsize=5.8, color="#333333",
                    zorder=4, arrowprops=arrow)
ax.set_yscale("symlog", linthresh=1.0)
ax.set_ylim(0, 120)
ax.set_xlim(-0.15, 0.9)
ax.set_xlabel("one-wayness of too-late failures per cell pair\n(0 = fair coin, 1 = fully one-way; bars: approx. 95 % interval)",
              fontsize=6.3)
ax.set_ylabel("problems per run left by best flat\n(symmetric log scale)", fontsize=6.3)
ax.tick_params(labelsize=6.8)
ax.grid(color="#ececec", lw=0.5, zorder=0)
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
handles = [plt.Line2D([], [], marker=m, ls="", color=c, markeredgecolor="white", markersize=5, label=n)
           for c, m, n in STYLE.values()]
fig.legend(handles=handles, loc="lower center", ncol=2, frameon=False, fontsize=5.9, bbox_to_anchor=(0.55, -0.01),
           handletextpad=0.2, columnspacing=1.0)
fig.tight_layout(rect=(0, 0.1, 1, 1), pad=0.3)
fig.savefig(sys.argv[2] + ".pdf")
fig.savefig(sys.argv[2] + ".png", dpi=250)
