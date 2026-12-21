"""Fig. 1 (v3): schematic of why direction is (not) needed. No data; a sketch of the A3 argument (L20) and the
planted P_A case (L46, L2). Usage: /tmp/mpl/bin/python -I plot_mechanism.py OUT_STEM  (writes OUT_STEM.pdf/.png)"""
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7})
INK, GREY, BLUE, RED = "#222222", "#8a8a8a", "#2a6fdb", "#c0392b"
FS = 6.3
x = np.linspace(0, 1, 200)
rsrp_a = -60 - 40 * x          # cell A at x = 0
rsrp_b = -100 + 40 * x         # cell B at x = 1

fig, axes = plt.subplots(1, 2, figsize=(3.5, 1.9), sharey=True)
for ax in axes:
    ax.plot(x, rsrp_a, color=INK, lw=1.1)
    ax.set_xlim(0, 1)
    ax.set_ylim(-110, -50)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["A", "B"])
    ax.set_yticks([])
    ax.set_ylabel("RSRP")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.text(0.02, -56, "A", color=INK, fontsize=FS)

# (a) whole power of B up by 6 dB: RSRP of B moves, the border moves, same for both directions
ax = axes[0]
ax.plot(x, rsrp_b, color=GREY, lw=0.9, ls="--")
ax.plot(x, rsrp_b + 6, color=BLUE, lw=1.1)
ax.text(0.97, -57, "B, raised", color=BLUE, fontsize=FS, ha="right")
ax.text(0.97, -76, "B, before", color=GREY, fontsize=FS, ha="right")
xb0, xb1 = 0.5, 0.5 - 6 / 80
ax.axvline(xb0, color=GREY, lw=0.7, ls=":")
ax.axvline(xb1, color=BLUE, lw=0.9)
ax.annotate("", xy=(xb1, -106), xytext=(xb0 + 0.02, -106), arrowprops=dict(arrowstyle="->", color=BLUE, lw=0.9))
ax.text(0.54, -107.5, "border\nmoves", fontsize=FS, color=BLUE, va="bottom")
ax.set_title("(a) B raises its whole power", fontsize=7, loc="left")
ax.set_xlabel("same shift both ways:\none offset per cell", fontsize=FS)

# (b) data power of B up: RSRP and border stay, UEs of A near the border see more interference
ax = axes[1]
ax.plot(x, rsrp_b, color=INK, lw=1.1)
ax.text(0.97, -57.5, "B, unchanged", color=INK, fontsize=FS, ha="right")
ax.axvline(0.5, color=INK, lw=0.9)
ax.axvspan(0.22, 0.5, color=RED, alpha=0.12, lw=0)
ax.text(0.235, -109, "interference\nfrom B", color=RED, fontsize=FS - 0.3, va="bottom")
ax.annotate("", xy=(0.66, -78.5), xytext=(0.30, -78.5), arrowprops=dict(arrowstyle="->", color=RED, lw=1.1))
ax.text(0.98, -80.5, "A to B:\nharder", color=RED, fontsize=FS, ha="right", va="center")
ax.set_title("(b) B raises data power only", fontsize=7, loc="left")
ax.set_xlabel("A to B harder, B to A unchanged:\noffsets that differ by direction", fontsize=FS)

fig.tight_layout(pad=0.3, w_pad=0.8)
fig.savefig(sys.argv[1] + ".pdf")
fig.savefig(sys.argv[1] + ".png", dpi=250)
