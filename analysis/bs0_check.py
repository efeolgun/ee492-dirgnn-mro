"""Check where the prototype's handovers involving BS 0 come from.

Runs the prototype's baseline simulation (iteration 0, all-zero CIO) with the
README's large-environment settings and compares each logged handover with the
UE's real serving cell. The prototype logs a UE with no connection as being on
BS 0, so a logged handover can be:
  - real:       connected to from_bs before and to to_bs after
  - disconnect: connected before, no connection after (logged as -> BS 0)
  - reconnect:  no connection before (logged as BS 0 ->), connected after
The prototype code is used unchanged; two of its functions are wrapped to
record the real serving cell.
"""
import collections
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np

import prototype.recursive_gnn_cio_optimization as proto

README_LARGE = [
    "--output-dir", "/dev/null", "--env-name", "mobile-large-central-v0",
    "--num-episodes", "1", "--max-steps", "80", "--iterations", "5",
    "--min-train-graphs", "10", "--epochs-per-iteration", "3",
    "--hidden-dim", "16", "--num-layers", "2", "--batch-size", "16",
    "--parameter-preset", "auto", "--fixed-scenario", "--device", "cpu",
]

step_serving = {}      # ue_id -> real serving bs (None if unconnected), this step
true_prev = {}         # ue_id -> real serving bs at the UE's previous active step
multi_conn = [0]       # UE-steps connected to more than one BS
ue_steps = [0]
unconnected = [0]
rows = []

orig_get_serving_bs = proto.get_serving_bs
orig_detect = proto.detect_scaled_step_events
orig_action = proto.build_a3_action_for_ue
step_action = {}       # ue_id -> category of the action taken this step
unconn_reach = collections.Counter()   # unconnected UE-steps by what they could reach
ever_connected = set()
all_ues = set()


def build_a3_action_for_ue(ue, stations_sorted, core, *args, **kwargs):
    action = orig_action(ue, stations_sorted, core, *args, **kwargs)
    connected = [bs for bs in stations_sorted if ue in core.connections.get(bs, set())]
    if not connected:
        cat = "no connection: connect BS 0"
    else:
        serving = max(connected, key=lambda bs: float(core.channel.snr(bs, ue)))
        cat = "no A3 candidate: toggles serving off" if action == serving.bs_id + 1 else "A3 target"
    step_action[ue.ue_id] = cat
    return action


def get_serving_bs(core, ue, stations_sorted):
    result = orig_get_serving_bs(core, ue, stations_sorted)
    step_serving[ue.ue_id] = result
    n_conn = sum(ue in core.connections.get(bs, set()) for bs in stations_sorted)
    ue_steps[0] += 1
    unconnected[0] += n_conn == 0
    all_ues.add(ue.ue_id)
    if n_conn:
        ever_connected.add(ue.ue_id)
    else:
        bs0 = core.check_connectivity(stations_sorted[0], ue)
        other = any(core.check_connectivity(bs, ue) for bs in stations_sorted[1:])
        unconn_reach[("BS 0 reachable" if bs0 else "BS 0 not reachable",
                      "another BS reachable" if other else "no other BS reachable")] += 1
    multi_conn[0] += n_conn > 1
    return result


def detect(core, stations_sorted, previous_bs, current_bs, *args, **kwargs):
    events = orig_detect(core, stations_sorted, previous_bs, current_bs, *args, **kwargs)
    for ev in events:
        before = true_prev.get(ev["ue_id"])
        after = step_serving[ev["ue_id"]]
        if before is not None and after is not None:
            kind = "real"
        elif before is not None:
            kind = "disconnect"
        elif after is not None:
            kind = "reconnect"
        else:
            kind = "impossible"
        rows.append((ev["from_bs"], ev["to_bs"], kind, ev["is_failure"], ev["ho_type"],
                     step_action.get(ev["ue_id"], "inactive"), ev["ue_id"]))
    for ue_id in current_bs:
        true_prev[ue_id] = step_serving[ue_id]
    step_serving.clear()
    step_action.clear()
    return events


proto.get_serving_bs = get_serving_bs
proto.build_a3_action_for_ue = build_a3_action_for_ue
proto.detect_scaled_step_events = detect

sys.argv = ["bs0_check"] + README_LARGE
args = proto.parse_args()
num_stations = proto.detect_num_stations(args.env_name, args.num_stations)
_, _, _, events, _, stats = proto.simulate_with_cio(np.zeros((num_stations, num_stations)), args, 0)

n = len(rows)
print(f"logged handovers: {n} (prototype stats: {stats['handover_count']}, failures {stats.get('failure_count')})")
print(f"UE-steps: {ue_steps[0]}, unconnected: {unconnected[0]} ({unconnected[0] / ue_steps[0]:.1%}), "
      f"connected to >1 BS: {multi_conn[0]}")
to0 = sum(r[1] == 0 for r in rows)
from0 = sum(r[0] == 0 for r in rows)
either = sum(r[0] == 0 or r[1] == 0 for r in rows)
print(f"to BS 0: {to0}, from BS 0: {from0}, involving BS 0: {either} ({either / n:.1%})")
kinds = collections.Counter(r[2] for r in rows)
print("by kind:", dict(kinds))
for direction, sel in [("to BS 0", lambda r: r[1] == 0), ("from BS 0", lambda r: r[0] == 0),
                       ("not involving BS 0", lambda r: r[0] != 0 and r[1] != 0)]:
    sub = [r for r in rows if sel(r)]
    print(f"  {direction}: {len(sub)} ->", dict(collections.Counter(r[2] for r in sub)))
real0 = [r for r in rows if r[2] == "real" and (r[0] == 0 or r[1] == 0)]
print(f"real handovers involving BS 0: {len(real0)}")
fail_by_kind = collections.Counter(r[2] for r in rows if r[3])
print(f"failures: {sum(r[3] for r in rows)} ->", dict(fail_by_kind))
print("unconnected UE-steps by reachability:", dict(unconn_reach))
print(f"UEs never connected in the episode: {len(all_ues - ever_connected)} of {len(all_ues)}")
for direction, sel in [("to BS 0", lambda r: r[1] == 0), ("from BS 0", lambda r: r[0] == 0),
                       ("not involving BS 0", lambda r: r[0] != 0 and r[1] != 0)]:
    sub = [r for r in rows if sel(r)]
    print(f"  action behind {direction}:", dict(collections.Counter(r[5] for r in sub)))
last = {}
cycle = 0
for r in rows:
    prev = last.get(r[6])
    if r[1] == 0 and prev is not None and prev[0] == 0 and prev[1] == r[0]:
        cycle += 1
    last[r[6]] = r
print(f"handovers X -> BS 0 whose previous handover for that user was BS 0 -> X: {cycle} of {to0}")
