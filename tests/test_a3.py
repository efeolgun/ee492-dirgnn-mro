from mro.a3 import a3_entering, a3_margin


def test_proposal_example_neighbour_2_db_better_triggers_with_1_db_hysteresis():
    # Serving -80 dBm, neighbour -78 dBm, Hys 1 dB: -78 - 1 = -79 > -80.
    assert a3_entering(mn=-78.0, mp=-80.0, hys=1.0)
    assert a3_margin(mn=-78.0, mp=-80.0, hys=1.0) == 1.0


def test_negative_cio_blocks_the_same_handover():
    assert not a3_entering(mn=-78.0, mp=-80.0, ocn=-3.0, hys=1.0)


def test_higher_cio_makes_the_handover_easier():
    # 3GPP convention: Ocn is on the neighbour side of Eq. 1.
    assert not a3_entering(mn=-82.0, mp=-80.0, ocn=0.0)
    assert a3_entering(mn=-82.0, mp=-80.0, ocn=3.0)
    assert a3_margin(-82.0, -80.0, ocn=3.0) > a3_margin(-82.0, -80.0, ocn=0.0)


def test_condition_is_strict():
    assert not a3_entering(mn=-80.0, mp=-80.0)
    assert not a3_entering(mn=-77.0, mp=-80.0, off=3.0)


def test_hysteresis_and_offset_make_the_handover_harder():
    assert a3_entering(mn=-79.0, mp=-80.0)
    assert not a3_entering(mn=-79.0, mp=-80.0, hys=1.0)
    assert not a3_entering(mn=-79.0, mp=-80.0, off=1.0)


def test_serving_cell_offset_and_frequency_offsets_follow_eq_1():
    assert a3_margin(mn=-80, mp=-80, ofn=2, ofp=1, ocp=0.5) == 0.5
