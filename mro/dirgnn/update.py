"""Offset update of the draft (Section I.E, Eqs. 8-9) and its greedy alternative.

Eq. 8:  dCIO_ij = eta * (L_ij - E_ij - lambda P_ij) / max(f_ij, 1)
Eq. 9:  CIO_ij <- Pi_Q(CIO_ij + dCIO_ij), Pi_Q = nearest Q-OffsetRange value.
Greedy: for each edge, the value c in Q within delta dB of the current offset that minimises the predicted
L_ij + E_ij + lambda P_ij, all other offsets fixed. With `pair`, the cost also counts the reverse edge (j, i):
an offset on i -> j moves the pair's boundary and its ping-pong window, which the reverse edge's labels see
[added 05.12.2026 after the outside review].
"""
import numpy as np

from mro.qoffset import Q_OFFSET_RANGE_DB, round_to_qoffset
from mro.dirgnn.sample import EDGE_FEATURES

CIO, CIO_REV = EDGE_FEATURES.index("cio"), EDGE_FEATURES.index("cio_reverse")


def eq8_update(cio_db, edge_index, rates, crossings, eta, lam):
    """New CIO matrix from predicted counts `rates` (m, 3: L, E, P) and boundary crossings f (m,)."""
    i, j = edge_index
    delta = eta * (rates[:, 0] - rates[:, 1] - lam * rates[:, 2]) / np.maximum(crossings, 1.0)
    new = np.array(cio_db, dtype=float)
    new[i, j] = round_to_qoffset(new[i, j] + delta)
    return new


def with_offsets(edge_attr, edge_index, cio_db):
    """Edge attributes with the CIO columns set from `cio_db` (the other features are unchanged)."""
    i, j = edge_index
    e = np.array(edge_attr, dtype=float)
    e[:, CIO] = cio_db[i, j]
    e[:, CIO_REV] = cio_db[j, i]
    return e


def reverse_positions(edge_index):
    """Per edge, the position of its reverse edge in `edge_index` (-1 if none)."""
    pos = {(int(a), int(b)): k for k, (a, b) in enumerate(np.asarray(edge_index).T)}
    return np.array([pos.get((int(b), int(a)), -1) for a, b in np.asarray(edge_index).T])


def greedy_update(cio_db, edge_index, edge_attr, predict, lam, delta_db, pair=False, return_gain=False):
    """Per edge, the Q value within delta of its offset minimising its predicted L + E + lambda P (with `pair`,
    summed with its reverse edge's).

    `predict(edge_attr)` returns the predicted rates (m, 3) for those edge attributes (same graph, same nodes).
    With `return_gain`, also each edge's predicted cost at its current offset minus at the chosen one (>= 0).
    """
    i, j = edge_index
    rev = reverse_positions(edge_index)
    cio = np.array(cio_db, dtype=float)
    new = cio.copy()
    gain = np.zeros(edge_index.shape[1])
    for k in range(edge_index.shape[1]):
        a, b = i[k], j[k]
        rows = [k, rev[k]] if pair and rev[k] >= 0 else [k]
        near = Q_OFFSET_RANGE_DB[np.abs(Q_OFFSET_RANGE_DB - cio[a, b]) <= delta_db + 1e-9]
        best, best_cost, current = cio[a, b], None, None
        for c in sorted(near, key=lambda v: abs(v - cio[a, b])):  # on a tie the smaller change wins; first = current
            trial = cio.copy()
            trial[a, b] = c
            r = predict(with_offsets(edge_attr, edge_index, trial))[rows].sum(axis=0)
            cost = r[0] + r[1] + lam * r[2]
            current = cost if current is None else current
            if best_cost is None or cost < best_cost - 1e-12:
                best, best_cost = c, cost
        new[a, b] = best
        gain[k] = current - best_cost
    return (new, gain) if return_gain else new
