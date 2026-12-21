"""Both-sides sensitivity of the definitions that decide whether a failure type can be observed (run register R81).

Descriptive only: flat offsets, no Dir-GNN. Each arm changes one definition of a model against its default (the
adopted side, docs/parameter_registry.json "observability"); every run is also relabelled with several too-early
windows and ping-pong windows, which only change labels. Reported per Hys_eff and per run: handovers, too-late,
too-early and wrong-cell (split into the RLF path and state-3 handover failures), ping-pongs, state-2 and state-3
handover failures and radio link failures.

Usage (repo root):
    python experiments/definitions_sensitivity.py --model dirgnn_umi_meas --arm A_base --out out.json
    python experiments/definitions_sensitivity.py --list
"""
import argparse
import dataclasses
import json
import pathlib
import sys
from multiprocessing import Pool

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "experiments")]
import mro.simulator as S  # noqa: E402
from failure_model import MODELS  # noqa: E402
from mro.fading import TUX, window_n_eff  # noqa: E402
from mro.labels import classify_rlf  # noqa: E402

ENV = "mobile-large-central-v0"
RUN_S = 80.0                  # 400 steps of 200 ms, the Dir-GNN run length (common.BASE_STEPS)
HYS_DB = 3.0
H_EFF = (0, 1, 2, 3)          # Hys_eff = Hys - CIO, flat offsets
NETWORKS = range(100, 105)    # test networks; traffic seeds network * 100 + 50 + i (test traffic)
TRAFFIC = 10
TRAFFIC_TDL = 5               # fast fading runs are ~5x slower
WINDOWS_S = (1, 2, 3, 5)      # too-early / wrong-cell windows, relabelled
PING_PONG_S = (1, 2, 3)       # ping-pong windows, relabelled
FILTER_K_100MS = 7            # TS 36.331 5.5.3.2: k = 4 at 200 ms keeps its time constant at 100 ms with
                              # a = 1 - (1 - 2^(-4/4))^(1/2) = 0.293; k = 7 gives 2^(-7/4) = 0.297


def arms(model):
    """Arm name -> (channel, rlf, execution) for one model; "A_base" is the adopted side of every definition."""
    ch, rlf, ex, _ = MODELS[model]
    r = dataclasses.replace
    step_100ms = (r(ch, step_s=0.1, filter_k=FILTER_K_100MS), r(rlf, rlf_steps=2 * rlf.rlf_steps,
                                                                 window_steps=2 * rlf.window_steps))
    return {
        "A_base": (ch, rlf, ex),
        "B_old_order": (ch, rlf, r(ex, t310_triggered_counts=False)),
        "C_window_fading": (r(ch, window_fading_n_eff=window_n_eff(3 / 3.6, TUX, 1)), rlf, ex),
        "D_tdl": (r(ch, fast_fading=True), rlf, ex),
        "E_tdl_state3_1": (r(ch, fast_fading=True), rlf, r(ex, state3_samples=1)),
        "F_t310_0.4s": (ch, r(rlf, rlf_steps=2), ex),
        "G_t310_2s": (ch, r(rlf, rlf_steps=10), ex),
        "H_qout_-6": (ch, r(rlf, q_out_db=-6.0, q_in_db=-4.0), ex),
        "I_qout_-10": (ch, r(rlf, q_out_db=-10.0, q_in_db=-8.0), ex),
        "J_step_0.1s": (*step_100ms, ex),
        "K_step_0.1s_old_order": (*step_100ms, r(ex, t310_triggered_counts=False)),
    }


ARMS = tuple(arms("dirgnn"))


def ping_pongs(events, max_steps):
    """Returns to the previous cell within `max_steps` steps of the handover into the current one."""
    last, n = {}, 0
    for e in sorted(events, key=lambda e: (e["ue_id"], e["step"])):
        p = last.get(e["ue_id"])
        n += int(p is not None and p["from_bs"] == e["to_bs"] and p["to_bs"] == e["from_bs"]
                 and e["step"] - p["step"] <= max_steps)
        last[e["ue_id"]] = e
    return n


def one_run(job):
    (channel, rlf, execution), network, traffic, h_eff = job
    step_s = channel.step_s
    r = S.simulate(ENV, traffic, round(RUN_S / step_s), cio_db=np.full((13, 13), HYS_DB - h_eff),
                   hys_db=HYS_DB, channel=channel, rlf=rlf, execution=execution, network_seed=network)
    out = {"h": h_eff, "handovers": len(r.events), "rlf_total": len(r.failures),
           "hof_state2": sum(x["state"] == 2 for x in r.handover_failures),
           "hof_state3": sum(x["state"] == 3 for x in r.handover_failures)}
    for w in WINDOWS_S:
        counts = dict.fromkeys(("too_late", "too_early_rlf", "too_early_state3", "wrong_cell_rlf",
                                "wrong_cell_state3", "coverage"), 0)
        for f in r.failures:
            last = None if f["last_ho_step"] is None else (f["last_ho_step"], f["last_ho_from"], f["last_ho_to"])
            kind, _ = classify_rlf(f["step"], f["failed_bs"], f["reestablished_bs"], last, round(w / step_s))
            if kind in ("too_early", "wrong_cell"):
                kind += "_state3" if f.get("during_handover") else "_rlf"
            counts[kind] = counts.get(kind, 0) + 1
        out.update({f"w{w}s_{k}": v for k, v in counts.items()})
    for p in PING_PONG_S:
        out[f"pp{p}s"] = ping_pongs(r.events, round(p / step_s) - 1)
    return out


def run(model, arm, workers=4):
    definition = arms(model)[arm]
    traffic = TRAFFIC_TDL if definition[0].fast_fading else TRAFFIC
    jobs = [(definition, n, n * 100 + 50 + i, h) for h in H_EFF for n in NETWORKS for i in range(traffic)]
    with Pool(workers) as pool:
        rows = pool.map(one_run, jobs, chunksize=2)
    keys = [k for k in rows[0] if k != "h"]
    return {"model": model, "arm": arm, "channel": repr(definition[0]), "rlf": repr(definition[1]),
            "execution": repr(definition[2]), "step_s": definition[0].step_s,
            "runs_per_h": len(jobs) // len(H_EFF),
            "per_h": {h: {k: float(np.mean([x[k] for x in rows if x["h"] == h])) for k in keys} for h in H_EFF}}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--model", default="dirgnn_umi_meas")
    ap.add_argument("--arm", choices=ARMS)
    ap.add_argument("--out")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--list", action="store_true", help="print the arms and exit")
    a = ap.parse_args()
    if a.list or not a.arm:
        print("\n".join(ARMS))
        return
    res = run(a.model, a.arm, a.workers)
    text = json.dumps(res, indent=1)
    if a.out:
        pathlib.Path(a.out).write_text(text)
    else:
        print(text)


if __name__ == "__main__":
    main()
