"""The A3 entering condition of TS 36.331 / TS 38.331 (proposal, Eq. 1).

    Mn + Ofn + Ocn - Hys > Mp + Ofp + Ocp + Off

All terms in dB or dBm. Ocn is the Cell Individual Offset (CIO) that the
serving cell p keeps for neighbour n. In this convention a higher CIO makes
the handover p -> n easier.
"""


def a3_margin(mn, mp, ocn=0.0, hys=0.0, off=0.0, ofn=0.0, ofp=0.0, ocp=0.0):
    """Left side minus right side of the entering condition, in dB.

    The condition holds when the margin is strictly positive.
    """
    return (mn + ofn + ocn - hys) - (mp + ofp + ocp + off)


def a3_entering(mn, mp, ocn=0.0, hys=0.0, off=0.0, ofn=0.0, ofp=0.0, ocp=0.0):
    """True when the A3 entering condition holds."""
    return a3_margin(mn, mp, ocn, hys, off, ofn, ofp, ocp) > 0.0
