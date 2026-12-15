#!/usr/bin/env python3
"""Recover the definitions of the two named FINMON action hulls.

This follows the deterministic ordering in the recovered original
b_rational_orbit_lattice.py.  It stops as soon as orbit 188 is found;
it is not a new verification of the full 577-orbit classification.
Only the two requested literal hull definitions are emitted.
"""
from collections import Counter
from itertools import permutations, product
from math import gcd, lcm
from pathlib import Path
import json
import sys
import time

import flint
import numpy as np


def canonical(rows):
    if not rows:
        return ()
    mat, rank = flint.fmpq_mat(rows).rref()
    answer = []
    for i in range(rank):
        den = lcm(*(int(mat[i, j].denominator) for j in range(9)))
        row = tuple(int(mat[i, j] * den) for j in range(9))
        div = gcd(*row)
        row = tuple(x // div for x in row)
        if next(x for x in row if x) < 0:
            row = tuple(-x for x in row)
        answer.append(row)
    return tuple(answer)


def null_basis(rows):
    pivots = [next(j for j, x in enumerate(row) if x) for row in rows]
    answer = []
    for j in range(9):
        if j in pivots:
            continue
        den = lcm(*(abs(row[p]) for row, p in zip(rows, pivots))) if rows else 1
        v = [0] * 9
        v[j] = den
        for row, p in zip(rows, pivots):
            v[p] = -row[j] * (den // row[p])
        div = gcd(*v)
        answer.append(tuple(x // div for x in v))
    return tuple(answer)


def augmentation(f):
    return tuple(tuple(int(f[j] == i) - int(f[0] == i)
                       for j in range(1, 4)) for i in range(1, 4))


def actor_rows(a, b):
    rows = []
    for j in range(3):
        for i in range(3):
            row = [0] * 9
            for jj in range(3):
                row[3 * jj + i] += b[jj][j]
            for ii in range(3):
                row[3 * j + ii] -= a[ii][i]
            if any(row):
                rows.append(row)
    return canonical(rows)


def annihilates(rows, forms):
    return all(all(sum(x * y for x, y in zip(row, f)) == 0
                   for f in forms) for row in rows)


def main():
    start = time.monotonic()
    maps = list(product(range(4), repeat=4))
    aug = [augmentation(f) for f in maps]
    actors_by_relation = {}
    for i, a in enumerate(aug):
        for j, b in enumerate(aug):
            space = actor_rows(a, b)
            if len(space) < 9:
                actors_by_relation.setdefault(space, []).append((i, j))
        if i % 64 == 63:
            print('row maps', i + 1, 'relation spaces', len(actors_by_relation),
                  'seconds', round(time.monotonic() - start, 2), flush=True)
    relations = sorted(actors_by_relation, key=lambda x: (len(x), x))
    nonzero = [x for x in relations if x]
    group = np.array([np.kron(augmentation(q), augmentation(p))
                      for p in permutations(range(4))
                      for q in permutations(range(4))], dtype=np.int64)
    seen = {()}
    queue = [()]
    sizes = [1]
    at = 0
    while len(queue) <= 188:
        space = queue[at]
        at += 1
        forms = null_basis(space)
        for other in nonzero:
            if len(other) < len(space) and annihilates(other, forms):
                continue
            new = canonical(space + other)
            if len(new) == 9 or new in seen:
                continue
            assert max(abs(x) for row in new for x in row) * 9 < 2**62
            changed = np.matmul(group, np.array(new, dtype=np.int64).T).transpose(0, 2, 1)
            orbit = {canonical(x.tolist()) for x in changed}
            assert new in orbit and not (orbit & seen)
            seen.update(orbit)
            queue.append(new)
            sizes.append(len(orbit))
            if (len(queue) - 1) % 25 == 0 or len(queue) - 1 in (137, 188):
                print('orbit', len(queue) - 1, 'rank H2', 9 - len(new),
                      'seconds', round(time.monotonic() - start, 2), flush=True)
            if len(queue) > 188:
                break
    result = {'source': 'FINMON b_rational_orbit_lattice.py, deterministic orbit ordering',
              'scope': 'definitions of hulls 137 and 188 only; stopped after finding 188',
              'ambient_actors': 65536, 'individual_relation_spaces': len(relations),
              'individual_rank_counts': dict(Counter(map(len, relations))),
              'processed_orbits': at, 'hulls': []}
    for number in (137, 188):
        forms = null_basis(queue[number])
        indices = sorted(pair for rows, pairs in actors_by_relation.items()
                         if annihilates(rows, forms) for pair in pairs)
        actors = [(maps[i], maps[j]) for i, j in indices]
        assert canonical(tuple(row for i, j in indices
                               for row in actor_rows(aug[i], aug[j]))) == queue[number]
        assert len(actors) == 31 and len(forms) == 2
        result['hulls'].append({'orbit': number, 'balanced_forms': forms,
                                'relation_space': queue[number],
                                'actors_lexicographic': actors, 'order': len(actors)})
    result['seconds'] = round(time.monotonic() - start, 3)
    output = Path(__file__).with_name('recovered_rank_two_hulls.json')
    output.write_text(json.dumps(result, indent=2) + '\n')
    print('Recovered', [(x['orbit'], x['order']) for x in result['hulls']],
          'seconds', result['seconds'], flush=True)


if __name__ == '__main__':
    main()
