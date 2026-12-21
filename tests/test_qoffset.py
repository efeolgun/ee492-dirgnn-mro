import numpy as np

from mro.qoffset import Q_OFFSET_RANGE_DB, round_cio_matrix, round_to_qoffset


def test_range_has_31_values_from_minus_24_to_plus_24():
    assert len(Q_OFFSET_RANGE_DB) == 31
    assert Q_OFFSET_RANGE_DB[0] == -24 and Q_OFFSET_RANGE_DB[-1] == 24
    assert np.all(np.diff(Q_OFFSET_RANGE_DB) > 0)


def test_steps_are_1_db_inside_plus_minus_6_and_2_db_outside():
    steps = dict(zip(Q_OFFSET_RANGE_DB[:-1], np.diff(Q_OFFSET_RANGE_DB)))
    for value, step in steps.items():
        assert step == (1 if -6 <= value < 6 else 2)


def test_allowed_values_are_unchanged():
    for value in Q_OFFSET_RANGE_DB:
        assert round_to_qoffset(value) == value


def test_sweep_values_minus_6_to_plus_6_need_no_rounding():
    for value in range(-6, 7):
        assert round_to_qoffset(value) == value


def test_rounds_to_nearest_and_ties_go_toward_zero():
    assert round_to_qoffset(2.4) == 2
    assert round_to_qoffset(-2.6) == -3
    assert round_to_qoffset(7.0) == 6
    assert round_to_qoffset(-7.0) == -6
    assert round_to_qoffset(7.1) == 8
    assert round_to_qoffset(23.0) == 22


def test_out_of_range_values_go_to_the_ends():
    assert round_to_qoffset(30) == 24
    assert round_to_qoffset(-100) == -24


def test_matrix_rounding_keeps_the_diagonal_at_zero():
    cio = np.array([[5.0, 2.6, -7.2], [0.4, 3.0, 9.0], [-25.0, 1.5, -1.0]])
    rounded = round_cio_matrix(cio)
    assert np.all(np.diag(rounded) == 0)
    assert rounded[0, 1] == 3 and rounded[0, 2] == -8 and rounded[1, 2] == 8
    assert rounded[2, 0] == -24 and rounded[2, 1] == 1
