"""Graph, features and labels of one observation interval (draft Section I.A-C).

An interval is one simulation run of a network at a CIO matrix W (`mro.simulator.simulate`).

Graph (I.A): the directed edges (i, j), i != j, with at least one handover attempt from i to j at zero
offsets on a few observation runs of the network (the draft says training seeds; experiments/dirgnn/data.py
uses observation traffic +80..84, apart from the training and scoring traffic). An attempt is an A3 trigger: a
handover, or a handover command lost in TR 36.839 state 2. (A ping-pong is a pair of handovers, so it adds no edge.)

Labels per edge (I.B, Eq. 3), from `mro.cio_update.edge_counts`:
  L = too-late failures, E = too-early + wrong-cell failures, P = ping-pongs.
Failures whose edge is not in the graph are not labels; `Sample.off_graph` counts them.

Node features (I.C, Eq. 4), per cell i:
  load        users served by i over all users, as user-steps (the mean share when the user count is constant);
  mean_speed  mean speed of the users served by i (m/s);
  fast_share  share of the users served by i that are in the fast (vehicle) group;
  mean_dwell  mean stay in i as the strongest cell, in s: time with i strongest / crossings out of i
              (all time if there is none). [My estimator: the draft gives none; time over exits counts
              the stays cut by the start and end of the interval correctly on average.]
  entropy     entropy (nats) of the shares pi_ij of the crossings out of i; 0 with no crossing.
Edge features (I.C, Eq. 5), per edge (i, j):
  cio, cio_reverse  W[i, j], W[j, i] (dB);
  crossings         f_ij, changes of the strongest cell from i to j;
  crossing_share    pi_ij = f_ij / sum over k of f_ik;
  crossing_speed    mean speed of the users at those crossings (m/s).
The strongest cell is the argmax of the L3-filtered RSRP without offsets (`measured_best_bs`), so the
crossings do not depend on W. No feature uses the handover or failure log (draft: no label leakage).
Optional edge feature (not in the draft; outside review of 05.12.2026), `crossing_sinr`: the mean SINR of the
source cell i on the step before each crossing i -> j (0 dB with no crossing), the quality an RSRQ report of cell i
shows at the boundary (TS 36.214 5.1.3; RSRQ follows the load where the SINR does).
"""
from dataclasses import dataclass

import numpy as np

from mro.cio_update import edge_counts

LABELS = ("too_late", "too_early", "ping_pong")
NODE_FEATURES = ("load", "mean_speed", "fast_share", "mean_dwell", "entropy")
EDGE_FEATURES = ("cio", "cio_reverse", "crossings", "crossing_share", "crossing_speed")


@dataclass
class Sample:
    edge_index: np.ndarray  # (2, m) int, rows: source, target
    x: np.ndarray           # (n, len(NODE_FEATURES))
    edge_attr: np.ndarray   # (m, len(EDGE_FEATURES))
    y: np.ndarray           # (m, len(LABELS)) counts
    off_graph: int          # labelled failures and ping-pongs on edges outside the graph


def attempts(num_bs, result):
    """A3 triggers per edge of one run: handovers plus commands lost in state 2."""
    out = np.zeros((num_bs, num_bs), dtype=int)
    for e in result.events:
        out[e["from_bs"], e["to_bs"]] += 1
    for h in result.handover_failures:
        if h["state"] == 2:
            out[h["from_bs"], h["to_bs"]] += 1
    return out


def neighbour_edges(attempt_counts):
    """Edge index (2, m) of the pairs with at least one attempt, in row-major order."""
    a = np.asarray(attempt_counts).copy()
    np.fill_diagonal(a, 0)
    return np.argwhere(a > 0).T


def crossings(num_bs, user_steps):
    """Changes of the strongest cell per edge, and the sum of the crossing users' speeds."""
    count = np.zeros((num_bs, num_bs), dtype=int)
    speed = np.zeros((num_bs, num_bs))
    last = {}
    for u in user_steps:
        b, prev = u["measured_best_bs"], last.get(u["ue_id"])
        if prev is not None and prev != b:
            count[prev, b] += 1
            speed[prev, b] += u["speed_mps"]
        last[u["ue_id"]] = b
    return count, speed


def crossing_sinr(num_bs, user_steps):
    """Per edge, the sum of the source cell's SINR on the step before each change of the strongest cell."""
    total = np.zeros((num_bs, num_bs))
    last = {}
    for u in user_steps:
        b, prev = u["measured_best_bs"], last.get(u["ue_id"])
        if prev is not None and prev[0] != b:
            total[prev[0], b] += prev[1]
        last[u["ue_id"]] = (b, u["measured_best_sinr_db"])
    return total


def node_features(num_bs, user_steps, crossing_counts, step_s):
    served = np.zeros(num_bs)
    speed = np.zeros(num_bs)
    fast = np.zeros(num_bs)
    strongest = np.zeros(num_bs)
    for u in user_steps:
        s = u["serving_bs"]
        served[s] += 1
        speed[s] += u["speed_mps"]
        fast[s] += u["vehicle"]
        strongest[u["measured_best_bs"]] += 1
    some = np.maximum(served, 1)
    exits = crossing_counts.sum(axis=1)
    share = crossing_counts / np.maximum(exits, 1)[:, None]
    with np.errstate(divide="ignore", invalid="ignore"):
        entropy = -np.where(share > 0, share * np.log(share), 0.0).sum(axis=1)
    return np.stack([
        served / max(len(user_steps), 1),
        speed / some,
        fast / some,
        strongest * step_s / np.maximum(exits, 1),
        entropy,
    ], axis=1)


def edge_features(edge_index, cio_db, crossing_counts, crossing_speed):
    i, j = edge_index
    exits = crossing_counts.sum(axis=1)
    f = crossing_counts[i, j]
    return np.stack([
        cio_db[i, j],
        cio_db[j, i],
        f,
        f / np.maximum(exits[i], 1),
        crossing_speed[i, j] / np.maximum(f, 1),
    ], axis=1).astype(float)


def label_matrix(counts):
    """(n, n, 3) label counts L, E, P from the per-edge counts of `mro.cio_update.edge_counts`."""
    return np.stack([counts["too_late"], counts["too_early"] + counts["wrong_cell"], counts["ping_pong"]], axis=-1)


def assemble(edge_index, x, cio_db, crossing_counts, crossing_speed, labels):
    """The sample on the graph `edge_index` from one run's matrices (labels: `label_matrix`)."""
    i, j = edge_index
    y = labels[i, j]
    return Sample(edge_index=np.asarray(edge_index), x=x,
                  edge_attr=edge_features(edge_index, np.asarray(cio_db), crossing_counts, crossing_speed), y=y,
                  off_graph=int(labels.sum() - y.sum()))


def make_sample(result, edge_index, ping_pong_steps, step_s):
    """The sample of one run (`result` of `mro.simulator.simulate` with an RlfConfig)."""
    n = result.num_stations
    count, speed = crossings(n, result.user_steps)
    labels = label_matrix(edge_counts(n, result.events, result.failures, ping_pong_steps))
    return assemble(edge_index, node_features(n, result.user_steps, count, step_s), result.cio_db, count, speed,
                    labels)
