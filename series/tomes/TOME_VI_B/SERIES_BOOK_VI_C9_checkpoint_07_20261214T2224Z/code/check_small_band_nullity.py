#!/usr/bin/env python3
"""Literal actor/group controls for the finite-group-nullity scope extension.

Newly written from transformation definitions in C7. This checks the cyclic
exclusion and integral H2 steps; it does not replace the inherited bar-rank
and cup-primitive certificates in the complete small-band proofs.
"""
import datetime
import itertools
import json
from pathlib import Path
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


def compose(a, b):
    s, t = a
    u, v = b
    return tuple(s[x] for x in u), tuple(v[x] for x in t)


def augmentation(f):
    return [[int(f[j] == i) - int(f[0] == i)
             for j in range(1, len(f))] for i in range(1, len(f))]


def relations(a):
    s, t = map(augmentation, a)
    nr, nc = len(s), len(t)
    out = []
    for j in range(nc):
        for i in range(nr):
            row = [0] * (nr * nc)
            for h in range(nc):
                row[h * nr + i] += t[h][j]
            for h in range(nr):
                row[j * nr + h] -= s[h][i]
            out.append(row)
    return out


def hull(nr, nc, form):
    actors = []
    for s in itertools.product(range(nr), repeat=nr):
        for t in itertools.product(range(nc), repeat=nc):
            a = (s, t)
            if all(sum(x*y for x, y in zip(row, form)) == 0
                   for row in relations(a)):
                actors.append(a)
    one = (tuple(range(nr)), tuple(range(nc)))
    return [one] + [a for a in actors if a != one]


def character(a, one, form):
    seen, powers = {}, []
    x = one
    while x not in seen:
        seen[x] = len(powers)
        powers.append(x)
        x = compose(x, a)
    group = powers[seen[x]:]
    e = next(g for g in group if compose(g, g) == g)
    gen = compose(e, a)
    row_count = len(a[0])-1

    def cocycle(u, v):
        j, i = u[1][0], v[0][0]
        return form[(j-1)*row_count+i-1] if i and j else 0

    return len(group), sum(cocycle(g, gen) for g in group) % len(group)


def main():
    skew = hull(3, 3, (0, -1, 1, 0))
    index = {a: i for i, a in enumerate(skew)}
    table = [[index[compose(a, b)] for b in skew] for a in skew]
    band = {i for i, (s, t) in enumerate(skew)
            if len(set(s)) == len(set(t)) == 1}
    chars = [character(a, skew[0], (0, -1, 1, 0)) for a in skew]
    forbidden = {i for i, (_, c) in enumerate(chars) if c}
    mandatory = band | {0}
    optional = sorted(set(range(len(skew))) - mandatory - forbidden)
    closed = []
    for bits in range(1 << len(optional)):
        subset = mandatory | {a for j, a in enumerate(optional) if bits >> j & 1}
        if all(table[a][b] in subset for a in subset for b in subset):
            closed.append(frozenset(subset))
    maximal = [s for s in closed if not any(s < t for t in closed)]
    even = hull(3, 4, (2, 2, 2, 0, 1, 0))
    rel = Matrix([row for a in even for row in relations(a)])
    snf = smith_normal_form(rel, domain=ZZ)
    diag = [abs(int(snf[i, i])) for i in range(min(snf.shape))]
    out = {
        'at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'scope': 'cyclic restrictions, closure of the skew allowed image, integral second homology of even hull',
        'three_by_three': {
            'actors': len(skew),
            'forbidden': [{'actor': i, 'period': chars[i][0], 'residue': chars[i][1]}
                          for i in sorted(forbidden)],
            'optional': len(optional),
            'subsets_tested': 1 << len(optional),
            'closed_subsets': len(closed),
            'maximal_allowed_orders': [len(s) for s in maximal],
            'maximal_allowed_actor_sets': [sorted(s) for s in maximal],
        },
        'even_hull': {'actors': len(even), 'integral_relation_smith_diagonal': diag,
                      'second_homology_free_rank': 6-sum(bool(x) for x in diag),
                      'torsion_factors': [x for x in diag if x > 1]},
        'inflation_control': {'source_cyclic_order': 4, 'target_cyclic_order': 2,
                              'integral_generator_image_mod4': 2,
                              'subsequent_reduction_mod2': 0},
    }
    assert len(skew) == 30 and len(forbidden) == 8
    assert len(closed) == 154 and len(maximal) == 9
    assert {len(s) for s in maximal} == {16}
    assert len(even) == 23 and diag == [1, 1, 1, 1, 1, 0]
    path = Path(__file__).with_suffix('.json')
    path.write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
