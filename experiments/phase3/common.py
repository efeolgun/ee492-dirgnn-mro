"""Shared settings and the run harness of Phase 3 (revised plan of the 17.11.2026 review).

Model: "phase3" in experiments/failure_model.py, i.e. TR 36.839 radio link and
handover failures with EPA/EVA fast fading, A3 on RSRP, L3 filter k = 4, 200 ms
steps, 20% of the users in cars at 30 km/h and 80% walking at 3 km/h, with the
two label fixes (state-3 check on the 200 ms filtered target SINR, too-early
window 3 s). 400 steps = 80 s per run.

Networks and traffic. A network is a shadowing map (`network_seed`); the sites,
powers and band are fixed by the layout. Traffic is everything else (users,
their waypoints, who drives, fast fading) and comes from the traffic seed. Each
network has its own traffic seeds, so no two networks share traffic:
    training traffic  net * 100 + 0 ... 19
    test traffic      net * 100 + 50 ... 59
    observations      net * 100 + 80 ... 99 (the short observations of Phase 3's estimators)
Network seeds: 100-109 are the test networks (headroom test, offline test, closed
loop), 200-239 the training networks of the estimators, 300-309 the medium
(7-cell) layout for the transfer test. [My choice; the shadowing seeds of the
earlier results were 42-61, so these do not overlap with them.]

Score. A problem is a too-late, too-early or wrong-cell failure, a ping-pong
(counted 1), or a handover failure that re-established on its own target. The
problem rate is problems per user-minute (user-minutes = active user-steps x
0.2 s / 60). With the same traffic, user-minutes do not depend on the CIO or
the hysteresis, so within one traffic set this ranks settings exactly as
problems per run does; it makes the 13-cell and 7-cell layouts comparable.
Every failure type is also reported on its own.

Runs are cached on disk (`experiments/results/phase3/cache/`, not in git): a run
is fixed by the layout, network, traffic, Hys, TTT and the CIO matrix, so the
steps of the plan can share runs.
"""
import ast
import dataclasses
import hashlib
import json
import os
import pathlib
import pickle
import sys
import warnings
import multiprocessing

import numpy as np
from scipy import stats

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments"))

from failure_model import MODELS  # noqa: E402
from mro.cio_update import COUNTS, edge_counts  # noqa: E402
from mro.labels import classify_rlf  # noqa: E402
from mro.qoffset import round_cio_matrix  # noqa: E402
from mro.simulator import SIM_VERSION, simulate  # noqa: E402

CHANNEL, RLF, EXECUTION, PING_PONG_STEPS = MODELS["phase3"]
LARGE, MEDIUM = "mobile-large-central-v0", "mobile-medium-central-v0"
CELLS = {LARGE: 13, MEDIUM: 7}
BASE_STEPS = 400
STEPS = BASE_STEPS  # times the model's layout_scale: a larger layout keeps the same border crossings per user
STEP_S = CHANNEL.step_s
TEST_NETS = list(range(100, 110))
TRAIN_NETS = list(range(200, 240))
MEDIUM_NETS = list(range(300, 310))
CACHE = ROOT / "experiments" / "results" / "phase3" / "cache"


def source_digest(text, function=None):
    """Digest of Python source without its docstrings and comments (of one top-level function if named): it changes
    with the code's logic, not with its wording or layout."""
    tree = ast.parse(text)
    if function is not None:
        tree = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == function)
    for node in ast.walk(tree):
        body = getattr(node, "body", None)
        if (isinstance(body, list) and body and isinstance(body[0], ast.Expr)
                and isinstance(body[0].value, ast.Constant) and isinstance(body[0].value.value, str)):
            node.body = body[1:] or [ast.Pass()]
    return hashlib.sha1(ast.dump(tree).encode()).hexdigest()


def code_digest():
    """The simulator's code (every module of mro/) and the record this harness keeps of a run, as one short digest
    [added 07.12.2026, review F3: a logic fix that changes no default left the cache tag unchanged]."""
    h = hashlib.sha1()
    for f in sorted((ROOT / "mro").rglob("*.py")):
        h.update(f"{f.relative_to(ROOT)}:{source_digest(f.read_text())}".encode())
    h.update(source_digest(pathlib.Path(__file__).read_text(), "record").encode())
    return h.hexdigest()[:10]


# The cache tag holds the record version, the simulator's behaviour version (mro.simulator.SIM_VERSION) and the code
# digest, so runs of other simulator code are never reused.
CODE = code_digest()
CACHE_TAG = f"phase3-v1-sim{SIM_VERSION}-{CODE}"
EXTRA = None  # optional function of a simulation result; its dict is added to every record
LABEL_WINDOW = None  # too-early / wrong-cell window (steps) of the counts `runs` returns; None: the model's own
T_975 = {4: 2.776, 7: 2.365, 9: 2.262, 19: 2.093, 29: 2.045, 99: 1.984}  # Student t 97.5% quantiles (standard table)


def configure(model, cache, cache_tag, extra=None, label_window_steps=None):
    """Use another model of experiments/failure_model.py, with its own cache; call before the first run
    (the worker processes copy these settings when they start). `label_window_steps` relabels the counts of every
    record with that too-early / wrong-cell window (the runs and their cache are the model's: the window only
    labels the failures, `relabel`)."""
    global CHANNEL, RLF, EXECUTION, PING_PONG_STEPS, STEP_S, STEPS, CACHE, CACHE_TAG, EXTRA, LABEL_WINDOW
    assert _POOL is None, "configure before the first run"
    CHANNEL, RLF, EXECUTION, PING_PONG_STEPS = MODELS[model]
    STEP_S = CHANNEL.step_s
    STEPS = int(round(BASE_STEPS * CHANNEL.layout_scale))
    CACHE, CACHE_TAG, EXTRA = pathlib.Path(cache), f"{cache_tag}-sim{SIM_VERSION}-{CODE}", extra
    LABEL_WINDOW = None if label_window_steps in (None, RLF.window_steps) else int(label_window_steps)
    window = RLF.window_steps if LABEL_WINDOW is None else LABEL_WINDOW
    if RLF.q_in_db is not None and window <= RLF.rlf_steps:
        # an RLF is declared T310 after the SINR first falls below Qout, and a T310 start on the handover step itself
        # is a state-3 handover failure, so with this window no RLF after a successful handover is too-early
        warnings.warn(f"{model}: too-early window {window} steps <= T310 {RLF.rlf_steps} steps; only handover "
                      "failures can be too-early or wrong-cell (TS 36.300 22.4.2.2 needs a window beyond T310)")
    check_fingerprint(CACHE, CACHE_TAG, MODELS[model])


RESULTS = ROOT / "experiments" / "results" / "phase3"  # output folder of the Phase 3 scripts (baseline, headroom, ...)


def add_model_argument(parser):
    parser.add_argument("--model", default="phase3", choices=["phase3", "phase3_v2"],
                        help="phase3: the model of the 17.11.2026 results; phase3_v2: the same under the definitions "
                             "of 07.12.2026 (run register R83), with its own cache and results under results/phase3_v2")


def use_model(model):
    """Point the Phase 3 scripts at `model` (call after parsing, before the first run): its own cache and output
    folder; "phase3" keeps the defaults, so its commands and files are unchanged."""
    global RESULTS
    if model != "phase3":
        RESULTS = ROOT / "experiments" / "results" / model
        configure(model, RESULTS / "cache", "phase3-v1")


def fingerprint(definition):
    """The settings of a model that differ from the defaults (so a new option, off by default, keeps old caches), and
    the simulator's behaviour version, which changes when a default does."""
    out = [f"sim{SIM_VERSION}"]
    for part in definition:
        if dataclasses.is_dataclass(part):
            out.append({f.name: repr(getattr(part, f.name)) for f in dataclasses.fields(part)
                        if getattr(part, f.name) != f.default})
        else:
            out.append(repr(part))
    return json.dumps(out, sort_keys=True)


def check_fingerprint(cache, tag, definition):
    """The runs of a cache tag belong to one model definition: write its fingerprint on first use, refuse a changed
    definition [added 07.12.2026, setup audit F3: the cache key holds the model's name, not its settings]."""
    path, want = cache / f"fingerprint_{tag}.json", fingerprint(definition)
    if path.exists():
        if path.read_text() != want:
            raise RuntimeError(f"{cache} was written for another definition of this model: bump its cache version "
                               f"(experiments/dirgnn/data.py CACHE_VERSIONS) or remove the cache")
        return
    cache.mkdir(parents=True, exist_ok=True)
    path.write_text(want)


def train_traffic(net, k=20):
    return [net * 100 + i for i in range(k)]


def test_traffic(net, k=10):
    return [net * 100 + 50 + i for i in range(k)]


def obs_traffic(net, k=20):
    return [net * 100 + 80 + i for i in range(k)]


def _key(env, net, traffic, hys, ttt, cio, steps=None):
    """Cache key of a job; a run of another length than STEPS (`steps`, R112) has the length in its key."""
    cio = round_cio_matrix(np.asarray(cio, dtype=float))
    length = "" if steps is None else f"steps{int(steps)}|"
    h = hashlib.sha1(f"{CACHE_TAG}|{env}|{net}|{traffic}|{float(hys):.2f}|{int(ttt)}|{length}".encode() + cio.tobytes())
    return h.hexdigest()


def record(env, net, traffic, hys, ttt, cio, res):
    """What Phase 3 keeps of a run: per-edge counts and features, per-run totals, the failures for relabelling."""
    n = CELLS[env]
    counts = edge_counts(n, res.events, res.failures, PING_PONG_STEPS)
    vehicle = {u["ue_id"]: u["vehicle"] for u in res.user_steps}
    last_step = {}
    load = np.zeros(n)
    for u in res.user_steps:
        last_step[u["ue_id"]] = u["step"]
        load[u["serving_bs"]] += 1
    # Per-edge features a network can observe: handovers of fast users (mobility state estimation,
    # TS 36.331 5.5.6.1, counts handovers per user) and the time of stay in the target after a handover
    # (UE History Information, TS 36.423); the stay ends at the next handover, an RLF or the user's departure.
    vehicle_ho = np.zeros((n, n))
    stay_steps = np.zeros((n, n))
    ho_steps, rlf_steps = {}, {}
    for e in res.events:
        ho_steps.setdefault(e["ue_id"], []).append(e["step"])
    for f in res.failures:
        rlf_steps.setdefault(f["ue_id"], []).append(f["step"])
    for e in res.events:
        # a failure on the step of the handover itself (state 3) ends the stay at once
        later = [s for s in ho_steps[e["ue_id"]] if s > e["step"]] + \
                [s for s in rlf_steps.get(e["ue_id"], []) if s >= e["step"]]
        end = min(later) if later else last_step[e["ue_id"]] + 1
        stay_steps[e["from_bs"], e["to_bs"]] += end - e["step"]
        vehicle_ho[e["from_bs"], e["to_bs"]] += vehicle[e["ue_id"]]
    failures = np.array([(f["step"], f["failed_bs"], f["reestablished_bs"],
                          -1 if f["last_ho_step"] is None else f["last_ho_step"],
                          -1 if f["last_ho_from"] is None else f["last_ho_from"],
                          -1 if f["last_ho_to"] is None else f["last_ho_to"],
                          int(f.get("during_handover", False))) for f in res.failures
                         if f["type"] != "rejection"], dtype=np.int32).reshape(-1, 7)
    rec = {
        "env": env, "net": net, "traffic": traffic, "hys": float(hys), "ttt": int(ttt),
        "cio": round_cio_matrix(np.asarray(cio, dtype=float)),
        "counts": {k: v.astype(np.int16) for k, v in counts.items()},
        "vehicle_ho": vehicle_ho.astype(np.int16), "stay_steps": stay_steps.astype(np.int32),
        "load_user_steps": load.astype(np.int32),
        "user_minutes": len(res.user_steps) * STEP_S / 60.0,
        "hof_state2": sum(h["state"] == 2 for h in res.handover_failures),
        "hof_state3": sum(h["state"] == 3 for h in res.handover_failures),
        "hof_on_target": sum(f["type"] == "coverage" and f.get("during_handover", False) for f in res.failures),
        "coverage_rlf": sum(f["type"] == "coverage" and not f.get("during_handover", False) for f in res.failures),
        "vehicle_users": sum(vehicle.values()), "users": len(vehicle), "rejections": len(res.rejections),
        "cell_load": np.mean(res.cell_load, axis=0) if res.cell_load else None,
        "rejection_rlf": sum(f["type"] == "rejection" for f in res.failures),
        "failures": failures,
    }
    if EXTRA is not None:
        rec.update(EXTRA(res))
    return rec


def _run(job):
    env, net, traffic, hys, ttt, cio = job[:6]
    steps = job[6] if len(job) > 6 else None
    path = CACHE / f"{_key(*job)}.pkl"
    if path.exists():
        with open(path, "rb") as fh:
            return pickle.load(fh)
    res = simulate(env, traffic, STEPS if steps is None else steps, cio_db=np.asarray(cio, dtype=float), hys_db=hys, ttt_steps=ttt,
                   channel=CHANNEL, rlf=RLF, execution=EXECUTION, network_seed=net)
    rec = record(env, net, traffic, hys, ttt, cio, res)
    tmp = path.with_suffix(f".{os.getpid()}.tmp")
    with open(tmp, "wb") as fh:
        pickle.dump(rec, fh)
    os.replace(tmp, path)
    return rec


_POOL = None


def worker_pool():
    """The worker processes. They must inherit configure()'s settings, which only the fork start method copies; a
    spawn worker re-imports this module with its defaults (backlog B39, macOS default). So fork is required:
    MRO_POOL_START=fork on macOS (Linux forks by default)."""
    method = os.environ.get("MRO_POOL_START") or multiprocessing.get_start_method()
    if method != "fork":
        raise RuntimeError(f"start method {method!r}: workers would lose configure() (B39); set MRO_POOL_START=fork")
    return multiprocessing.get_context("fork").Pool(os.cpu_count())


def runs(jobs):
    """Records of the jobs (env, net, traffic, hys, ttt, cio), from the cache or simulated in parallel."""
    global _POOL
    CACHE.mkdir(parents=True, exist_ok=True)
    jobs = [(env, int(net), int(t), float(h), int(tt), np.asarray(c, dtype=float).tolist())
            + ((int(rest[0]),) if rest and rest[0] is not None else ())
            for env, net, t, h, tt, c, *rest in jobs]
    missing = [j for j in jobs if not (CACHE / f"{_key(*j)}.pkl").exists()]
    if missing:
        if _POOL is None:
            _POOL = worker_pool()
        _POOL.map(_run, missing, chunksize=1)
    recs = [_run(j) for j in jobs]
    if LABEL_WINDOW is not None:
        recs = [dict(r, counts={k: v.astype(np.int16) for k, v in relabel(r, LABEL_WINDOW).items()}) for r in recs]
    return recs


def relabel(rec, window_steps):
    """The record's edge counts with another too-early / wrong-cell window (the simulation does not change)."""
    n = CELLS[rec["env"]]
    counts = {k: v.astype(int).copy() for k, v in rec["counts"].items()}
    for name in ("too_late", "too_early", "wrong_cell", "wrong_cell_reest"):
        counts[name][:] = 0
    for step, failed, reest, ho_step, src, tgt, _ in rec["failures"]:
        last = None if ho_step < 0 else (int(ho_step), int(src), int(tgt))
        kind, edge = classify_rlf(int(step), int(failed), int(reest), last, window_steps)
        if kind in ("too_late", "too_early", "wrong_cell"):
            counts[kind][edge] += 1
        if kind == "wrong_cell":
            counts["wrong_cell_reest"][edge[0], int(reest)] += 1
    assert all(counts[k].shape == (n, n) for k in COUNTS)
    return counts


def pooled(recs, window_steps=None):
    """Edge counts summed over runs (optionally relabelled with another window)."""
    out = None
    for r in recs:
        c = r["counts"] if window_steps is None else relabel(r, window_steps)
        out = {k: v.astype(int) for k, v in c.items()} if out is None else {k: out[k] + c[k] for k in COUNTS}
    return out


def totals(rec, counts=None, pp_weight=1.0):
    """Per-run totals: each failure type, handovers, useful handovers, problems and the problem rate."""
    c = rec["counts"] if counts is None else counts
    t = {k: int(v.sum()) for k, v in c.items() if k != "wrong_cell_reest"}
    t.update({k: rec[k] for k in ("hof_state2", "hof_state3", "hof_on_target", "coverage_rlf", "user_minutes")})
    t["useful_handovers"] = t["handovers"] - 2 * t["ping_pong"]
    t["problems"] = t["too_late"] + t["too_early"] + t["wrong_cell"] + pp_weight * t["ping_pong"] + t["hof_on_target"]
    t["problem_rate"] = t["problems"] / rec["user_minutes"]
    return t


def problem_rate(recs, pp_weight=1.0):
    """Pooled problem rate of a set of runs: problems per user-minute."""
    tt = [totals(r, pp_weight=pp_weight) for r in recs]
    return sum(t["problems"] for t in tt) / sum(t["user_minutes"] for t in tt)


def useful_handovers(recs):
    return sum(totals(r)["useful_handovers"] for r in recs) / len(recs)


def per_run_rates(recs, pp_weight=1.0):
    return np.array([totals(r, pp_weight=pp_weight)["problem_rate"] for r in recs])


def mean_ci(d):
    """Mean and t-based 95% confidence interval of paired differences (the table's quantile where it has one)."""
    d = np.asarray(d, dtype=float)
    t = T_975.get(len(d) - 1) or float(stats.t.ppf(0.975, len(d) - 1))
    half = t * d.std(ddof=1) / np.sqrt(len(d)) if d.std() > 0 else 0.0
    return float(d.mean()), float(d.mean() - half), float(d.mean() + half)


def jobs_for(env, net, traffic_seeds, hys, ttt, cio, steps=None):
    """Jobs of one setting; `steps` (R112): runs of that many steps instead of STEPS (None: unchanged jobs)."""
    return [(env, net, t, hys, ttt, cio) + (() if steps is None else (steps,)) for t in traffic_seeds]
