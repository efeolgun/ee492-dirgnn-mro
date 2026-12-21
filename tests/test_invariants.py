"""Invariants of the failure definitions (definition audit, 07.12.2026, run registers R79 and R80): no current model
may make a failure type unobservable by construction, and the state-2 check follows TR 36.839's order."""
import dataclasses
import pathlib
import sys

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments"))

import failure_model as F  # noqa: E402
from mro import simulator  # noqa: E402
from mro.simulator import HandoverExecution, simulate  # noqa: E402

LARGE = "mobile-large-central-v0"


def test_current_models_refuse_a_window_up_to_t310_and_the_old_state2_order():
    channel, rlf, execution, pp = F.MODELS["dirgnn"]
    with pytest.raises(ValueError, match="longer than T310"):
        F.check_models({"x": (channel, dataclasses.replace(rlf, window_steps=rlf.rlf_steps), execution, pp)})
    with pytest.raises(ValueError, match="Definition 3"):
        F.check_models({"x": (channel, rlf, HandoverExecution(t310_triggered_counts=False), pp)})
    F.check_models()  # every model in the code passes


def test_no_handover_succeeds_while_its_source_is_below_qout(monkeypatch):
    """TR 36.839 Definition 3: a handover decided while T310 runs or on a step that triggers it is a state-2 failure."""
    channel, rlf, execution, _ = F.MODELS["dirgnn_umi_meas"]
    last, pairs, executed = {}, [], []
    real_sinr, real_step = simulator.sinr_db, simulator.HandoverDecider.step
    real_dec, real_mon = simulator.HandoverDecider.__init__, simulator.RadioLinkMonitor.__init__

    def sinr_db(*a, **k):
        last["sinr"] = real_sinr(*a, **k)
        return last["sinr"]

    def dec_init(self, *a, **k):
        real_dec(self, *a, **k)
        pairs.append(self)

    def mon_init(self, *a, **k):
        real_mon(self, *a, **k)
        pairs.pop()._monitor = self  # each monitor is made right after its user's decider

    def step(self, rx):
        out = real_step(self, rx)
        if out is not None:
            executed.append(not self._monitor.running and last["sinr"][out[0]] >= rlf.q_out_db)
        return out

    monkeypatch.setattr(simulator, "sinr_db", sinr_db)
    monkeypatch.setattr(simulator.HandoverDecider, "__init__", dec_init)
    monkeypatch.setattr(simulator.RadioLinkMonitor, "__init__", mon_init)
    monkeypatch.setattr(simulator.HandoverDecider, "step", step)
    res = simulate(LARGE, 10050, 200, cio_db=np.full((13, 13), 1.0), hys_db=3.0, channel=channel, rlf=rlf,
                   execution=execution, network_seed=100)
    assert not all(executed), "the run has no decision on a source below Qout to test"
    assert len(res.events) == sum(executed)


def test_every_failure_type_is_reachable_in_the_main_model():
    """With offsets that favour early handovers, the main rung shows each type, too-early and wrong-cell through a
    radio link failure after the handover included (impossible with a 1 s window, run register R80 d1)."""
    channel, rlf, execution, _ = F.MODELS["dirgnn_umi_meas"]
    seen = set()
    for traffic in range(10050, 10055):
        res = simulate(LARGE, traffic, 400, cio_db=np.full((13, 13), 5.0), hys_db=3.0, channel=channel, rlf=rlf,
                       execution=execution, network_seed=100)
        seen |= {(f["type"], f.get("during_handover", False)) for f in res.failures}
        seen |= {("state2", True)} if any(h["state"] == 2 for h in res.handover_failures) else set()
    assert {("too_early", False), ("wrong_cell", False), ("state2", True)} <= seen


def test_a_failure_on_the_handover_target_is_reachable():
    """A state-3 handover failure re-established on the target (hof_on_target, counted in problems) needs the
    strongest-RSRP cell below Qout. That never happens on the main rung (docs/parameter_registry.json observability
    zero_by_geometry), so it is shown on the positive control, whose interference boost separates the two orders."""
    channel, rlf, execution, _ = F.MODELS["dirgnn_pc"]
    seen = set()
    for traffic in range(10050, 10055):
        res = simulate(LARGE, traffic, 400, cio_db=np.full((13, 13), 5.0), hys_db=3.0, channel=channel, rlf=rlf,
                       execution=execution, network_seed=100)
        seen |= {(f["type"], f.get("during_handover", False)) for f in res.failures}
    assert ("coverage", True) in seen
