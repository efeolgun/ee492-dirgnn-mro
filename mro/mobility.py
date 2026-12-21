"""Mobility options: random waypoint with hotspots (`ChannelConfig.hotspot_count`), one-way flow
(`ChannelConfig.flow_share`) and TR 36.839's straight-line movement with bouncing (`ChannelConfig.mobility`).

mobile-env's random waypoint draws every waypoint uniformly on the map. Here a share of the waypoints (and of the
start points) falls in a disc around one of the network's hotspot centres, so the cells near a hotspot serve more
users. This is the clustered UE dropping of 3GPP heterogeneous-network evaluations applied to moving users
[my choice of form: TR 36.814's clustered dropping places static users; here it shapes the waypoints].
The centres belong to the network (drawn from the network seed), the waypoints to the traffic (traffic seed).
The mode "start" puts only the start points in the discs (a crowd that disperses, e.g. leaving a venue), "waypoints"
only the waypoints (users gathering there from a uniform start); "both" keeps the density uneven throughout.

One-way flow is a probe, not a 3GPP model: a share of the users walk round the map centre, all in the network's
direction (clockwise or not), like traffic on a one-way ring road, so every border they cross is crossed one way.
It tests whether a direction difference in the mobility alone, with the radio the same both ways, gives directed
offsets room to beat a common one. The other users keep the random waypoint.

Bouncing follows TR 36.839 5.4.4: "the UE will randomly select a direction and move in straight line at a constant
speed"; at the simulation border "it will bounce back with a random angle". The TR's border is a circle round at
least one tier of macro sites; here it is the map edge [my choice: the layouts are rectangles], and the random
angle is uniform over the directions into the map [my reading].
"""
import numpy as np

HOTSPOT_MODES = ("both", "start", "waypoints")
HOTSPOT_STREAM, WAYPOINT_STREAM, FLOW_STREAM, FLOW_USER_STREAM, BOUNCE_STREAM = 901, 902, 903, 904, 905


class HotspotWaypoints:
    """Random waypoint where each waypoint is, with probability `share`, uniform in a disc of `radius_m` around
    one of `count` centres (uniform in the middle 60 % of the map), otherwise uniform on the map; `mode` says which
    points (start, waypoints or both) may fall in the discs."""

    def __init__(self, width, height, count, radius_m, share, network_seed, traffic_seed, mode="both"):
        self.width, self.height, self.radius, self.share, self.mode = width, height, radius_m, share, mode
        self.centres = np.random.default_rng([HOTSPOT_STREAM, network_seed]).uniform(0.2, 0.8, (count, 2)) * [width,
                                                                                                             height]
        self.rng = np.random.default_rng([WAYPOINT_STREAM, traffic_seed])
        self.waypoints = {}

    def start(self):
        """A start point (in a disc only in the modes "both" and "start")."""
        return self.point(self.mode != "waypoints")

    def point(self, hot=True):
        if hot and self.rng.random() < self.share:
            centre = self.centres[self.rng.integers(len(self.centres))]
            r, a = self.radius * np.sqrt(self.rng.random()), self.rng.uniform(0.0, 2.0 * np.pi)
            return tuple(np.clip(centre + r * np.array([np.cos(a), np.sin(a)]), 0.0, [self.width, self.height]))
        return (self.rng.uniform(0.0, self.width), self.rng.uniform(0.0, self.height))

    def move(self, ue):
        """Next position of `ue`: one step of `ue.velocity` towards its waypoint (a new one once reached)."""
        if ue.ue_id not in self.waypoints:
            self.waypoints[ue.ue_id] = self.point(self.mode != "start")
        p, q = np.array([ue.x, ue.y]), np.array(self.waypoints[ue.ue_id])
        if np.linalg.norm(q - p) <= ue.velocity:
            return tuple(self.waypoints.pop(ue.ue_id))
        return tuple(p + ue.velocity * (q - p) / np.linalg.norm(q - p))


class OneWayRing:
    """A share `share` of the users (drawn from the traffic seed) start on a circle round the map centre, radius
    uniform on `radii` x half the shorter side, and walk round it in the network's direction; `base` moves the rest."""

    def __init__(self, width, height, share, radii, base, network_seed, traffic_seed):
        self.centre, self.half = np.array([width, height]) / 2.0, min(width, height) / 2.0
        self.share, self.radii, self.base = share, radii, base
        self.sign = 1.0 if np.random.default_rng([FLOW_STREAM, network_seed]).random() < 0.5 else -1.0
        self.rng = np.random.default_rng([FLOW_USER_STREAM, traffic_seed])
        self.flow = set()

    def place(self, ue):
        """Put `ue` on its circle if it is a flow user (keeps the base start point otherwise)."""
        if self.rng.random() < self.share:
            r, a = self.half * self.rng.uniform(*self.radii), self.rng.uniform(0.0, 2.0 * np.pi)
            ue.x, ue.y = tuple(self.centre + r * np.array([np.cos(a), np.sin(a)]))
            self.flow.add(ue.ue_id)

    def move(self, ue):
        if ue.ue_id not in self.flow:
            return self.base.move(ue)
        d = np.array([ue.x, ue.y]) - self.centre
        r = np.hypot(*d)
        a = np.arctan2(d[1], d[0]) + self.sign * ue.velocity / r
        return tuple(self.centre + r * np.array([np.cos(a), np.sin(a)]))


class StraightBounce:
    """Straight lines at constant speed in a random direction; at the map edge, a new direction uniform over the
    half-plane into the map (TR 36.839 5.4.4 bouncing, on the map rectangle)."""

    def __init__(self, width, height, traffic_seed):
        self.size = np.array([width, height], dtype=float)
        self.rng = np.random.default_rng([BOUNCE_STREAM, traffic_seed])
        self.heading = {}

    def move(self, ue):
        if ue.ue_id not in self.heading:
            self.heading[ue.ue_id] = self.rng.uniform(0.0, 2.0 * np.pi)
        a = self.heading[ue.ue_id]
        q = np.array([ue.x, ue.y]) + ue.velocity * np.array([np.cos(a), np.sin(a)])
        inward = (q < 0.0).astype(float) - (q > self.size).astype(float)
        if inward.any():
            q = np.clip(q, 0.0, self.size)
            self.heading[ue.ue_id] = np.arctan2(inward[1], inward[0]) + self.rng.uniform(-np.pi / 2, np.pi / 2)
        return tuple(q)
