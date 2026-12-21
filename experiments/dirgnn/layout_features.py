"""R53 step 1: are the Dir-GNN's edge features on the same scale on the 13-cell and the 7-cell layout?

Run from the repository root:
    uv run python experiments/dirgnn/layout_features.py --model dirgnn_pc --graph full --features rsrq
Per layout, the W = 0 runs of the graph's observation traffic (+ 80..84) on the layout's test networks (13 cells:
100-109, 7 cells: 300-309): every edge with at least one crossing, its features of mro.dirgnn.sample.edge_features
(crossings f, f over the source's exits, mean crossing speed) and, with --features rsrq, its mean crossing SINR. The CIO
columns are 0 at W = 0 and are left out (edges without a crossing too: their share differs with the cell count;
pre-run reading of the rule, review 09.12.2026, crossed / total edges reported). The node features
(mro.dirgnn.sample.NODE_FEATURES) of every cell enter the rule too (review P1: load is a served share and scales about
1 / N). Per feature the median on each layout and the ratio 7 / 13; the run register's rule (R53, 07.12.2026): every
ratio in [0.5, 2], else "feature scale dependent" and the transfer is not run. A ratio of two medians of different sign
fails. Also reported (review P5): per layout the share of graph edges with a boosted endpoint (a cell with
interference weight > 1). Writes experiments/results/<model>/.../layout_features.json (the 13-cell results folder).
"""
import argparse
import json

import numpy as np

import data as D
from data import C
from mro.dirgnn.sample import NODE_FEATURES
from mro.simulator import simulate

EDGE = ("crossings", "crossing_share", "crossing_speed")
LOW, HIGH = 0.5, 2.0


def boosted_edge_share(g, net):
    """Share of the graph's edges with at least one boosted endpoint (interference weight > 1) in network `net`."""
    w = simulate(D.ENV, C.obs_traffic(net, 1)[0], 0, channel=C.CHANNEL, network_seed=net).interference_weight
    boosted = np.asarray(w) > 1
    return float(np.mean(boosted[g[0]] | boosted[g[1]]))


def layout_values(model, graph, features, layout):
    """Edge and node feature rows of the layout's W = 0 observation runs (edges with a crossing only), the number of
    edges seen, and the mean share of edges with a boosted endpoint over the layout's test networks."""
    D.setup(model, graph, features, layout=layout)
    edges, nodes, total, boost = [], [], 0, []
    for net in D.TEST_NETS:
        g = D.graph(net)
        boost.append(boosted_edge_share(np.asarray(g), net))
        for rec in C.runs(C.jobs_for(D.ENV, net, C.obs_traffic(net, 5), D.HYS_DB, D.TTT, np.zeros((D.N, D.N)))):
            s = D.sample(rec, g)
            crossed = s.edge_attr[:, 2] > 0
            total += len(crossed)
            edges.append(s.edge_attr[crossed][:, 2:])
            nodes.append(np.asarray(s.x))
    names = EDGE + (("crossing_sinr_db",) if features == "rsrq" else ())
    return names, np.concatenate(edges), np.concatenate(nodes), D.RESULTS, total, float(np.mean(boost))


def ratio_row(a, b):
    """Medians of a (13 cells) and b (7 cells), their ratio b / a and whether it is in [LOW, HIGH]."""
    m13, m7 = float(np.median(a)), float(np.median(b))
    if m13 == 0 and m7 == 0:
        return {"median_13": m13, "median_7": m7, "ratio": None, "pass": True}
    if m13 == 0 or m7 == 0 or np.sign(m13) != np.sign(m7):
        return {"median_13": m13, "median_7": m7, "ratio": None, "pass": False}
    r = m7 / m13
    return {"median_13": m13, "median_7": m7, "ratio": r, "pass": bool(LOW <= r <= HIGH)}


def main():
    p = argparse.ArgumentParser()
    D.add_arguments(p)
    args = p.parse_args()
    # setup() configures the run harness, which is only possible before its worker pool starts: the 13-cell runs
    # (the model's training observations) come from the cache, so they go first and the 7-cell ones may simulate
    names, e13, n13, results, t13, b13 = layout_values(args.model, args.graph, args.features, "large")
    _, e7, n7, _, t7, b7 = layout_values(args.model, args.graph, args.features, "medium")
    assert n13.shape[1] == len(NODE_FEATURES)
    edge = {name: ratio_row(e13[:, k], e7[:, k]) for k, name in enumerate(names)}
    node = {name: ratio_row(n13[:, k], n7[:, k]) for k, name in enumerate(NODE_FEATURES)}
    out = {"model": args.model, "graph": args.graph, "features": args.features, "rule": [LOW, HIGH],
           "edges_with_crossing": {"13": len(e13), "7": len(e7)}, "edges_seen": {"13": t13, "7": t7},
           "boosted_endpoint_edge_share": {"13": b13, "7": b7}, "edge": edge, "node": node,
           "pass": all(r["pass"] for r in (*edge.values(), *node.values()))}
    (results / "layout_features.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
