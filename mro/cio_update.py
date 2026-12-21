"""CIO update rule of the proposal (Eq. 2), as written and split by failure type.

Eq. 2 (3GPP convention, CIO on the favourable side of A3):

    dCIO(i,j) = -eta * ( r(i,j) - mean over m in N(i) of r(i,m) )

with one risk r = f / h per directed edge. It lowers the CIO of every edge whose
risk is above its row's mean, whatever the failure type. By Eq. 1 that is right
for too-early failures (the handover came too soon) but wrong for too-late
failures (the handover came too late, so the CIO should go up). The split
version keeps the form of Eq. 2 but gives the risk a sign:

    s(i,j) = r_late(i,j) - r_early(i,j)
    dCIO(i,j) = +eta * ( s(i,j) - mean over m in N(i) of s(i,m) )

so too-late failures raise the CIO and premature handovers lower it.
"Premature" counts too-early and wrong-cell failures (TS 36.300) and ping-pongs.
(In the first Phase 2 runs, before the TR 36.839 failure model, too-early
failures never occurred and a CIO that was too high showed up as ping-pongs
instead; with the TR 36.839 model they do occur.) Both forms above are the
Phase 2 rules, kept for the saved results. Since the 17.11.2026 review the
split is used without the row centring (`split_delta(center=False)`), and
Phase 3 uses the direction rule below.

Direction rule (Phase 3; rule-based MRO of Alizadeh et al., Ericsson Research,
arXiv 2506.22793, Eqs. 3-4, with the CIO on the other side of A3):

    L(i,j) = W_f too_late(i,j) + W_w wrong_cell_reest(i,j)          (late count)
    E(i,j) = W_f too_early(i,j) + W_w wrong_cell(i,j) + W_p ping_pong(i,j)   (early count)
    d(i,j) = (L - E) / A,   A = handovers + too_late                (lateness balance)
    CIO(i,j) one Q-OffsetRange step up if d > tau, down if d < -tau, else unchanged,
    only on edges with at least n_min late or early events.

W_f = 1, W_w = 0.5, W_p = 0.1 and tau = 1% are the example values of Alizadeh
et al. ("empirically selected"); they also count short-stay events at 0.1,
which this simulator does not label. Phase 3 keeps W_f, W_w and tau but uses
W_p = 1 (`WEIGHTS`), the weight of a ping-pong in the problem rate the rule is
judged by; `WEIGHTS_ALIZADEH` keeps their values for the comparison. Their wrong-cell event (handover A -> B,
re-establishment in C) counts as early on A -> B, and the "wrong cell
re-establishment" event as late on A -> C; `wrong_cell_reest(i,j)` counts the
wrong-cell failures after a handover from i whose user re-established in j.
Their CIO sits on the threshold side of A3 (M_t - M_s > Off + Hys + CIO), so
their "early -> CIO + 1" is "early -> CIO - 1" here (TS 36.331 form, CIO on the
neighbour side). Their minimum number of events has no value in the paper;
`n_min` is my choice (see the experiment scripts).

Counts per edge i -> j:
- handovers i -> j;
- too-late, too-early and wrong-cell failures on the edge `classify_rlf` gives
  them (too-late: failed cell -> re-establishment cell; the other two: the
  handover's source -> target);
- ping-pongs on the edge of the first handover (i -> j followed by j -> i of the
  same user within the ping-pong window), since that is the premature one.

Risks are per handover attempt, attempts = handovers + too-late failures, the
same denominator as the failure rate in experiments/phase2_sweep.py. An edge
with no attempts has risk 0.
"""
import numpy as np

from mro.qoffset import Q_OFFSET_RANGE_DB

COUNTS = ("handovers", "too_late", "too_early", "wrong_cell", "wrong_cell_reest", "ping_pong")
CIO_MIN_DB = float(Q_OFFSET_RANGE_DB.min())
CIO_MAX_DB = float(Q_OFFSET_RANGE_DB.max())


def edge_counts(num_bs, events, failures, ping_pong_steps):
    """Per-edge counts of one run: {name: (num_bs, num_bs) int array} for every name in COUNTS."""
    counts = {name: np.zeros((num_bs, num_bs), dtype=int) for name in COUNTS}
    last = {}
    for ev in sorted(events, key=lambda e: (e["ue_id"], e["step"])):
        counts["handovers"][ev["from_bs"], ev["to_bs"]] += 1
        prev = last.get(ev["ue_id"])
        if (prev is not None and prev["from_bs"] == ev["to_bs"] and prev["to_bs"] == ev["from_bs"]
                and ev["step"] - prev["step"] <= ping_pong_steps):
            counts["ping_pong"][prev["from_bs"], prev["to_bs"]] += 1
        last[ev["ue_id"]] = ev
    for f in failures:
        if f["type"] in ("too_late", "too_early", "wrong_cell"):
            counts[f["type"]][f["edge_from"], f["edge_to"]] += 1
        if f["type"] == "wrong_cell":
            # the same failure, on the edge from the handover's source to the re-establishment cell
            counts["wrong_cell_reest"][f["edge_from"], f["reestablished_bs"]] += 1
    return counts


def add_counts(a, b):
    """Sum two edge_counts results (for pooling runs)."""
    return {name: a[name] + b[name] for name in COUNTS}


def edge_risks(counts):
    """Risks per edge: {"failure", "late", "early"}, each failures per handover attempt.

    "failure" is the proposal's single risk f / h (too-late + too-early +
    wrong-cell); "late" is too-late only; "early" is too-early + wrong-cell +
    ping-pong.
    """
    attempts = counts["handovers"] + counts["too_late"]
    safe = np.maximum(attempts, 1)
    failures = counts["too_late"] + counts["too_early"] + counts["wrong_cell"]
    early = counts["too_early"] + counts["wrong_cell"] + counts["ping_pong"]
    zero = attempts == 0
    return {
        "failure": np.where(zero, 0.0, failures / safe),
        "late": np.where(zero, 0.0, counts["too_late"] / safe),
        "early": np.where(zero, 0.0, early / safe),
    }


def _centered(values, neighbours):
    """values(i,j) minus the mean of row i over its neighbours; 0 outside the neighbour set."""
    out = np.zeros_like(values, dtype=float)
    for i in range(values.shape[0]):
        m = neighbours[i]
        if m.any():
            out[i, m] = values[i, m] - values[i, m].mean()
    return out


def eq2_delta(risk, neighbours, eta_db):
    """Eq. 2 as written: dCIO = -eta * (r - row mean over the neighbours)."""
    return -eta_db * _centered(risk, neighbours)


def split_delta(late, early, neighbours, eta_db, center=True):
    """Eq. 2 split by failure type: dCIO = +eta * (s - row mean), s = r_late - r_early.

    With center=False the row mean is not subtracted: dCIO = +eta * s on every
    neighbour edge, so an edge moves only because of its own failures.
    """
    s = late - early
    if center:
        return eta_db * _centered(s, neighbours)
    return eta_db * np.where(neighbours, s, 0.0)


def apply_delta(cio_db, delta_db):
    """New CIO matrix: old + delta, kept inside the Q-OffsetRange limits, diagonal 0.

    The matrix stays continuous here; the simulator rounds it to Q-OffsetRange
    values when it applies it, so small steps can add up over iterations.
    """
    new = np.clip(np.asarray(cio_db, dtype=float) + delta_db, CIO_MIN_DB, CIO_MAX_DB)
    np.fill_diagonal(new, 0.0)
    return new


# Direction rule (see the module docstring)
WEIGHTS_ALIZADEH = {"failure": 1.0, "wrong_cell": 0.5, "ping_pong": 0.1}   # W_f, W_w, W_p of Alizadeh et al.
# Phase 3 default: the weights of the problem rate the rule is judged by (a ping-pong counts 1, as the author decided
# on 20.10.2026; a wrong-cell failure counts 1, split 0.5 early / 0.5 late as in Alizadeh et al.). With
# Alizadeh et al.'s 0.1 the rule pursues their score, in which a ping-pong costs a tenth of a failure, and in
# the first headroom runs (17.11.2026) it raised both CIOs of a pair until the pair ping-ponged.
WEIGHTS = {"failure": 1.0, "wrong_cell": 0.5, "ping_pong": 1.0}
TAU = 0.01                                                     # their dead band, tau_early = tau_late = 1%
RULE_CIO_MAX_DB = 8.0   # Alizadeh et al. let the CIO of a pair vary in {-8, ..., +8} dB


def late_early_counts(counts, weights=WEIGHTS):
    """Weighted late count L, early count E, attempts A and the number of late or early events, per edge."""
    wf, ww, wp = weights["failure"], weights["wrong_cell"], weights["ping_pong"]
    late = wf * counts["too_late"] + ww * counts["wrong_cell_reest"]
    early = wf * counts["too_early"] + ww * counts["wrong_cell"] + wp * counts["ping_pong"]
    attempts = counts["handovers"] + counts["too_late"]
    events = counts["too_late"] + counts["wrong_cell_reest"] + counts["too_early"] + counts["wrong_cell"] \
        + counts["ping_pong"]
    return late, early, attempts, events


def lateness_balance(counts, weights=WEIGHTS):
    """d = (L - E) / A per edge; 0 where an edge has no attempts."""
    late, early, attempts, _ = late_early_counts(counts, weights)
    return np.where(attempts > 0, (late - early) / np.maximum(attempts, 1), 0.0)


def direction_from_balance(balance, events, tau=TAU, n_min=1):
    """The direction rule's decision per edge: +1, 0 or -1 (diagonal 0)."""
    enough = np.asarray(events) >= n_min
    step = np.where(enough & (balance > tau), 1, np.where(enough & (balance < -tau), -1, 0))
    np.fill_diagonal(step, 0)
    return step.astype(int)


def eb_rates(x, attempts):
    """Empirical Bayes rates per edge: x / A shrunk towards the pooled rate (Poisson-gamma, method of moments,
    Clayton and Kaldor 1987). Edges with few attempts move most; with no spread beyond Poisson noise all get the
    pooled rate."""
    x, a = np.asarray(x, dtype=float), np.asarray(attempts, dtype=float)
    seen = a > 0
    if not seen.any():
        return np.zeros_like(x)
    m = x[seen].sum() / a[seen].sum()
    r = x[seen] / a[seen]
    between = (a[seen] * (r - m) ** 2).sum() / a[seen].sum() - m * seen.sum() / a[seen].sum()
    if between <= 0.0:
        return np.full_like(x, m)
    k = m / between  # prior exposure, in attempts
    return (x + k * m) / (a + k)


def direction_step(counts, tau=TAU, n_min=1, weights=WEIGHTS, centre=None, shrink=False):
    """+1 / 0 / -1 per edge from the counts (the direction rule).

    `shrink` replaces each edge's raw rates with their empirical Bayes estimates (`eb_rates`), so sparse edges
    lean on the network's pooled rates instead of being skipped by `n_min`.
    `centre` compares each edge's balance with a reference instead of 0:
    "row" uses the balance of the serving cell's row, sum over m of (L - E)(i,m)
    over sum over m of A(i,m) (the row centring of the proposal's Eq. 2), and
    "network" the balance of all edges pooled. A common setting that is already
    tuned sits where the network-wide balance is not 0 when late failures and
    premature handovers do not change equally fast with the offset; the
    centred rule then moves only the edges that differ from it.
    """
    late, early, attempts, events = late_early_counts(counts, weights)
    balance = lateness_balance(counts, weights)
    if shrink:
        # empirical Bayes in place of the minimum event count: every edge's balance from its shrunk rates
        off = ~np.eye(len(attempts), dtype=bool)
        balance = np.zeros_like(balance)
        balance[off] = eb_rates(late[off], attempts[off]) - eb_rates(early[off], attempts[off])
        events, n_min = np.ones_like(events), 1
    if centre == "row":
        ref = (late - early).sum(axis=1) / np.maximum(attempts.sum(axis=1), 1)
        balance = np.where(attempts > 0, balance - ref[:, None], 0.0)
    elif centre == "network":
        ref = (late - early).sum() / max(attempts.sum(), 1)
        balance = np.where(attempts > 0, balance - ref, 0.0)
    elif centre is not None:
        raise ValueError("centre must be None, 'row' or 'network'")
    return direction_from_balance(balance, events, tau, n_min)


def step_cio(cio_db, step, limit_db=RULE_CIO_MAX_DB):
    """Move each CIO by `step` (+1 / 0 / -1) Q-OffsetRange steps, kept in [-limit, +limit] dB.

    One step is 1 dB inside +-6 dB and 2 dB beyond it, where Q-OffsetRange has
    only even values (so +1 from 6 dB goes to 8 dB, not to 7 dB, which the
    simulator would round back to 6 dB).
    """
    cio = np.asarray(cio_db, dtype=float)
    idx = np.abs(cio[..., None] - Q_OFFSET_RANGE_DB).argmin(axis=-1)
    if not np.allclose(Q_OFFSET_RANGE_DB[idx], cio):
        raise ValueError("cio_db must hold Q-OffsetRange values")
    new = Q_OFFSET_RANGE_DB[np.clip(idx + np.asarray(step, dtype=int), 0, len(Q_OFFSET_RANGE_DB) - 1)]
    new = np.clip(new, -limit_db, limit_db)
    np.fill_diagonal(new, 0.0)
    return new
