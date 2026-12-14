"""Definition-based controls for the finite cograph/support proposition.

No graph enumeration theorem is claimed.  The finite models are calibration
cases for empty inputs, union/join, a nonorthomodular path, and the five-point
Boolean noncograph.  The general theorem is proved symbolically in the text.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from functools import lru_cache
import hashlib
from itertools import combinations, product
import json
from pathlib import Path


def subsets(vertices):
    vertices = tuple(vertices)
    return tuple(frozenset(vertices[i] for i in range(len(vertices)) if k >> i & 1)
                 for k in range(1 << len(vertices)))


def ortholattice(vertices, edges):
    vertices = frozenset(vertices)
    edges = frozenset(frozenset(e) for e in edges)
    assert all(len(e) == 2 and e <= vertices for e in edges)

    def polar(a):
        return frozenset(x for x in vertices
                         if all(frozenset((x, y)) in edges for y in a))

    def close(a):
        return polar(polar(a))

    all_sets = subsets(sorted(vertices))
    closed = tuple(a for a in all_sets if close(a) == a)
    assert frozenset() in closed and vertices in closed
    for a in all_sets:
        assert a <= close(a) and close(close(a)) == close(a)
        assert polar(polar(polar(a))) == polar(a)
    for a, b in product(closed, repeat=2):
        meet, join = a & b, close(a | b)
        assert meet in closed and join in closed
        assert all(not (c <= a and c <= b) or c <= meet for c in closed)
        assert all(not (a <= c and b <= c) or join <= c for c in closed)
        assert a & polar(a) == frozenset()
        assert close(a | polar(a)) == vertices
    comparable = [(a, b) for a, b in product(closed, repeat=2) if a <= b]
    failures = [(a, b) for a, b in comparable if close(a | (b & polar(a))) != b]
    return polar, close, closed, comparable, failures


def cograph_by_definition(vertices, edges):
    edges = frozenset(frozenset(e) for e in edges)

    @lru_cache(None)
    def generated(part):
        if len(part) <= 1:
            return True
        for left in subsets(sorted(part)):
            right = part - left
            if not left or not right:
                continue
            cross = [frozenset((x, y)) in edges for x in left for y in right]
            if (all(cross) or not any(cross)) and generated(left) and generated(right):
                return True
        return False

    return generated(frozenset(vertices))


def run():
    # Expected classifications are checked from all subset polars and the
    # recursive graph definition, not read from a library classifier.
    models = [
        ("empty", (), (), True, True),
        ("singleton", (0,), (), True, True),
        ("edge", (0, 1), ((0, 1),), True, True),
        ("two_isolated", (0, 1), (), True, True),
        ("two_disjoint_edges", tuple(range(4)), ((0, 1), (2, 3)), True, True),
        ("join_of_two_edgeless_pairs", tuple(range(4)),
         ((0, 2), (0, 3), (1, 2), (1, 3)), True, True),
        ("path4", tuple(range(4)), ((0, 1), (1, 2), (2, 3)), False, False),
    ]
    labels = ("u", "v", "w", "r", "s")
    covers = {("u", "v"), ("v", "w"), ("r", "w"), ("u", "s")}
    order = set(covers)
    while True:
        larger = order | {(a, d) for a, b in order for c, d in order if b == c}
        if larger == order:
            break
        order = larger
    assert order == covers | {("u", "w")}
    assert all((x, x) not in order for x in labels)
    for x, y, z in product(labels, repeat=3):
        assert not ((x, y) in order and (y, z) in order) or (x, z) in order
        assert not ((x, y) in order and (y, x) in order)
    edges = tuple(sorted(order))
    models.append(("five_point_Boolean_noncograph", labels, edges, False, True))
    summaries = []
    bull = None
    for name, vertices, graph_edges, expected_cograph, expected_om in models:
        p, cl, closed, comparable, failures = ortholattice(vertices, graph_edges)
        cg = cograph_by_definition(vertices, graph_edges)
        assert cg == expected_cograph and (not failures) == expected_om
        summaries.append(dict(name=name, vertices=len(vertices), subsets=1 << len(vertices),
                              closed_sets=len(closed), comparable_pairs=len(comparable),
                              cograph=cg, orthomodular=not failures,
                              orthomodular_failure=[sorted(x) for x in failures[0]]
                              if failures else None))
        if name == "five_point_Boolean_noncograph":
            bull = p, cl, closed
    polar, close, closed = bull
    base = frozenset((1, 2, 3))
    support = {"u": frozenset((1,)), "v": frozenset((2,)), "w": frozenset((3,)),
               "r": frozenset((1, 2)), "s": frozenset((2, 3))}
    edge_sets = set(map(frozenset, edges))
    for x, y in product(labels, repeat=2):
        assert (frozenset((x, y)) in edge_sets) == (not support[x] & support[y])

    def h(t):
        return frozenset(x for x in labels if support[x] <= t)

    def w(a):
        return frozenset().union(*(support[x] for x in a))

    domain = subsets(sorted(base))
    assert set(map(h, domain)) == set(closed) and len(closed) == 8
    for a in subsets(labels):
        assert polar(a) == h(base - w(a)) and close(a) == h(w(a))
    for t in domain:
        assert w(h(t)) == t and polar(h(t)) == h(base - t)
    for t, u in product(domain, repeat=2):
        assert h(t) & h(u) == h(t & u)
        assert close(h(t) | h(u)) == h(t | u)
        assert (h(t) <= h(u)) == (t <= u)
    path = ("r", "w", "u", "s")
    for i, j in combinations(range(4), 2):
        assert (frozenset((path[i], path[j])) in edge_sets) == (j == i + 1)
    return dict(result="PASS", scope="Eight selected definition-based models; no graph census",
                models=summaries, total_subset_inputs=sum(x["subsets"] for x in summaries),
                total_comparable_pairs=sum(x["comparable_pairs"] for x in summaries),
                five_point_strict_order=sorted(order), induced_path=path,
                five_point_closed_sets=[sorted(x) for x in closed],
                Boolean_operation_pairs=len(domain) ** 2,
                source_code_or_certificate_used=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--executor", required=True)
    parser.add_argument("--exposure", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = datetime.now(timezone.utc).isoformat()
    result = run()
    result.update(executor=args.executor, exposure=args.exposure, started_at=started,
                  completed_at=datetime.now(timezone.utc).isoformat(),
                  program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("result", "started_at", "completed_at",
                                            "total_subset_inputs", "total_comparable_pairs",
                                            "Boolean_operation_pairs")}))
