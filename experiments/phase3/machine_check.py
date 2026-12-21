"""Check that this machine gives bit-identical runs to the cloud machine (for sharing cached runs).

Runs four Phase 3 jobs and prints a digest of their records; compare it with the
digest printed on the other machine.  uv run python experiments/phase3/machine_check.py
"""
import hashlib
import pathlib
import pickle
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common as C  # noqa: E402
from mro.simulator import simulate  # noqa: E402

if __name__ == "__main__":
    h = hashlib.sha1()
    for t, cio in ((10000, 0.0), (10001, 3.0), (20000, 0.0), (20001, -2.0)):
        net = t // 100
        res = simulate(C.LARGE, t, C.STEPS, cio_db=np.full((13, 13), cio), hys_db=2.5, ttt_steps=0, channel=C.CHANNEL,
                       rlf=C.RLF, execution=C.EXECUTION, network_seed=net)
        rec = C.record(C.LARGE, net, t, 2.5, 0, np.full((13, 13), cio), res)
        h.update(pickle.dumps({k: rec["counts"][k].tobytes() for k in sorted(rec["counts"])}))
        h.update(rec["failures"].tobytes())
        h.update(np.array([e["rx_new_dbm"] for e in res.events]).tobytes())
        print(t, len(res.events), len(res.failures), flush=True)
    print("digest", h.hexdigest())
