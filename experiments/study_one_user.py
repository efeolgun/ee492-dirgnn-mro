"""Follow one user through the Phase 2 simulator, step by step (a script to read and study).

`mro.simulator.simulate` does the steps below for all users at once. This
script writes them out for a single user with the same building blocks, prints
what happens, and at the end checks that it got the same handovers and
failures as `simulate`, so the walk-through is the real thing, not a sketch.

One step (200 ms) for the user:
1. Received power from every cell: 30 dBm minus Hata path loss (distance in km)
   minus the shadowing of that cell at the user's position (mro/radio.py,
   mro/shadowing.py).
2. SINR of every cell under full load, Eq. 4: that cell's power over the sum of
   all other cells' powers plus noise.
3. L3 filter, Eq. 3: F_t = (1 - a) F_(t-1) + a M_t with a = 1 / 2^(k/4), k = 4
   (mro/l3filter.py). Handover decisions use the filtered SINR.
4. A3 with CIO, Eq. 1: neighbour n is better if
       F_n + CIO(serving, n) - Hys > F_serving   (Off = 0)
   and the handover happens once this has held for TTT + 1 steps
   (mro/handover.py).
5. Radio link failure: the unfiltered serving SINR below Qout = -8 dB for 5
   steps in a row (mro/labels.py). The user then re-establishes on the
   strongest cell and the failure gets a TS 36.300 type:
     too-late:   no handover in the last 5 steps, re-establishes on another cell;
     too-early:  handover S -> T in the last 5 steps, re-establishes on S;
     wrong-cell: handover S -> T in the last 5 steps, re-establishes on a third cell;
     coverage:   re-establishes on the cell that failed.
6. mobile-env moves the user (random waypoint) and the next step starts.

Run from the repository root (defaults: seed 42, CIO -3 dB on all pairs,
Hys 3 dB, TTT 600 ms, the first user with a too-late failure):
    uv run python experiments/study_one_user.py
    uv run python experiments/study_one_user.py --user 7 --cio -3 --every-step
"""
import argparse
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments"))

from mro.handover import HandoverDecider  # noqa: E402
from mro.l3filter import L3Filter  # noqa: E402
from mro.labels import RadioLinkMonitor, classify_rlf  # noqa: E402
from mro.qoffset import round_cio_matrix  # noqa: E402
from mro.radio import noise_dbm, received_power_dbm, sinr_db  # noqa: E402
from mro.shadowing import ShadowingMap  # noqa: E402
from mro.simulator import advance, make_env, simulate, vehicle_users  # noqa: E402
from phase2_sweep import CHANNEL, ENV, N, RLF, STEPS  # noqa: E402


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--cio", type=float, default=-3.0, help="CIO on all pairs, dB")
    parser.add_argument("--hys", type=float, default=3.0)
    parser.add_argument("--ttt", type=int, default=3, help="time-to-trigger in steps of 200 ms")
    parser.add_argument("--user", type=int, default=None)
    parser.add_argument("--every-step", action="store_true", help="print every step, not only the ones near an event")
    args = parser.parse_args()

    cio = round_cio_matrix(np.full((N, N), args.cio))  # Q-OffsetRange values, diagonal 0
    reference = simulate(ENV, args.seed, STEPS, cio_db=cio, hys_db=args.hys, ttt_steps=args.ttt,
                         channel=CHANNEL, rlf=RLF)
    user = args.user
    if user is None:
        late = [f["ue_id"] for f in reference.failures if f["type"] == "too_late"]
        user = late[0] if late else 0

    # The same set-up as simulate(): environment, one shadowing map per cell, speeds.
    env = make_env(ENV, args.seed, CHANNEL.whole_map, STEPS)
    core = env.unwrapped
    stations = sorted(core.stations.values(), key=lambda b: b.bs_id)
    shadowing = ShadowingMap(core.width, core.height, N, CHANNEL.shadowing_std_db, CHANNEL.shadowing_dcorr_m, args.seed)
    vehicles = vehicle_users(core.NUM_USERS, CHANNEL.vehicle_share, args.seed)
    for other in core.users.values():  # every user moves, as in simulate(); speeds in map units per step
        speed = CHANNEL.vehicle_speed_mps if other.ue_id in vehicles else CHANNEL.pedestrian_speed_mps
        other.velocity = speed * CHANNEL.step_s
    vehicle = user in vehicles
    ue = core.users[user]

    decider = HandoverDecider(cio, args.hys, 0.0, args.ttt)
    l3 = L3Filter(CHANNEL.filter_k)
    monitor = RadioLinkMonitor(RLF)
    last_handover = None
    events, failures, lines = [], [], []
    print(f"User {user} ({'vehicle, 30 km/h' if vehicle else 'pedestrian, 1.5 m/s'}), seed {args.seed}, "
          f"CIO {args.cio:+g} dB on all pairs, Hys {args.hys:g} dB, TTT {args.ttt * 200} ms\n")
    print(" time   step  position     serving  SINR (raw / filtered)   best neighbour (filtered)  A3 margin  held  event")
    for step in range(STEPS):
        rx = received_power_dbm(core, stations, ue, CHANNEL.pathloss, shadowing.values_db(ue.x, ue.y))  # 1.
        sinr = sinr_db(rx, noise_dbm(ue))                                                              # 2.
        filtered = l3.step(sinr)                                                                       # 3.
        before = decider.serving
        handover = decider.step(filtered)                                                              # 4.
        note = ""
        if handover is not None:
            p, target, margin = handover
            events.append((step, p, target))
            last_handover = (step, p, target)
            monitor.reset()
            note = f"HANDOVER {p} -> {target}"
        if monitor.step(sinr[decider.serving]):                                                        # 5.
            failed, reest = decider.serving, int(np.argmax(rx))
            kind, _ = classify_rlf(step, failed, reest, last_handover, RLF.window_steps)
            failures.append((step, failed, reest, kind))
            decider.reestablish(reest)
            last_handover = None
            note = f"RLF on {failed}, re-established on {reest}: {kind.upper()}"
        s = before if before is not None else decider.serving
        others = [n for n in range(N) if n != s]
        n = max(others, key=lambda m: filtered[m])
        margin = filtered[n] + cio[s, n] - args.hys - filtered[s]
        lines.append((step, f"{step * 0.2:5.1f}s {step:4d}  ({ue.x:5.1f},{ue.y:5.1f})  {s:5d}   "
                            f"{sinr[s]:6.1f} / {filtered[s]:6.1f} dB      cell {n:2d} at {filtered[n]:6.1f} dB    "
                            f"{margin:+6.1f} dB  {decider.held[n] if handover is None else '-':>4}  {note}", note))
        if advance(core):                                                                              # 6.
            break
    env.close()

    near = {st for st, _, note in lines if note for st in range(st - 6, st + 3)}
    for st, text, _ in lines:
        if args.every_step or st in near:
            print(text)
    print("\n(A3 margin = filtered best neighbour + CIO - Hys - filtered serving, before the step's decision;"
          " a handover needs it above 0 for TTT + 1 steps. 'held' counts those steps.)")

    ref_events = [(e["step"], e["from_bs"], e["to_bs"]) for e in reference.events if e["ue_id"] == user]
    ref_failures = [(f["step"], f["failed_bs"], f["reestablished_bs"], f["type"])
                    for f in reference.failures if f["ue_id"] == user]
    same = ref_events == events and ref_failures == failures
    print(f"\n{len(events)} handovers and {len(failures)} radio link failures; "
          f"same as mro.simulator.simulate: {same}")
    if not same:
        sys.exit(1)


if __name__ == "__main__":
    main()
