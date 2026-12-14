"""Exact primary-domain checks for SA21-A20's external support map.

Faithfulness means primitive-disjunction detection, not injectivity.
Normalization includes both covering and point separation. Full faithfulness
is tested on every admitted figure. No larger magazine suite is run here.
"""
import argparse
from datetime import datetime, timezone
import hashlib
from itertools import product
import json
from pathlib import Path


def run():
    objects = ("a", "b")
    incidence = {(x, x) for x in objects}
    refinement = incidence | {("a", "b")}
    disjunction = set()
    down = {x: frozenset(y for y in objects if (y, x) in incidence) for x in objects}
    compatible = {(x, y) for x, y in product(objects, repeat=2)
                  if all((u, v) in disjunction for u in down[x] - down[y]
                         for v in down[y] - down[x])}
    subsets = tuple(frozenset(objects[i] for i in range(2) if mask >> i & 1)
                    for mask in range(4))
    figures = tuple(a for a in subsets
                    if all(down[x] <= a for x in a)
                    and all((x, y) in compatible for x, y in product(a, repeat=2)))
    assert set(figures) == {frozenset(), frozenset(("a",)), frozenset(("b",))}
    for x, y, z in product(objects, repeat=3):
        assert not ((x, y) in refinement and (y, z) in refinement) or (x, z) in refinement
    # The source additionally observes intrinsic magazine faithfulness.
    for x, y in product(objects, repeat=2):
        common_internal = any((z, x) in refinement and (z, y) in refinement for z in objects)
        assert ((x, y) in disjunction) == (not common_internal)

    def polar(a):
        return frozenset(z for z in objects if all((z, x) in disjunction for x in a))

    closed = tuple(a for a in subsets if polar(polar(a)) == a)
    assert set(closed) == {frozenset(), frozenset(objects)}
    cases = [
        ("stated_two_point_map", frozenset(("p", "q")),
         {"a": frozenset(("p",)), "b": frozenset(("p", "q"))}, False),
        ("constant_singleton_calibration", frozenset(("p",)),
         {"a": frozenset(("p",)), "b": frozenset(("p",))}, True),
    ]
    results = []
    for name, ambient, support, expected_full in cases:
        boundary = {x: frozenset().union(*(support[y] for y in down[x] if y != x))
                    for x in objects}
        opened = {x: support[x] - boundary[x] for x in objects}
        assert all(boundary[x] == frozenset() and opened[x] == support[x] for x in objects)
        # All four primary conditions, including all three refinement pairs.
        assert all(support[x] <= support[y] for x, y in refinement)
        assert all(not opened[x] & opened[y] for x, y in disjunction)
        assert all(opened[x] for x in objects)
        assert all(support[x] == frozenset().union(*(opened[y] for y in down[x]))
                   for x in objects)
        faithful = all(((x, y) in disjunction) == (not opened[x] & opened[y])
                       for x, y in product(objects, repeat=2))
        covers = frozenset().union(*support.values()) == ambient
        separates = all(any((p in support[x]) != (q in support[x]) for x in objects)
                        for p, q in product(ambient, repeat=2) if p != q)
        assert faithful and covers and separates

        def image(a):
            return frozenset().union(*(opened[x] for x in a))

        tests = []
        for f in figures:
            left = image(polar(f))
            right = ambient - frozenset().union(*(support[x] for x in f))
            tests.append(dict(figure=sorted(f), left=sorted(left), right=sorted(right),
                              equality=left == right))
        full = all(test["equality"] for test in tests)
        assert full == expected_full
        if not full:
            failed = [test for test in tests if not test["equality"]]
            assert failed == [dict(figure=["a"], left=[], right=["q"], equality=False)]
            assert image(polar(polar(frozenset(("a",))))) != opened["a"]
        results.append(dict(name=name, ambient=sorted(ambient), faithful=faithful,
                            normalized_cover=covers, normalized_point_separation=separates,
                            assignment_injective=len(set(support.values())) == len(objects),
                            fully_faithful=full, figure_tests=tests))
    return dict(result="PASS", scope="Exact two-object model; target map and constant-singleton calibration",
                figures=[sorted(f) for f in figures], internal_closed_sets=[sorted(c) for c in closed],
                support_assignments=len(cases), faithful_ordered_pairs=4 * len(cases),
                full_faithfulness_figure_inputs=len(figures) * len(cases), cases=results,
                imports_or_executes_original_code=False)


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
                                            "support_assignments", "faithful_ordered_pairs",
                                            "full_faithfulness_figure_inputs")}))
