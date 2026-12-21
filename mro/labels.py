"""Radio link failures and the TS 36.300 handover failure types (proposal, Phase 2).

"The failure labels will follow the definitions in TS 36.300, where a too-late
handover is a radio link failure before the handover and a too-early handover
is a failure shortly after it. A radio link failure will be approximated by the
SINR staying below a threshold for a short time, and the thresholds will be
reported with a short sensitivity check."

Radio link failure (RLF), two forms:

- without `q_in_db` (Phase 2 as first run): the serving cell's SINR is below
  `q_out_db` for `rlf_steps` consecutive steps; recovery at the first step at or
  above it.
- with `q_in_db`: the T310 model of TR 36.839 (Table 5.2.1.3.1: Qout -8 dB,
  Qin -6 dB, T310 1 s, N310 = N311 = 1; Qout is checked on a 200 ms window,
  i.e. one step here, and Qin on a 100 ms window, the last half of the step when
  the simulator has fast fading). T310 starts at the first step with SINR below
  `q_out_db`, stops at a step with SINR above `q_in_db`, and the RLF happens when
  it has run for `rlf_steps` steps.

After an RLF the user re-establishes the connection on the strongest cell, which
becomes its serving cell.

Each RLF is classified with the MRO definitions of TS 36.300 (section 22.4.2),
using the last handover into the cell where the RLF happened:

- too-early: the RLF comes at most `window_steps` after a handover from cell S
  to the failing cell T, and the user re-establishes on S. Counted on edge S -> T.
- wrong-cell: as too-early, but the user re-establishes on a third cell.
  Counted on edge S -> T.
- too-late: no handover into the failing cell within `window_steps`, and the
  user re-establishes on another cell R. Counted on edge (failing cell) -> R,
  the handover that should have happened.
- coverage: the user re-establishes on the cell where the RLF happened; no
  handover setting is to blame.

TS 36.300 22.4.2.2 (Rel-19 text, checked on itecspec.com on 20.10.2026): a
too-early handover is "an RLF ... shortly after a successful handover from a
source cell to a target cell or a handover failure ... during the handover
procedure", with re-establishment in the source cell; wrong-cell is the same
with re-establishment in a third cell; too-late is an RLF "after the UE has
stayed for a long period of time in the cell", with re-establishment in a
different cell. Handover failures during the procedure are modelled in
`mro.simulator` when a `HandoverExecution` is given.
"""
from dataclasses import dataclass

FAILURE_TYPES = ("too_early", "wrong_cell", "too_late", "coverage")


@dataclass(frozen=True)
class RlfConfig:
    q_out_db: float
    rlf_steps: int
    window_steps: int
    q_in_db: float = None  # None: the first Phase 2 form; a value: the TR 36.839 T310 form

    def __post_init__(self):
        for name in ("rlf_steps", "window_steps"):
            value = getattr(self, name)
            if value < 1 or int(value) != value:
                raise ValueError(f"{name} must be a whole number of steps, at least 1")
        if self.q_in_db is not None and self.q_in_db < self.q_out_db:
            raise ValueError("q_in_db must not be below q_out_db")


class RadioLinkMonitor:
    """Radio link monitoring for one user (see the module docstring for the two forms)."""

    def __init__(self, config):
        self.config = config
        self.below = 0          # first form: consecutive steps below Qout
        self.t310 = None        # T310 form: steps T310 has run, None when stopped

    @property
    def running(self):
        """True while T310 runs (T310 form) or while the SINR is below Qout (first form)."""
        return self.t310 is not None if self.config.q_in_db is not None else self.below > 0

    def step(self, serving_sinr_db, qin_sinr_db=None):
        """Return True when this step completes a radio link failure.

        `qin_sinr_db` is the SINR checked against Qin when it is measured on a
        different window (TR 36.839: 100 ms for Qin, 200 ms for Qout); None
        uses `serving_sinr_db` for both.
        """
        c = self.config
        if qin_sinr_db is None:
            qin_sinr_db = serving_sinr_db
        if c.q_in_db is None:
            if serving_sinr_db < c.q_out_db:
                self.below += 1
            else:
                self.below = 0
            if self.below >= c.rlf_steps:
                self.below = 0
                return True
            return False
        if self.t310 is None:
            if serving_sinr_db < c.q_out_db:
                self.t310 = 0
            return False
        if qin_sinr_db > c.q_in_db:
            self.t310 = None
            return False
        self.t310 += 1
        if self.t310 >= c.rlf_steps:
            self.t310 = None
            return True
        return False

    def reset(self):
        self.below = 0
        self.t310 = None


def classify_rlf(step, failed_cell, reestablished_cell, last_handover, window_steps):
    """Failure type and the directed edge (source, target) it is counted on.

    `last_handover` is (step, source, target) of the user's latest handover, or None.
    The edge is None for coverage failures.
    """
    if last_handover is not None:
        ho_step, source, target = last_handover
        if target == failed_cell and step - ho_step <= window_steps:
            if reestablished_cell == source:
                return "too_early", (source, target)
            if reestablished_cell != target:
                return "wrong_cell", (source, target)
            return "coverage", None
    if reestablished_cell != failed_cell:
        return "too_late", (failed_cell, reestablished_cell)
    return "coverage", None
