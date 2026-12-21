"""Handover decision for one user: A3 entering condition with time-to-trigger (proposal, Phase 1).

The decision only sees received powers in dBm, so it can be tested on made-up
signal traces (proposal, Section 5, ISO/IEC/IEEE 29119).

Time-to-trigger is counted in whole simulation steps (proposal, Section 5,
"Standards"). With `ttt_steps = k`, the A3 condition for a neighbour has to hold
at k + 1 consecutive steps: it first holds at step t and the handover happens at
step t + k. `ttt_steps = 0` hands over at the first step the condition holds.
"""
import numpy as np

from mro.a3 import a3_margin


class HandoverDecider:
    def __init__(self, cio_db, hys_db=0.0, off_db=0.0, ttt_steps=0):
        if ttt_steps < 0 or int(ttt_steps) != ttt_steps:
            raise ValueError("ttt_steps must be a non-negative whole number")
        self.cio_db = np.asarray(cio_db, dtype=float)
        self.hys_db = float(hys_db)
        self.off_db = float(off_db)
        self.ttt_steps = int(ttt_steps)
        self.serving = None
        self.held = np.zeros(self.cio_db.shape[0], dtype=int)

    def step(self, rx_dbm):
        """Process one step of measurements; return (from, to, margin) on a handover, else None.

        The first call attaches the user to the cell with the highest received power.
        """
        rx = np.asarray(rx_dbm, dtype=float)
        if self.serving is None:
            self.serving = int(np.argmax(rx))
            return None
        p = self.serving
        # Eq. 1 for every neighbour at once, with the same operations in the same order as `a3_margin`.
        margins = a3_margin(rx, rx[p], ocn=self.cio_db[p], hys=self.hys_db, off=self.off_db)
        margins[p] = -np.inf
        holds = margins > 0.0
        self.held = np.where(holds, self.held + 1, 0)
        ready = self.held >= self.ttt_steps + 1
        if not ready.any():
            return None
        target = int(np.argmax(np.where(ready, margins, -np.inf)))
        self.serving = target
        self.held[:] = 0
        return p, target, float(margins[target])

    def reestablish(self, cell):
        """Move the user to `cell` without a handover (after a radio link failure)."""
        self.serving = int(cell)
        self.held[:] = 0
