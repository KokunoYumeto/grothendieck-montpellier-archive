"""Bounded faithful actor images for a 3-by-4 Moore-space candidate.

Source-exposed new implementation by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Only the old theorem/proof has been read; no old census or other worker's
forms, hulls, generators, program, or results are computation inputs.
"""

from collections import deque
from fractions import Fraction
from itertools import product, permutations, combinations
from math import gcd
from pathlib import Path
import json

ROW = list(product(range(3), repeat=3))
COL = list(product(range(4), repeat=4))
ACTORS = list(product(ROW, COL))
INDEX = {a: i for i, a in enumerate(ACTORS)}
BASE = {INDEX[((i,) * 3, (j,) * 4)] for i in range(3) for j in range(4)}
BASE.add(INDEX[((0, 1, 2), (0, 1, 2, 3))])
assert len(BASE) == 13


def normal(f):
    k = next(x for x in f if x)
    return tuple((x * (1 if k == 1 else 2)) % 3 for x in f)


def rank_two(f):
    return any((f[j] * f[3 + k] - f[k] * f[3 + j]) % 3
               for j, k in combinations(range(3), 2))


def grid(f):
    return ((0, 0, 0, 0), (0,) + f[:3], (0,) + f[3:])


def relabel(f, p, q):
    a = grid(f)
    return normal(tuple((a[p[i]][q[j]] - a[p[i]][q[0]]
                         - a[p[0]][q[j]] + a[p[0]][q[0]]) % 3
                        for i in range(1, 3) for j in range(1, 4)))


def balanced(f, actor):
    a, (s, t) = grid(f), actor
    return all((a[s[i]][j] - a[s[0]][j] - a[i][t[j]] + a[i][t[0]]) % 3 == 0
               for i in range(1, 3) for j in range(1, 4))


def actor_product(a, b):
    s, t = ACTORS[a]
    u, v = ACTORS[b]
    return INDEX[(tuple(s[u[i]] for i in range(3)),
                  tuple(v[t[j]] for j in range(4)))]


def relations(a):
    s, t = ACTORS[a]
    out = []
    for i in range(1, 3):
        for j in range(1, 4):
            v = [0] * 6
            for x, y, coefficient in [(s[i], j, 1), (s[0], j, -1),
                                       (i, t[j], -1), (i, t[0], 1)]:
                if x and y:
                    v[(x - 1) * 3 + y - 1] += coefficient
            out.append(v)
    return out


def rank(a, p=None):
    a = [[x % p for x in r] if p else [Fraction(x) for x in r] for r in a]
    r = 0
    for c in range(6):
        j = next((i for i in range(r, len(a)) if a[i][c]), None)
        if j is None:
            continue
        a[r], a[j] = a[j], a[r]
        pivot = a[r][c]
        if p:
            inv = pow(pivot, -1, p)
            a[r] = [x * inv % p for x in a[r]]
        else:
            a[r] = [x / pivot for x in a[r]]
        for i in range(r + 1, len(a)):
            if a[i][c]:
                coefficient = a[i][c]
                a[i] = [(x - coefficient * y) % p if p else x - coefficient * y
                        for x, y in zip(a[i], a[r])]
        r += 1
    return r


def determinant(a):
    a = [list(r) for r in a]
    sign, previous = 1, 1
    for k in range(5):
        if not a[k][k]:
            j = next((j for j in range(k + 1, 6) if a[j][k]), None)
            if j is None:
                return 0
            a[k], a[j] = a[j], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, 6):
            for j in range(k + 1, 6):
                numerator = pivot * a[i][j] - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
        for i in range(k + 1, 6):
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


forms = {normal(f) for f in product(range(3), repeat=6) if rank_two(f)}
remaining, orbits = set(forms), []
for f in sorted(forms):
    if f not in remaining:
        continue
    orbit = {relabel(f, p, q) for p in permutations(range(3))
             for q in permutations(range(4))}
    assert orbit <= remaining
    remaining -= orbit
    orbits.append((f, orbit))
assert not remaining
print('Projective rank-two forms:', len(forms), 'orbits:', len(orbits), flush=True)

reports = []
for number, (f, orbit) in enumerate(orbits, 1):
    hull = {i for i, a in enumerate(ACTORS) if balanced(f, a)}
    assert BASE <= hull
    extra = sorted(hull - BASE)
    products = {(a, b): actor_product(a, b) for a in extra for b in extra}
    assert all(x in hull for x in products.values())

    def close(seed):
        state = set(seed)
        pending = list(seed)
        while pending:
            a = pending.pop()
            for b in tuple(state):
                for x in [products[a, b], products[b, a]]:
                    if x not in BASE and x not in state:
                        state.add(x)
                        if len(state) > 3:
                            return None
                        pending.append(x)
        return tuple(sorted(state))

    seen = {()}
    queue = deque([()])
    counts = [0, 0, 0, 0]
    profiles = []
    while queue:
        state = queue.popleft()
        counts[len(state)] += 1
        matrix = [r for a in state for r in relations(a)]
        if state and rank(matrix, 3) == 5 and rank(matrix) == 6:
            divisor = 0
            for rows in combinations(matrix, 6):
                divisor = gcd(divisor, abs(determinant(rows)))
                if divisor == 3:
                    break
            assert divisor > 0 and divisor % 3 == 0
            profiles.append({'extra_actor_indices': list(state),
                             'extra_actors': [[list(a), list(b)] for a, b in map(ACTORS.__getitem__, state)],
                             'H2_order': divisor})
        if len(state) == 3:
            continue
        for a in extra:
            if a not in state:
                child = close(state + (a,))
                if child is not None and child not in seen:
                    seen.add(child)
                    queue.append(child)
    report = {'form': list(f), 'projective_orbit_size': len(orbit),
              'hull_order': len(hull), 'closed_sets_by_extra_size': counts,
              'Q0_F3dim1_cases': profiles}
    reports.append(report)
    print(number, '/', len(orbits), 'hull', len(hull), 'closed', counts,
          'profiles', len(profiles), flush=True)

result = {'scope': 'all rank-two mod3 balanced forms; faithful3x4 images of order at most16',
          'actor_count': len(ACTORS), 'projective_form_count': len(forms),
          'form_orbit_count': len(orbits), 'base_size': len(BASE),
          'maximum_extra_actors': 3, 'orbits': reports,
          'Z3_cases': sum(p['H2_order'] == 3 for r in reports for p in r['Q0_F3dim1_cases'])}
Path(__file__).with_name('rank_two_actor_bound.json').write_text(json.dumps(result, indent=2) + '\n')
print('Completed. Z/3 cases:', result['Z3_cases'], flush=True)
