"""Layer 3 measurement filtering of TS 36.331, section 5.5.3.2 (proposal, Phase 2, Eq. 3).

    F_t = (1 - a) F_(t-1) + a M_t,    a = 1 / 2^(k/4)

M_t is the latest measurement, F_t the filtered value and k the filter
coefficient set by the network. F is set to M at the first measurement. The
filter runs on the dB values, since the A3 rule compares dB values.

k takes the FilterCoefficient values fc0 ... fc9, fc11, fc13, fc15, fc17, fc19
(checked against the ASN.1 tables of srsRAN 4G, which also uses fc4 as the
default when the network sends none). k = 0 gives a = 1, which is no filtering.

The filter runs once per simulation step. TS 36.331 defines k for a fixed
measurement period, and the duration of a mobile-env step is not stated, so k
here counts steps, like the time-to-trigger.
"""
import numpy as np

FILTER_COEFFICIENTS = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 13, 15, 17, 19)


def filter_weight(k):
    """The weight a = 1 / 2^(k/4) of the latest measurement."""
    if k not in FILTER_COEFFICIENTS:
        raise ValueError(f"k must be one of the FilterCoefficient values {FILTER_COEFFICIENTS}")
    return 2.0 ** (-k / 4.0)


class L3Filter:
    """Filters one user's measurements of every cell, one step at a time."""

    def __init__(self, k):
        self.k = k
        self.a = filter_weight(k)
        self.value = None

    def step(self, measurement_db):
        m = np.asarray(measurement_db, dtype=float)
        if self.value is None:
            self.value = m.copy()
        else:
            self.value = (1.0 - self.a) * self.value + self.a * m
        return self.value.copy()
