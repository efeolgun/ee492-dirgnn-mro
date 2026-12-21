"""CIO values allowed by the 3GPP Q-OffsetRange parameter (TS 36.331, TS 38.331).

Q-OffsetRange ::= ENUMERATED {dB-24, dB-22, ..., dB-6, dB-5, ..., dB5, dB6, dB8, ..., dB24}:
2 dB steps beyond +-6 dB and 1 dB steps between -6 and +6 dB, 31 values in total.
"""
import numpy as np

Q_OFFSET_RANGE_DB = np.array(
    [-24, -22, -20, -18, -16, -14, -12, -10, -8, -6, -5, -4, -3, -2, -1, 0,
     1, 2, 3, 4, 5, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24],
    dtype=float,
)


def round_to_qoffset(cio_db):
    """Round a CIO value or array (dB) to the nearest Q-OffsetRange value.

    Values outside [-24, 24] dB go to the nearest end. A value exactly halfway
    between two allowed values (for example 7 dB, between 6 and 8) goes to the
    one closer to 0 dB.
    """
    values = np.asarray(cio_db, dtype=float)
    distance = np.abs(values[..., None] - Q_OFFSET_RANGE_DB)
    # Among equally close values, prefer the smaller magnitude.
    distance = distance + 1e-9 * np.abs(Q_OFFSET_RANGE_DB)
    rounded = Q_OFFSET_RANGE_DB[np.argmin(distance, axis=-1)]
    return float(rounded) if rounded.ndim == 0 else rounded


def round_cio_matrix(cio_db):
    """Round a CIO matrix to Q-OffsetRange values and keep the diagonal at 0 dB."""
    rounded = np.array(round_to_qoffset(cio_db), dtype=float)
    np.fill_diagonal(rounded, 0.0)
    return rounded
