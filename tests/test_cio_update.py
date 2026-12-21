import numpy as np
import pytest

from mro.cio_update import (CIO_MAX_DB, add_counts, apply_delta, direction_step, edge_counts, edge_risks,
                            eq2_delta, lateness_balance, split_delta, step_cio,
                            WEIGHTS, WEIGHTS_ALIZADEH)


def ho(step, ue, a, b):
    return {"step": step, "ue_id": ue, "from_bs": a, "to_bs": b}


def fail(kind, a, b, reest=None):
    return {"type": kind, "edge_from": a, "edge_to": b, "reestablished_bs": reest}


def test_edge_counts_handovers_failures_and_ping_pong_edge():
    events = [ho(10, 0, 0, 1), ho(12, 0, 1, 0),   # ping-pong: counted on 0 -> 1, the first handover
              ho(50, 1, 1, 2), ho(80, 1, 2, 1)]   # return after 30 steps: not a ping-pong with a 15-step window
    failures = [fail("too_late", 2, 0), fail("too_early", 0, 1), fail("wrong_cell", 1, 2, reest=0),
                fail("coverage", None, None)]
    c = edge_counts(3, events, failures, ping_pong_steps=15)
    assert c["handovers"][0, 1] == 1 and c["handovers"][1, 0] == 1 and c["handovers"][1, 2] == 1
    assert c["ping_pong"].sum() == 1 and c["ping_pong"][0, 1] == 1
    assert c["too_late"][2, 0] == 1 and c["too_early"][0, 1] == 1 and c["wrong_cell"][1, 2] == 1
    assert c["wrong_cell_reest"].sum() == 1 and c["wrong_cell_reest"][1, 0] == 1  # source 1 -> re-est. cell 0
    pooled = add_counts(c, c)
    assert pooled["handovers"][0, 1] == 2


def test_edge_risks_use_attempts_and_split_the_types():
    z = np.zeros((2, 2), dtype=int)
    counts = {"handovers": np.array([[0, 3], [0, 0]]), "too_late": np.array([[0, 1], [0, 0]]),
              "too_early": z, "wrong_cell": z, "wrong_cell_reest": z, "ping_pong": np.array([[0, 2], [0, 0]])}
    r = edge_risks(counts)
    assert r["failure"][0, 1] == pytest.approx(1 / 4)
    assert r["late"][0, 1] == pytest.approx(1 / 4)
    assert r["early"][0, 1] == pytest.approx(2 / 4)
    assert r["failure"][1, 0] == 0.0  # no attempts


def test_eq2_lowers_too_late_edge_and_split_raises_it():
    # Row 0 has neighbours 1 and 2; edge 0 -> 1 has too-late failures, 0 -> 2 has none.
    neighbours = np.array([[False, True, True], [False] * 3, [False] * 3])
    late = np.array([[0, 0.4, 0], [0, 0, 0], [0, 0, 0]])
    early = np.zeros((3, 3))
    d_eq2 = eq2_delta(late, neighbours, eta_db=5.0)
    d_split = split_delta(late, early, neighbours, eta_db=5.0)
    assert d_eq2[0, 1] == pytest.approx(-1.0) and d_eq2[0, 2] == pytest.approx(1.0)
    assert d_split[0, 1] == pytest.approx(1.0) and d_split[0, 2] == pytest.approx(-1.0)
    # Row sums stay zero (mean-centred), rows without neighbours do not move.
    assert d_split[0].sum() == pytest.approx(0.0)
    assert not d_split[1:].any()


def test_split_lowers_edge_with_ping_pongs():
    neighbours = np.array([[False, True, True], [False] * 3, [False] * 3])
    late = np.zeros((3, 3))
    early = np.array([[0, 0, 0.5], [0, 0, 0], [0, 0, 0]])
    d = split_delta(late, early, neighbours, eta_db=4.0)
    assert d[0, 2] == pytest.approx(-1.0) and d[0, 1] == pytest.approx(1.0)


def test_apply_delta_clips_and_keeps_diagonal():
    cio = np.full((2, 2), 23.0)
    new = apply_delta(cio, np.full((2, 2), 5.0))
    assert new[0, 1] == CIO_MAX_DB and new[0, 0] == 0.0


def test_split_without_centering_moves_each_edge_by_its_own_risk():
    neighbours = np.array([[False, True, True], [False] * 3, [False] * 3])
    late = np.array([[0, 0.4, 0.2], [0, 0, 0], [0, 0, 0]])
    early = np.array([[0, 0, 0.1], [0, 0, 0], [0.5, 0, 0]])
    d = split_delta(late, early, neighbours, eta_db=5.0, center=False)
    assert d[0, 1] == pytest.approx(2.0) and d[0, 2] == pytest.approx(0.5)
    assert d[2, 0] == 0.0  # not a neighbour edge


def counts3(**kw):
    c = {name: np.zeros((3, 3), dtype=int) for name in
         ("handovers", "too_late", "too_early", "wrong_cell", "wrong_cell_reest", "ping_pong")}
    for name, (i, j, v) in kw.items():
        c[name][i, j] = v
    return c


def test_lateness_balance_uses_the_alizadeh_weights():
    # edge 0 -> 1: 8 handovers, 1 too-late, 1 wrong-cell (re-established in 2), 5 ping-pongs
    c = counts3(handovers=(0, 1, 8), too_late=(0, 1, 1), wrong_cell=(0, 1, 1), ping_pong=(0, 1, 5))
    c["wrong_cell_reest"][0, 2] = 1
    d = lateness_balance(c, WEIGHTS_ALIZADEH)
    assert d[0, 1] == pytest.approx((1 - (0.5 + 0.1 * 5)) / 9)
    assert WEIGHTS["ping_pong"] == 1.0
    assert lateness_balance(c)[0, 1] == pytest.approx((1 - (0.5 + 5)) / 9)
    assert d[0, 2] == 0.0  # the late half of the wrong-cell failure sits on 0 -> 2, which has no attempts
    assert d[1, 0] == 0.0


def test_direction_rule_raises_late_edges_lowers_early_edges_and_keeps_the_dead_band():
    c = counts3(handovers=(0, 1, 20), too_late=(0, 1, 2))
    c["handovers"][1, 2] = 20
    c["too_early"][1, 2] = 2
    c["handovers"][2, 0] = 200
    c["too_late"][2, 0] = 1           # d = 1/201 < 1%: inside the dead band
    s = direction_step(c, tau=0.01, n_min=1)
    assert s[0, 1] == 1 and s[1, 2] == -1 and s[2, 0] == 0
    assert direction_step(c, tau=0.01, n_min=3)[0, 1] == 0  # too few events
    assert not np.diag(s).any()


def test_step_cio_follows_q_offset_range_and_the_8_db_limit():
    cio = np.array([[0, 6, -6], [5, 0, 8], [-8, 1, 0]], dtype=float)
    up = step_cio(cio, np.ones((3, 3), dtype=int))
    assert up[0, 1] == 8 and up[0, 2] == -5 and up[1, 0] == 6 and up[1, 2] == 8 and up[2, 0] == -6
    down = step_cio(cio, -np.ones((3, 3), dtype=int))
    assert down[0, 2] == -8 and down[2, 0] == -8 and down[0, 1] == 5 and down[2, 1] == 0
    assert not np.diag(up).any()
    with pytest.raises(ValueError):
        step_cio(np.full((2, 2), 7.0), np.zeros((2, 2), dtype=int))


def test_centred_direction_rule_moves_only_edges_that_differ_from_their_row():
    # row 0: both edges late-dominated; 0 -> 1 much more than 0 -> 2
    c = counts3(handovers=(0, 1, 50), too_late=(0, 1, 10))
    c["handovers"][0, 2] = 50
    c["too_late"][0, 2] = 2
    assert direction_step(c, n_min=1)[0].tolist() == [0, 1, 1]
    centred = direction_step(c, n_min=1, centre="row")
    # row balance = 12 / 112 = 0.107; 0 -> 1: 10/60 = 0.167 (+0.06), 0 -> 2: 2/52 = 0.038 (-0.069)
    assert centred[0].tolist() == [0, 1, -1]
    assert direction_step(c, n_min=1, centre="network")[0].tolist() == [0, 1, -1]
    with pytest.raises(ValueError):
        direction_step(c, centre="column")
