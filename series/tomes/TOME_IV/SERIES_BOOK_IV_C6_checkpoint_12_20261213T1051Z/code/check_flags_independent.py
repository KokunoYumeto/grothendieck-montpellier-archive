#!/usr/bin/env python3
"""Independent finite controls for the flags chapter.

Construct simplicial flags from vertex subsets, with no imported chapter checker.
Check the literal residual bijections, their orthogonality formulation, and
suspension links. These finite checks do not certify the topology theorem.
"""
import itertools
import json
from pathlib import Path


def faces(facets):
    return {frozenset(c) for f in facets for k in range(1, len(f) + 1)
            for c in itertools.combinations(f, k)}


def orbits(items, operators):
    todo = set(items)
    result = []
    while todo:
        seed = min(todo)
        seen, stack = {seed}, [seed]
        while stack:
            p = stack.pop()
            for op in operators:
                q = op[p]
                if q not in seen:
                    seen.add(q)
                    stack.append(q)
        todo.difference_update(seen)
        result.append(frozenset(seen))
    return result


def permutation_flags(facets):
    facets = {tuple(sorted(f)) for f in facets}
    dimension = len(next(iter(facets))) - 1
    flags = sorted(p for f in facets for p in itertools.permutations(f))
    lookup = {p: i for i, p in enumerate(flags)}
    by_ridge = {}
    for f in facets:
        for ridge in itertools.combinations(f, dimension):
            by_ridge.setdefault(frozenset(ridge), []).append(f)
    assert all(len(v) == 2 for v in by_ridge.values())
    operators = []
    for k in range(dimension + 1):
        op = []
        for flag in flags:
            q = list(flag)
            if k < dimension:
                q[k], q[k + 1] = q[k + 1], q[k]
            else:
                candidates = by_ridge[frozenset(flag[:-1])]
                other = next(f for f in candidates if frozenset(f) != frozenset(flag))
                q[-1] = next(v for v in other if v not in flag[:-1])
            op.append(lookup[tuple(q)])
        operators.append(op)
    return flags, operators


def check_relations(operators):
    count = len(operators[0])
    for op in operators:
        assert all(op[x] != x and op[op[x]] == x for x in range(count))
    for i, j in itertools.combinations(range(len(operators)), 2):
        if j - i >= 2:
            assert all(operators[i][operators[j][x]] ==
                       operators[j][operators[i][x]] for x in range(count))


def quotient(items, operators):
    blocks = orbits(items, operators)
    index = {x: i for i, block in enumerate(blocks) for x in block}
    return blocks, index


def literal_R(operators):
    n = len(operators) - 1
    allflags = range(len(operators[0]))
    levels, projections, lower = {}, {}, {}
    for i in range(n + 1):
        levels[i], projections[i] = quotient(allflags, operators[i + 1:])
        lower[i] = [
            [projections[i][op[min(block)]] for block in levels[i]]
            for op in operators[:i]
        ]
    tests = 0
    for i in range(1, n + 1):
        for cell in orbits(range(len(levels[i])), lower[i]):
            for j in range(i):
                blocks, ix = quotient(cell, lower[i][j + 1:i])
                internal = [
                    [ix[op[min(block)]] for block in blocks]
                    for op in lower[i][:j]
                ]
                images = [
                    projections[j][min(levels[i][min(block)])] for block in blocks
                ]
                for orbit in orbits(range(len(blocks)), internal):
                    tests += 1
                    image = {images[x] for x in orbit}
                    target = next(o for o in orbits(range(len(levels[j])), lower[j])
                                  if images[min(orbit)] in o)
                    if len(image) != len(orbit) or image != set(target):
                        return False, tests
    return True, tests


def orthogonality(operators):
    count, n = len(operators[0]), len(operators) - 1
    for j in range(1, n):
        left, li = quotient(range(count), operators[:j])
        right, ri = quotient(range(count), operators[j + 1:])
        if any(left[li[x]].intersection(right[ri[x]]) != {x} for x in range(count)):
            return False
    return True


def binary_rank(columns):
    pivots = {}
    for column in columns:
        while column:
            p = column.bit_length() - 1
            if p not in pivots:
                pivots[p] = column
                break
            column ^= pivots[p]
    return len(pivots)


def mod_two_betti(complex_faces):
    dimension = max(map(len, complex_faces)) - 1
    ranks, counts = [0], []
    for k in range(dimension + 1):
        current = sorted((tuple(sorted(s)) for s in complex_faces if len(s) == k + 1))
        counts.append(len(current))
        if k:
            previous = sorted(tuple(sorted(s)) for s in complex_faces if len(s) == k)
            lookup = {s: i for i, s in enumerate(previous)}
            columns = []
            for face in current:
                column = 0
                for boundary in itertools.combinations(face, k):
                    column ^= 1 << lookup[boundary]
                columns.append(column)
            ranks.append(binary_rank(columns))
    ranks.append(0)
    return [counts[k] - ranks[k] - ranks[k + 1] for k in range(dimension + 1)]


def suspension_control(name, base_facets):
    vertices = set().union(*(set(f) for f in base_facets))
    a, b = max(vertices) + 1, max(vertices) + 2
    suspended = [tuple(f) + (v,) for f in base_facets for v in (a, b)]
    all_faces = faces(suspended)
    apex_link = {f - {a} for f in all_faces if a in f and len(f) > 1}
    assert apex_link == faces(base_facets)
    flags, operators = permutation_flags(suspended)
    check_relations(operators)
    residual, count = literal_R(operators)
    assert residual and orthogonality(operators)
    assert len(orbits(range(len(flags)), operators)) == 1
    return {
        "name": name,
        "suspension_f_vector": [sum(len(f) == k for f in all_faces) for k in range(1, 5)],
        "full_flags": len(flags),
        "literal_residual_orbits_checked": count,
        "R": residual,
        "orthogonality": True,
        "apex_link_mod2_betti": mod_two_betti(apex_link),
        "suspension_mod2_betti": mod_two_betti(all_faces),
        "sphere_boundary_normalizations": "Each normalized cell is a simplex.",
    }


def d8_control():
    group = [(a, b) for a in range(4) for b in range(2)]
    ix = {g: i for i, g in enumerate(group)}

    def multiply(x, y):
        return ((x[0] + (-1) ** x[1] * y[0]) % 4, (x[1] + y[1]) % 2)

    generators = [(2, 0), (2, 1), (1, 1), (0, 1)]
    operators = [[ix[multiply(g, x)] for x in group] for g in generators]
    check_relations(operators)
    independent = []
    for size in range(1, 5):
        for ranks in itertools.combinations(range(4), size):
            if any(j - i == 1 for i, j in itertools.combinations(ranks, 2)):
                continue
            product = (0, 0)
            for i in ranks:
                product = multiply(product, generators[i])
            assert product != (0, 0)
            independent.append({"ranks": list(ranks), "product": list(product)})
    h1 = orbits(range(8), operators[2:])
    assert len(h1) == 1
    residual, _ = literal_R(operators)
    assert not residual and not orthogonality(operators)
    return {
        "group_law": "(a,b)(c,d)=(a+(-1)^b*c mod 4,b+d mod 2)",
        "generators": generators,
        "all_nonempty_independent_products_free": independent,
        "F_1_size": len(h1),
        "sigma_0_on_F_1": "identity on a singleton",
        "R": residual,
        "source_scope": "Independent finite verification of the preserved D17-654 example.",
    }


def main():
    sphere = list(itertools.combinations(range(4), 3))
    m = 4
    vertex = lambda x, y: (x % m) * m + y % m
    torus = []
    for x, y in itertools.product(range(m), repeat=2):
        torus.extend([
            (vertex(x, y), vertex(x + 1, y), vertex(x + 1, y + 1)),
            (vertex(x, y), vertex(x, y + 1), vertex(x + 1, y + 1)),
        ])
    sphere_case = suspension_control("suspension of tetrahedral S^2", sphere)
    torus_case = suspension_control("suspension of the 4-by-4 triangulated torus", torus)
    assert sphere_case["apex_link_mod2_betti"] == [1, 0, 1]
    assert sphere_case["suspension_mod2_betti"] == [1, 0, 0, 1]
    assert torus_case["apex_link_mod2_betti"] == [1, 2, 1]
    assert torus_case["suspension_mod2_betti"] == [1, 0, 2, 1]
    result = {
        "method": "Independent construction from ordinary simplex vertex subsets; literal R checked before comparing orthogonality.",
        "positive_control": sphere_case,
        "required_failure_control": torus_case,
        "stronger_parabolic_freeness_failure": d8_control(),
        "scope": "Finite combinatorial and mod-two homology checks; no general theorem or undecidability certificate is asserted by the program.",
        "result": "all assertions passed",
    }
    out = Path(__file__).resolve().parents[1] / "records/flags_independent_computation.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ["positive_control", "required_failure_control", "result"]}, indent=2))


if __name__ == "__main__":
    main()
