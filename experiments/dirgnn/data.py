"""Networks, graphs, offset matrices W and samples of the Dir-GNN draft experiment (docs/dirgnn_draft/).

Model "dirgnn" of experiments/failure_model.py: pedestrians at 3 km/h, no fast fading, A3 on RSRP,
TR 36.839 failures, T_early 3 s (1 s until 07.12.2026, run register R79), state-2 check "has been triggered or is running"
(R80); Hys 3 dB (the A3 offset of TR 36.839 Set 2) and TTT 0. Its variants:
"dirgnn_fading*" and "dirgnn_tdl" add a fast fading, "dirgnn_power" a power plan,
"dirgnn_admission" / "dirgnn_hotspot" / "dirgnn_hotspot_admission" a cell capacity and uneven density,
"dirgnn_load50" / "dirgnn_load70" load-coupled interference, "dirgnn_umi" / "dirgnn_umi_load70" the TR 38.901 UMi
channel, "dirgnn_meas" / "dirgnn_umi_meas" TR 36.839's RSRP measurement error, "dirgnn_flow" one-way flow (a
probe), "dirgnn_cars" 20 % cars, "dirgnn_pc*" a planted direction difference (positive control; "_pc3" smaller,
"_pc_load70" load-coupled), "dirgnn_umi_meas_load70*"
partial load with seven user distributions or a power plan, "dirgnn_umi_meas_load50" / "_load90" lower / higher load
("_load90_hotspot1", "_load90_gather": with crowds), "dirgnn_umi_meas*_sinr" A3 on SINR,
"dirgnn_umi_meas_isd200" the 3GPP UMi inter-site distance, "dirgnn_umi_meas*_speeds" walkers at 2 to 4 km/h,
"dirgnn_umi_meas_fading(_2rx)" the window fading on the UMi rung,
"dirgnn_umi_meas_manhattan" street corners, "*_sitecorr" inter-site shadowing correlation,
"dirgnn_umi_meas_pa3(m3)" a per-cell P_A plan ("_pa1c".."_pa3c" at constant total power),
"*_legacy" legacy per-cell A3 offsets, "dirgnn_pc_fading" the window fading on the positive control (run register
R84), "dirgnn_umi_meas_pc6" the positive control's +6 dB on the UMi rung (R88),
"dirgnn(_umi_meas)_pa0m6" / "_pa3r3" its 6 dB contrast inside p-a (R92). The "*_s2trig" models of R80 left
with defs-v2 (4e7e18e), whose default is their state-2 check.
The scripts take --model, --graph and --features (see `setup`); train.py, loop.py and front.py also --layout.
The run harness, networks and traffic seeds are Phase 3's (experiments/phase3/common.py):
    training networks 200-231, validation 232-239, test 100-109 (on the 7-cell layout, --layout medium: test 300-309,
    Phase 3's medium networks; the training and validation numbers stay, as networks of that layout; run register R53);
    per network: training traffic net*100 + 0..19, test traffic + 50..59, observations + 80..99.

Graph (draft I.A), from the network's observation runs + 80..84 at W = 0 (--graph):
  "attempts"   the draft's: the edges with an A3 attempt;
  "crossings"  the pairs where the strongest cell (filtered RSRP, no offsets) changed from one to the other, in
               either direction: the measured neighbours, whatever the offsets [added 05.12.2026: the attempt
               graph misses ~25 % of the test too-late failures at W = 0 (independent audit)];
  "full"       every ordered pair of cells, the pairs a common offset sets.
Varied W (draft I.D, "trained on varied W"), two samplers, offsets on graph edges only (off-graph 0):
  "iid"    every edge's offset uniform on the Q-OffsetRange values -3..+3 dB [my choice: at Hys 3 dB this spans
           Hys_eff 0..6 dB, from where ping-pongs start to where too-late failures are frequent];
  "shift"  a common shift uniform on -3..+3 dB plus each edge's own -1, 0 or +1 dB, kept in -3..+3. [Added after
           the counterfactual check of 04.12.2026: "iid" never shows the model many neighbours shifted together,
           which is what a closed loop does.]
"""
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments" / "phase3"))
import common as C  # noqa: E402

from mro.dirgnn.sample import (assemble, attempts, crossing_sinr, crossings, label_matrix,  # noqa: E402
                               neighbour_edges, node_features)

LAYOUTS = {"large": C.LARGE, "medium": C.MEDIUM}  # 13 and 7 cells (Phase 3's layouts)
LAYOUT, ENV = "large", C.LARGE  # set by setup()
N = C.CELLS[ENV]
HYS_DB, TTT = 3.0, 0
W_MAX_DB = 3
TRAIN_NETS, VAL_NETS, TEST_NETS = list(range(200, 232)), list(range(232, 240)), C.TEST_NETS
RESULTS = None  # set by setup()
GRAPH = FEATURES = None
SINR_NOISE_DB = 0.0  # error of each crossing's SINR report in the rsrq feature (setup; run register R105)
OBS_STEPS = None  # steps of the observation and training runs, None: the model's (setup; run register R112)
SINR_NOISE_STREAM = 7
EXTRA_EDGE = 0  # edge features beyond the draft's (mro.dirgnn.model.DirGNN extra_edge)


def dirgnn_inputs(res):
    """What a record keeps for the samples: attempts, crossings and node features of the run."""
    count, speed = crossings(res.num_stations, res.user_steps)
    out = {"attempts": attempts(res.num_stations, res), "crossings": count, "crossing_speed": speed,
           "x": node_features(res.num_stations, res.user_steps, count, C.STEP_S)}
    if FEATURES == "rsrq":
        out["crossing_sinr"] = crossing_sinr(res.num_stations, res.user_steps)
    return out


MODELS = ("dirgnn", "dirgnn_fading", "dirgnn_fading_2rx", "dirgnn_fading_epa", "dirgnn_fading_lognormal", "dirgnn_tdl",
          "dirgnn_power", "dirgnn_admission", "dirgnn_hotspot", "dirgnn_hotspot_admission", "dirgnn_load50",
          "dirgnn_load70", "dirgnn_umi", "dirgnn_umi_load70", "dirgnn_meas", "dirgnn_umi_meas", "dirgnn_flow",
          "dirgnn_cars", "dirgnn_bounce", "dirgnn_umi_meas_bounce", "dirgnn_pc", "dirgnn_umi_meas_load70",
          "dirgnn_umi_meas_load70_hotspot", "dirgnn_umi_meas_load70_disperse", "dirgnn_umi_meas_load70_gather",
          "dirgnn_umi_meas_load70_flow50", "dirgnn_umi_meas_isd200", "dirgnn_umi_meas_speeds",
          "dirgnn_umi_meas_load70_speeds", "dirgnn_umi_meas_load70_hotspot1", "dirgnn_umi_meas_load70_power",
          "dirgnn_umi_meas_load50", "dirgnn_pc3", "dirgnn_pc4", "dirgnn_pc5", "dirgnn_zone", "dirgnn_zone_cycle", "dirgnn_pc_load70",
          "dirgnn_umi_meas_crowd", "dirgnn_umi_meas_crowd55",
          "dirgnn_umi_meas_load90",
          "dirgnn_umi_meas_load90_hotspot1", "dirgnn_umi_meas_load90_gather",
          "dirgnn_umi_meas_load70_sinr", "dirgnn_umi_meas_sinr",
          "dirgnn_umi_meas_los", "dirgnn_umi_meas_fading", "dirgnn_umi_meas_fading_2rx",
          "dirgnn_umi_meas_manhattan", "dirgnn_umi_meas_sitecorr",
          "dirgnn_pc_sitecorr", "dirgnn_umi_meas_pa3", "dirgnn_umi_meas_pa3m3",
          "dirgnn_umi_meas_legacy", "dirgnn_umi_meas_load70_legacy", "dirgnn_umi_meas_pa1c",
          "dirgnn_umi_meas_pa2c", "dirgnn_umi_meas_pa3c", "dirgnn_pc_fading",
          "dirgnn_umi_meas_pc6", "dirgnn_umi_meas_pa0m6", "dirgnn_umi_meas_pa3r3", "dirgnn_pa0m6",
          "dirgnn_pa3r3", "dirgnn_het16", "dirgnn_umi_meas_het16", "dirgnn_umi_meas_het6",
          "dirgnn_umi_meas_load70_het16")  # of experiments/failure_model.py
GRAPHS = ("attempts", "crossings", "full")
# v2: capacity-refusal RLFs are their own type, out of the labels (05.12.2026); the other models' runs are unchanged
CACHE_VERSIONS = {"dirgnn_admission": 2, "dirgnn_hotspot_admission": 2}
FEATURE_SETS = ("draft", "rsrq")  # "rsrq" adds the edge feature crossing_sinr (mro/dirgnn/sample.py)


def setup(model="dirgnn", graph="attempts", features="draft", early_window_s=None, cache=None, layout="large",
          sinr_noise_db=0.0, obs_steps=None):
    """Use one of MODELS, GRAPHS and FEATURE_SETS; the model has its own cache, each graph and feature set its own
    results folder (experiments/results/<model>/, plus /graph_<graph> and /features_<features> where they are not
    the draft's). `early_window_s` labels the failures with that too-early / wrong-cell window instead of the
    model's (relabelled from the same cached runs, results under /early_<s>s). `cache` (a folder) simulates into
    that folder under the tag fresh-<tag> instead of the model's cache, so every run is simulated again (identity
    checks). `layout` "medium": the 7-cell layout and its test networks 300-309, results under /layout_medium (the
    cache is shared: a run's key holds its layout). `obs_steps` (R112): every run a decision or the model's training
    is built from (training samples, the loop's observation runs, the column rule's observations) has this many
    steps; graph, gate, scoring and front runs keep the model's length; results under /obs_steps_<n>. Call before any run."""
    global RESULTS, GRAPH, FEATURES, EXTRA_EDGE, LAYOUT, ENV, N, TEST_NETS, SINR_NOISE_DB, OBS_STEPS
    LAYOUT, ENV = layout, LAYOUTS[layout]
    N, TEST_NETS = C.CELLS[ENV], (C.TEST_NETS if layout == "large" else C.MEDIUM_NETS)
    base = ROOT / "experiments" / "results" / model
    RESULTS = base if graph == "attempts" else base / f"graph_{graph}"
    if features != "draft":
        RESULTS = RESULTS / f"features_{features}"
    if sinr_noise_db:
        if features != "rsrq":
            raise ValueError("sinr_noise_db needs the rsrq features")
        RESULTS = RESULTS / f"sinr_noise_{sinr_noise_db:g}dB"
    SINR_NOISE_DB = float(sinr_noise_db)
    window = None
    if early_window_s is not None:
        window = round(early_window_s / C.MODELS[model][0].step_s)
        if abs(window * C.MODELS[model][0].step_s - early_window_s) > 1e-9:
            raise ValueError("the too-early window must be a whole number of steps")
        RESULTS = RESULTS / f"early_{early_window_s:g}s"
    if layout != "large":
        RESULTS = RESULTS / f"layout_{layout}"
    if obs_steps is not None:
        if obs_steps <= 0:
            raise ValueError("obs_steps must be positive")
        RESULTS = RESULTS / f"obs_steps_{int(obs_steps)}"
    OBS_STEPS = None if obs_steps is None else int(obs_steps)
    GRAPH, FEATURES, EXTRA_EDGE = graph, features, int(features == "rsrq")
    version = CACHE_VERSIONS.get(model, 1)
    tag = f"{model}-v{version}" if features == "draft" else f"{model}-{features}-v{version}"
    if cache is not None:
        cache, tag = pathlib.Path(cache), f"fresh-{tag}"
    C.configure(model, cache or base / "cache", tag, extra=dirgnn_inputs, label_window_steps=window)


def add_arguments(parser):
    parser.add_argument("--model", choices=MODELS, default="dirgnn", help="failure model")
    parser.add_argument("--graph", choices=GRAPHS, default="attempts")
    parser.add_argument("--features", choices=FEATURE_SETS, default="draft")
    parser.add_argument("--early-window", type=float, default=None, metavar="S",
                        help="too-early / wrong-cell window in seconds (default: the model's; see setup)")
    parser.add_argument("--sinr-noise", type=float, default=0.0, metavar="DB",
                        help="rsrq features: standard deviation of each crossing's SINR report (R105)")
    parser.add_argument("--obs-steps", type=int, default=None, metavar="N",
                        help="steps of every observation and training run (R112; default: the model's)")


setup()


def graph(net):
    if GRAPH == "full":
        return neighbour_edges(np.ones((N, N)))
    recs = C.runs(C.jobs_for(ENV, net, C.obs_traffic(net, 5), HYS_DB, TTT, np.zeros((N, N))))
    if GRAPH == "attempts":
        return neighbour_edges(sum(r["attempts"] for r in recs))
    count = sum(r["crossings"] for r in recs)
    return neighbour_edges(count + count.T)


def obs_length():
    """The job tail that gives an observation or training run OBS_STEPS steps (empty: the model's length)."""
    return () if OBS_STEPS is None else (OBS_STEPS,)


def on_graph(edge_index, values):
    """CIO matrix with `values` on the graph's edges and 0 dB on every other pair."""
    w = np.zeros((N, N))
    w[edge_index[0], edge_index[1]] = values
    return w


def random_cio(edge_index, rng, sampler="iid"):
    m = edge_index.shape[1]
    if sampler == "iid":
        values = rng.integers(-W_MAX_DB, W_MAX_DB + 1, size=m)
    else:
        values = np.clip(rng.integers(-W_MAX_DB, W_MAX_DB + 1) + rng.integers(-1, 2, size=m), -W_MAX_DB, W_MAX_DB)
    return on_graph(edge_index, values)


def sample(rec, edge_index):
    s = assemble(edge_index, rec["x"], rec["cio"], rec["crossings"], rec["crossing_speed"],
                 label_matrix(rec["counts"]))
    if FEATURES == "rsrq":
        i, j = edge_index
        n = rec["crossings"][i, j]
        mean_sinr = rec["crossing_sinr"][i, j] / np.maximum(n, 1)
        if SINR_NOISE_DB:
            # independent report errors on the n crossings of an edge: their mean has deviation sigma / sqrt(n)
            err = np.random.default_rng([SINR_NOISE_STREAM, rec["net"], rec["traffic"]]).standard_normal(len(n))
            mean_sinr = mean_sinr + np.where(n > 0, err * SINR_NOISE_DB / np.sqrt(np.maximum(n, 1)), 0.0)
        s.edge_attr = np.column_stack([s.edge_attr, mean_sinr])
    return s


def varied_w_samples(nets, traffic, seed, sampler):
    """One sample per (network, traffic seed), each run at its own random W; `traffic(net)` lists the seeds."""
    graphs = {net: graph(net) for net in nets}
    jobs = []
    for net in nets:
        rng = np.random.default_rng([seed, net])
        jobs += [(ENV, net, t, HYS_DB, TTT, random_cio(graphs[net], rng, sampler)) + obs_length()
                 for t in traffic(net)]
    return [sample(r, graphs[r["net"]]) for r in C.runs(jobs)]


def datasets(sampler="iid", train_nets=None):
    """Training, validation and test samples; the test set uses the test networks' training traffic,
    which the closed loop never sees (it observes on + 85..99 and is scored on + 50..59). `train_nets` K: only the
    first K training networks (limited data; their samples are the same as in the full set)."""
    seed = {"iid": 0, "shift": 10}[sampler]
    return (varied_w_samples(TRAIN_NETS[:train_nets], C.train_traffic, seed + 1, sampler),
            varied_w_samples(VAL_NETS, C.train_traffic, seed + 2, sampler),
            varied_w_samples(TEST_NETS, lambda net: C.train_traffic(net, 10), seed + 3, sampler))
