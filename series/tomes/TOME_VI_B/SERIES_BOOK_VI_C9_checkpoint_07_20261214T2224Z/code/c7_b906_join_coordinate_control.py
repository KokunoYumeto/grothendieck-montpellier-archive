#!/usr/bin/env python3
"""Exact finite controls for B906's actual join chains and quotient coordinates.

This program is written after the complete proofs and original comparison.
It does not replace the all-degree contraction or classify corner monoids.
"""
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

B = Path(__file__).resolve().parents[1]


def now():
    return datetime.now(timezone.utc).isoformat()


def coefficient_boundary(n):
    return 1 if n == 0 else (1 + (-1)**n if n > 0 else 0)


def comp(g, f):
    assert f[1] == g[0]
    if f[0] != g[1]:
        return (0, 2, 0)
    return (f[0], g[1], (f[2] + g[2]) % 2)


def literal_basis(r, s):
    if r == s == -1:
        return ()
    if r == -1:
        return (2, tuple([(2, 2, 1)] * s))
    if s == -1:
        return (0, tuple([(0, 0, 1)] * r))
    return (0, tuple([(0, 0, 1)] * r + [(0, 2, 0)] + [(2, 2, 1)] * s))


def nerve_boundary(simplex):
    x, arrows = simplex
    n = len(arrows)
    if n == 0:
        return Counter({(): 1})
    out = Counter()
    for i in range(n + 1):
        start = x
        if i == 0:
            start = arrows[0][1]
            face = arrows[1:]
        elif i == n:
            face = arrows[:-1]
        else:
            face = arrows[:i-1] + (comp(arrows[i], arrows[i-1]),) + arrows[i+1:]
        if any(a == b and value == 0 for a, b, value in face):
            continue
        out[(start, face)] += (-1)**i
    return Counter({a: v for a, v in out.items() if v})


def rank(matrix):
    a = [[Q(v) for v in row] for row in matrix]
    if not a:
        return 0
    pivot = 0
    for col in range(len(a[0])):
        row = next((r for r in range(pivot, len(a)) if a[r][col]), None)
        if row is None:
            continue
        a[pivot], a[row] = a[row], a[pivot]
        c = a[pivot][col]
        a[pivot] = [x/c for x in a[pivot]]
        for r in range(len(a)):
            if r != pivot:
                c = a[r][col]
                a[r] = [x-c*y for x, y in zip(a[r], a[pivot])]
        pivot += 1
        if pivot == len(a):
            break
    return pivot


def main():
    started = now()
    arrows = [(i, i, v) for i in (0, 2) for v in (0, 1)] + [(0, 2, 0)]
    assoc = 0
    for f, g, h in product(arrows, repeat=3):
        if f[1] == g[0] and g[1] == h[0]:
            assert comp(h, comp(g, f)) == comp(comp(h, g), f)
            assoc += 1
    bases = {-1: [()]}
    matrices, identities = {}, 0
    for n in range(6):
        pairs = [(r, n-1-r) for r in range(-1, n+1)]
        bases[n] = [literal_basis(r, s) for r, s in pairs]
        assert len(set(bases[n])) == len(bases[n])
        matrix = [[0] * len(pairs) for _ in bases[n-1]]
        for j, (r, s) in enumerate(pairs):
            predicted = Counter()
            if r >= 0:
                predicted[literal_basis(r-1, s)] += coefficient_boundary(r)
            if s >= 0:
                predicted[literal_basis(r, s-1)] += (-1)**(r+1) * coefficient_boundary(s)
            predicted = Counter({x: v for x, v in predicted.items() if v})
            actual = nerve_boundary(bases[n][j])
            assert actual == predicted
            identities += 1
            for x, v in actual.items():
                matrix[bases[n-1].index(x)][j] = v
        matrices[n] = matrix
        if n:
            a, b = matrices[n-1], matrices[n]
            assert all(sum(a[i][k] * b[k][j] for k in range(len(b))) == 0
                       for i in range(len(a)) for j in range(len(b[0])))
    ranks = {n: rank(matrices[n]) for n in matrices}
    reduced_homology = {n: len(bases[n])-ranks[n]-ranks[n+1] for n in range(5)}
    assert all(v == 0 for v in reduced_homology.values())
    # Known case: two trivial corners and their unique arrow give the interval.
    interval_d1 = [[-1], [1]]
    interval_augmentation = [[1, 1]]
    assert rank(interval_d1) == rank(interval_augmentation) == 1
    assert sum(interval_d1[i][0] for i in range(2)) == 0
    # A missing second-block sign makes the augmented boundary composite 2.
    bad_boundary = [1, 1]
    assert sum(bad_boundary) == 2
    coordinate_checks = suspension_checks = 0
    for a in range(9):
        for b in range(9-a):
            c = 8-a-b
            t = (Q(a, 8), Q(b, 8), Q(c, 8))
            w = t[0] + t[2]
            if w:
                for tau in (Q(0), Q(1, 4), Q(1, 2), Q(3, 4), Q(1)):
                    d = 1-tau*(1-w)
                    lam = tau*w/d
                    assert lam/(w+lam*(1-w)) == tau
                    normalized = (t[0]/d, (1-tau)*t[1]/d, t[2]/d)
                    linear = ((1-lam)*t[0]+lam*t[0]/w,
                              (1-lam)*t[1], (1-lam)*t[2]+lam*t[2]/w)
                    assert normalized == linear and sum(linear) == 1
                    coordinate_checks += 1
            if 0 < t[1] < 1:
                u, v = t[1], t[2]/(1-t[1])
                assert ((1-u)*(1-v), u, (1-u)*v) == t
                suspension_checks += 1
    known_triangle = (Q(1, 4), Q(1, 2), Q(1, 4))
    u, wrong_v = known_triangle[1], known_triangle[2]
    wrong_inverse = ((1-u)*(1-wrong_v), u, (1-u)*wrong_v)
    assert wrong_inverse != known_triangle
    tau, w = Q(1, 2), Q(1, 3)
    correct_lam = tau*w/(1-tau*(1-w))
    assert correct_lam != tau
    report = dict(started_at_utc=started,completed_at_utc=now(),status='pass',
                  category='Two C2 corners and one unique crossing arrow; literal categorical join',
                  associativity_equations=assoc,join_boundary_basis_identities=identities,
                  normalized_dimensions={n: len(bases[n]) for n in range(6)},
                  exact_rational_boundary_ranks=ranks,
                  reduced_rational_homology_through_degree4=reduced_homology,
                  coordinate_time_change_checks=coordinate_checks,
                  triangle_suspension_inverse_checks=suspension_checks,
                  known_case='Trivial-corner join is the interval: boundary (-1,1), augmentation (1,1), reduced homology zero.',
                  negative_controls={'missing_join_sign_augmented_boundary_composite':2,
                                     'omitted_suspension_denominator':{'input':list(map(str,known_triangle)),'wrong_inverse':list(map(str,wrong_inverse))},
                                     'incorrect_equal_time_identification':{'tau':str(tau),'w':str(w),'correct_lambda':str(correct_lam)}},
                  scope='Fresh source-exposed finite consistency control. The all-degree augmented contraction, quotient topology and general theorem are proved analytically; no finite computation proves those universal assertions.')
    (B/'work_notes/c7_b906_join_coordinate_control.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
