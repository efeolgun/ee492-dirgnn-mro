import numpy as np
import pytest

from mro.simulator import count_ping_pongs, simulate

ENV = "mobile-small-central-v0"


@pytest.fixture(scope="module")
def base():
    return simulate(ENV, seed=42, max_steps=60)


def test_every_active_user_has_exactly_one_serving_cell_every_step(base):
    seen = {}
    for row in base.user_steps:
        key = (row["step"], row["ue_id"])
        assert key not in seen
        seen[key] = row["serving_bs"]
        assert 0 <= row["serving_bs"] < base.num_stations


def test_handovers_never_target_the_serving_cell_and_follow_the_log(base):
    serving = {}
    for row in base.user_steps:
        serving.setdefault(row["step"], {})[row["ue_id"]] = row["serving_bs"]
    for ev in base.events:
        assert ev["from_bs"] != ev["to_bs"]
        assert ev["a3_margin_db"] > 0
        assert serving[ev["step"]][ev["ue_id"]] == ev["to_bs"]
        if ev["step"] > 0:
            assert serving[ev["step"] - 1][ev["ue_id"]] == ev["from_bs"]


def test_with_zero_cio_users_attach_to_and_stay_on_the_strongest_cell(base):
    # With zero CIO, hysteresis and offset, A3 hands over as soon as another cell is stronger.
    for row in base.user_steps:
        assert row["serving_snr_db"] == pytest.approx(row["best_snr_db"])


def test_cio_is_rounded_to_q_offset_range():
    n = 3
    result = simulate(ENV, seed=42, max_steps=2, cio_db=np.full((n, n), 2.6))
    assert np.all(result.cio_db[~np.eye(n, dtype=bool)] == 3)
    assert np.all(np.diag(result.cio_db) == 0)


def test_raising_all_cios_gives_more_handovers_and_lowering_gives_fewer():
    n = 3
    counts = {c: len(simulate(ENV, seed=42, max_steps=60, cio_db=np.full((n, n), c)).events) for c in (-6, 0, 6)}
    assert counts[-6] <= counts[0] <= counts[6]
    assert counts[-6] < counts[6]


def test_ping_pong_counter():
    events = [
        {"ue_id": 0, "step": 1, "from_bs": 0, "to_bs": 1},
        {"ue_id": 0, "step": 3, "from_bs": 1, "to_bs": 0},   # back within 2 steps
        {"ue_id": 0, "step": 10, "from_bs": 0, "to_bs": 1},  # 7 steps later, not a return
        {"ue_id": 1, "step": 2, "from_bs": 2, "to_bs": 1},
        {"ue_id": 1, "step": 6, "from_bs": 1, "to_bs": 2},   # back after 4 steps
    ]
    assert count_ping_pongs(events, min_stay_steps=3) == 1
    assert count_ping_pongs(events, min_stay_steps=4) == 2
