"""Room map of the scenario family (report figure): where does a directed per-edge correction have room?

Run from the repository root:  uv run python experiments/dirgnn/room_map.py [--extra DIR ...] [--out PATH]
Per model with screen.json and asymmetry.json in experiments/results/MODEL/ (plus audit pairs screen_X.json /
asymmetry_X.json in each --extra directory):
  x = share of cell pairs whose crossing-SINR direction gap exceeds 3 dB (asymmetry.py),
  y = too-late per run at the best flat setting minus the same channel's full-load reference
      (UMi family: dirgnn_umi_meas; Hata/UMa: dirgnn),
  colour = the best directed Dir-GNN loop's distance to its own flat front at the same handovers (summarize.py,
      filled marker) or, where no Dir-GNN loop ran, the directed gate minus common (hollow marker); problems per run,
      negative = the directed correction beats the flat one.
Writes the figure and a JSON table of the plotted values next to it.
"""
import argparse
import json
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
RESULTS = ROOT / "experiments" / "results"
HATA = {"dirgnn", "dirgnn_pc", "dirgnn_pc3", "dirgnn_pc_load70"}
REFERENCE = {"umi": "dirgnn_umi_meas", "hata": "dirgnn"}
DIVERGING = LinearSegmentedColormap.from_list("blue_gray_red", ["#2a64c8", "#efefef", "#c8372d"])


def best_flat(screen):
    sweep = screen["sweep"]
    return sweep[min(sweep, key=lambda h: sweep[h]["problems"])]


def point(name, screen, asym, loops):
    directed = [r for r in loops if r["run"].startswith("directed_") and "minus_own_front" in r]
    if directed:
        best = min(directed, key=lambda r: r["minus_own_front"][0])
        colour, source = best["minus_own_front"], f"dirgnn {best['features']}/{best['run']}"
    else:
        colour, source = screen["directed"]["directed_minus_common_per_run"], "gate"
    return {"model": name, "share_above_3db": asym["share_above_3db"], "too_late": best_flat(screen)["too_late"],
            "colour": colour, "source": source}


def collect(extra_dirs):
    points = []
    for folder in sorted(RESULTS.iterdir()):
        s, a = folder / "screen.json", folder / "asymmetry.json"
        if not (s.exists() and a.exists()):
            continue
        table = folder / "summary_table.json"
        loops = json.loads(table.read_text())["loops"] if table.exists() else []
        p = point(folder.name, json.loads(s.read_text()), json.loads(a.read_text()), loops)
        p["channel"] = "hata" if folder.name in HATA else "umi"
        points.append(p)
    for d in extra_dirs:
        for s in sorted(pathlib.Path(d).glob("screen_*.json")):
            a = s.with_name(s.name.replace("screen_", "asymmetry_", 1))
            if a.exists():
                p = point(s.stem.removeprefix("screen_"), json.loads(s.read_text()), json.loads(a.read_text()), [])
                p["channel"] = "umi"
                points.append(p)
    ref = {c: best_flat(json.loads((RESULTS / m / "screen.json").read_text()))["too_late"]
           for c, m in REFERENCE.items()}
    for p in points:
        p["too_late_minus_full_load"] = p["too_late"] - ref[p["channel"]]
    return points, ref


def draw(points, out):
    fig, ax = plt.subplots(figsize=(8, 5.5))
    vals = [p["colour"][0] for p in points]
    span = max(1.0, max(abs(v) for v in vals))
    norm = TwoSlopeNorm(vmin=-span, vcenter=0.0, vmax=span)
    for marker, channel in (("o", "umi"), ("s", "hata")):
        for filled in (True, False):
            sel = [p for p in points if p["channel"] == channel and (p["source"] != "gate") == filled]
            if not sel:
                continue
            c = [DIVERGING(norm(p["colour"][0])) for p in sel]
            ax.scatter([p["share_above_3db"] for p in sel], [p["too_late_minus_full_load"] for p in sel], s=70,
                       marker=marker, c=c if filled else "none", edgecolors=c if not filled else "#555555",
                       linewidths=2 if not filled else 0.8, zorder=3)
    ax.set_yscale("symlog", linthresh=1.0)
    placed = []  # label anchors in display pixels; a label near an earlier one is moved down a line
    for p in sorted(points, key=lambda p: (p["share_above_3db"], -p["too_late_minus_full_load"])):
        xy = (p["share_above_3db"], p["too_late_minus_full_load"])
        px, py = ax.transData.transform(xy)
        dy = 4
        while any(abs(px - qx) < 60 and abs(py + dy - qy) < 9 for qx, qy in placed):
            dy -= 9
        placed.append((px, py + dy))
        ax.annotate(p["model"].removeprefix("dirgnn_").removeprefix("audit_"), xy, xytext=(5, dy),
                    textcoords="offset points", fontsize=7, color="#333333")
    ax.axhline(0, color="#999999", lw=0.8, zorder=1)
    ax.set_xlabel("share of cell pairs with crossing-SINR direction gap > 3 dB")
    ax.set_ylabel("too-late/run at best flat minus full-load reference (symlog)")
    ax.grid(color="#e5e5e5", lw=0.6, zorder=0)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    sm = plt.cm.ScalarMappable(norm=norm, cmap=DIVERGING)
    fig.colorbar(sm, ax=ax, label="directed minus flat (problems/run; filled: Dir-GNN vs own front, hollow: gate)")
    handles = [plt.Line2D([], [], marker=m, ls="", color="#777777", label=l)
               for m, l in (("o", "UMi + RSRP error"), ("s", "Hata/UMa"))]
    ax.legend(handles=handles, loc="upper left", frameon=False, fontsize=8)
    ax.set_title("Where does a directed per-edge correction have room?", fontsize=11, loc="left")
    fig.tight_layout()
    fig.savefig(out, dpi=200)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--extra", nargs="*", default=[], help="directories with screen_X.json / asymmetry_X.json pairs")
    ap.add_argument("--out", default=str(RESULTS / "room_map.png"))
    args = ap.parse_args()
    points, ref = collect(args.extra)
    draw(points, args.out)
    pathlib.Path(args.out).with_suffix(".json").write_text(json.dumps({"reference_too_late": ref, "points": points},
                                                                      indent=1))
    for p in sorted(points, key=lambda p: p["colour"][0]):
        print(f"{p['model']:40s} {p['channel']:4s} x={p['share_above_3db']:.3f} y={p['too_late_minus_full_load']:+.2f} "
              f"c={p['colour'][0]:+.2f} [{p['colour'][1]:+.2f}, {p['colour'][2]:+.2f}] {p['source']}")


if __name__ == "__main__":
    main()
