"""Independent audit of unit 020, designed without the writer's check program.

Construct Coxeter-complex flags as nested actual sets, then discover each
adjacency by deleting one component. Binary flag-variety points are separately
constructed as incident vectors and covectors, not as preselected Bruhat cells.
Only finite examples are certified; the primary-source proofs remain necessary.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations, product
from pathlib import Path
import json


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def cycles(p):
    seen = set()
    lengths = []
    for x in range(len(p)):
        if x in seen:
            continue
        y, size = x, 0
        while y not in seen:
            seen.add(y)
            size += 1
            y = p[y]
        assert y == x
        lengths.append(size)
    return Counter(lengths)


def coxeter_from_actual_faces(r):
    """Type A_r: each chamber is a maximal chain in proper subsets of r+1."""
    n = r + 1
    indexed = []
    for w in permutations(range(n)):
        chamber_vertices = tuple(frozenset(w[:k]) for k in range(1, n))
        for u in permutations(range(r)):
            flag = tuple(frozenset(chamber_vertices[u[j]] for j in range(k + 1))
                         for k in range(r))
            indexed.append((w, u, flag))
    flags = [x[2] for x in indexed]
    assert len(set(flags)) == len(flags)
    lookup = {(w, u): i for i, (w, u, _) in enumerate(indexed)}
    flips = []
    for rank in range(r):
        residual = defaultdict(list)
        for i, flag in enumerate(flags):
            residual[flag[:rank] + flag[rank + 1:]].append(i)
        assert all(len(v) == 2 for v in residual.values())
        flip = [None] * len(flags)
        for a, b in residual.values():
            flip[a], flip[b] = b, a
        assert all(flip[i] != i and flip[flip[i]] == i for i in range(len(flags)))
        flips.append(tuple(flip))
    for i in range(r):
        for j in range(i + 2, r):
            assert compose(flips[i], flips[j]) == compose(flips[j], flips[i])
    # Compare independently discovered neighbors with every authored coordinate formula.
    for k, (w, u, _) in enumerate(indexed):
        for rank in range(r - 1):
            v = list(u)
            v[rank], v[rank + 1] = v[rank + 1], v[rank]
            assert flips[rank][k] == lookup[w, tuple(v)]
        v = list(w)
        wall = u[-1]
        v[wall], v[wall + 1] = v[wall + 1], v[wall]
        assert flips[-1][k] == lookup[tuple(v), u]
    last = compose(flips[-1], flips[-2])
    counts = dict(sorted(cycles(last).items()))
    assert counts == ({6: 2} if r == 2 else {4: 12, 6: 16})
    if r == 2:
        start = lookup[(0, 1, 2), (0, 1)]
        state = start
        expected = [(0, 1, 2), (1, 0, 2), (1, 2, 0),
                    (2, 1, 0), (2, 0, 1), (0, 2, 1)]
        for j, w in enumerate(expected):
            assert indexed[state][0] == w
            assert indexed[state][1] == ((0, 1) if j % 2 == 0 else (1, 0))
            state = last[state]
        assert state == start
    return {"flags_from_nested_faces": len(flags), "last_move_cycles": counts,
            "all_coordinate_formulas_match_intrinsic_adjacencies": True}


def mm(a, b):
    n = len(a)
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(n))
                       for j in range(n)) for i in range(n))


def transpose(a):
    return tuple(zip(*a))


def b2_tuple_fibres():
    s = ((-1, 0), (0, 1))
    t = ((0, 1), (1, 0))
    identity = ((1, 0), (0, 1))
    group, todo = {identity}, [identity]
    while todo:
        a = todo.pop()
        for generator in [s, t]:
            b = mm(a, generator)
            if b not in group:
                group.add(b)
                todo.append(b)
    assert len(group) == 8
    fibres = defaultdict(list)
    for g in group:
        fibres[mm(mm(g, s), transpose(g)), mm(mm(g, t), transpose(g))].append(g)
    assert len(fibres) == 4 and {len(v) for v in fibres.values()} == {2}
    center = [g for g in group if all(mm(g, h) == mm(h, g) for h in group)]
    assert set(center) == {identity, ((-1, 0), (0, -1))}
    return {"chambers": len(group), "reflection_tuples": len(fibres),
            "central_fibre_size": len(center)}


def binary_flag_variety():
    vectors = list(product(range(2), repeat=3))[1:]
    dot = lambda a, b: sum(x * y for x, y in zip(a, b)) % 2
    flags = {(v, n) for v in vectors for n in vectors if dot(v, n) == 0}
    assert len(flags) == 21
    # v is the line; n is the nonzero annihilator of the containing plane.
    group = []
    for cols in permutations(vectors, 3):
        c0, c1, c2 = cols
        cross = ((c0[1]*c1[2]-c0[2]*c1[1]) % 2,
                 (c0[2]*c1[0]-c0[0]*c1[2]) % 2,
                 (c0[0]*c1[1]-c0[1]*c1[0]) % 2)
        if dot(cross, c2):
            group.append(transpose(cols))
    assert len(group) == 168
    borel = [g for g in group if all(g[i][j] == 0 for i in range(3) for j in range(i))]
    assert len(borel) == 8
    def apply(g, flag):
        v, n = flag
        gv = tuple(dot(row, v) for row in g)
        # Solve the transformed covector by its defining identity n'g=n.
        nnew = next(c for c in vectors if tuple(dot(c, col) for col in transpose(g)) == n)
        return gv, nnew
    cells, seen = [], set()
    for w in permutations(range(3)):
        e = tuple(tuple(int(i == j) for j in range(3)) for i in range(3))
        coordinate_flag = (e[w[0]], e[w[2]])
        orbit = {apply(g, coordinate_flag) for g in borel}
        length = sum(w[i] > w[j] for i in range(3) for j in range(i + 1, 3))
        assert len(orbit) == 2 ** length
        assert not orbit.intersection(seen)
        seen.update(orbit)
        cells.append({"permutation": w, "length": length, "cell_size": len(orbit)})
    assert seen == flags
    return {"incident_vector_covector_flags": len(flags), "gl3": len(group),
            "borel": len(borel), "cells": cells}


def finite_field_orders():
    def gf4mul(a, b):
        result = 0
        while b:
            if b & 1:
                result ^= a
            b >>= 1
            a <<= 1
            if a & 4:
                a ^= 7
        return result
    answer = []
    for q in [2, 3, 4, 5]:
        mul = gf4mul if q == 4 else lambda a, b: a*b % q
        sub = (lambda a, b: a ^ b) if q == 4 else lambda a, b: (a-b) % q
        dets = [sub(mul(a, d), mul(b, c)) for a,b,c,d in product(range(q), repeat=4)]
        gl2, sl2 = sum(x != 0 for x in dets), sum(x == 1 for x in dets)
        assert gl2 == q*(q-1)**2*(q+1)
        assert sl2 == q*(q*q-1)
        assert gl2 // (q-1) == sl2
        answer.append({"q":q,"gl1":q-1,"aff1":q*(q-1),"sl2_pgl2":sl2,
                       "gl2":gl2,"aff2":q*q*gl2})
    return answer


def curvature_counts():
    positive, flat = [], []
    for p,q in product(range(3, 31), repeat=2):
        k = Fraction(1,p) + Fraction(1,q) - Fraction(1,2)
        if k > 0: positive.append((p,q))
        elif k == 0: flat.append((p,q))
    assert positive == [(3,3),(3,4),(3,5),(4,3),(5,3)]
    assert flat == [(3,6),(4,4),(6,3)]
    for p,q,V,E,F in [(3,3,4,6,4),(3,4,8,12,6),(4,4,12,24,12)]:
        assert p*V == q*F == 2*E
        assert V-E+F == 2*E*(Fraction(1,p)+Fraction(1,q)-Fraction(1,2))
    for genus in range(2, 11):
        V,E,F = [k*(genus-1) for k in [28,42,12]]
        assert 3*V == 7*F == 2*E and V-E+F == 2-2*genus
    return {"pairs_tested":28**2,"positive_pq_ge_3":positive,"flat_pq_ge_3":flat,
            "hyperbolic_necessary_genus_counts":list(range(2,11))}


if __name__ == '__main__':
    result = {"status":"PASS", "method":"Independent nested-face and incident-vector constructions; writer program not consulted.",
              "A2":coxeter_from_actual_faces(2),"A3":coxeter_from_actual_faces(3),
              "B2":b2_tuple_fibres(),"binary_flag_variety":binary_flag_variety(),
              "small_field_group_orders":finite_field_orders(),"curvature":curvature_counts()}
    output = Path(__file__).with_suffix('.json')
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
