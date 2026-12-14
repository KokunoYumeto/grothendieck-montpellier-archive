#!/usr/bin/env python3
"""Exact rational actor-space closure and finite-field band-bar checks.

GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B.
This is a new implementation after reading the historical 3x3 argument.
It uses no historical actor list, rank certificate, or program as input.
"""
from collections import Counter, deque
from fractions import Fraction as F
from itertools import product, permutations
from pathlib import Path
import json

import numpy as np
from sympy import Matrix


TRANS = tuple(product(range(3), repeat=3))
PAIRS = tuple(product(TRANS, repeat=2))
INDEX = {p: i for i, p in enumerate(PAIRS)}
IDENTITY = INDEX[((0, 1, 2), (0, 1, 2))]
BAND = frozenset(INDEX[((i,) * 3, (j,) * 3)]
                 for i in range(3) for j in range(3))


def comp(a, b):
    return tuple(a[i] for i in b)


def mul(i, j):
    s, t = PAIRS[i]
    a, b = PAIRS[j]
    return INDEX[comp(s, a), comp(b, t)]


def aug(f):
    return tuple(tuple(int(f[j] == i) - int(f[0] == i)
                       for j in (1, 2)) for i in (1, 2))


AUG = {f: aug(f) for f in TRANS}


def rref(rows):
    mat = [list(map(F, r)) for r in rows if any(r)]
    k = 0
    for j in range(4):
        pivot = next((i for i in range(k, len(mat)) if mat[i][j]), None)
        if pivot is None:
            continue
        mat[k], mat[pivot] = mat[pivot], mat[k]
        scale = mat[k][j]
        mat[k] = [x / scale for x in mat[k]]
        for i in range(len(mat)):
            if i != k and mat[i][j]:
                scale = mat[i][j]
                mat[i] = [x - scale * y for x, y in zip(mat[i], mat[k])]
        k += 1
        if k == len(mat):
            break
    return tuple(tuple(row) for row in mat[:k])


def contained(small, large):
    for row in small:
        v = list(row)
        for basis in large:
            pivot = next(i for i, x in enumerate(basis) if x)
            if v[pivot]:
                scale = v[pivot]
                v = [x - scale * y for x, y in zip(v, basis)]
        if any(v):
            return False
    return True


def relation(pair):
    sigma, tau = pair
    a, b = AUG[sigma], AUG[tau]
    return rref([[int(v == i) * b[u][j] - int(u == j) * a[v][i]
                  for u, v in product(range(2), repeat=2)]
                 for j, i in product(range(2), repeat=2)])


REL = tuple(relation(p) for p in PAIRS)
INDIVIDUAL = set(REL)
PROPER_INDIVIDUAL = {r for r in INDIVIDUAL if len(r) < 4}
SPACES = set(PROPER_INDIVIDUAL)
queue = deque(sorted(SPACES))
joins = 0
while queue:
    r = queue.popleft()
    for s in PROPER_INDIVIDUAL:
        joins += 1
        join = rref(r + s)
        if len(join) < 4 and join not in SPACES:
            SPACES.add(join)
            queue.append(join)
assert Counter(map(len, PROPER_INDIVIDUAL)) == {0: 1, 2: 53, 3: 27}
assert Counter(map(len, SPACES)) == {0: 1, 2: 53, 3: 57}


def hull(space):
    allowed = {r for r in INDIVIDUAL if contained(r, space)}
    return frozenset(i for i, r in enumerate(REL) if r in allowed)


HULLS = {r: hull(r) for r in SPACES}
for r, h in HULLS.items():
    assert rref(tuple(row for i in h for row in REL[i])) == r
assert len(set(HULLS.values())) == 111

PERM = tuple(permutations(range(3)))
GROUP_ACTIONS = []
for p, q, flip in product(PERM, PERM, (False, True)):
    pi = tuple(p.index(i) for i in range(3))
    qi = tuple(q.index(i) for i in range(3))
    mapping = []
    for s, t in PAIRS:
        s1, t1 = comp(comp(p, s), pi), comp(comp(q, t), qi)
        mapping.append(INDEX[(t1, s1) if flip else (s1, t1)])
    GROUP_ACTIONS.append(tuple(mapping))

# These are the eleven printed representatives, checked against the complete
# join closure rather than assumed to be exhaustive.
FORMS = {
    1: ((0, 0, 0, 1),),
    2: ((0, 0, -1, 1),),
    3: ((0, 0, 1, 0), (0, 0, 0, 1)),
    4: ((0, -1, 1, 1),),
    5: ((0, -1, 1, 0),),
    6: ((0, -1, 1, 0), (0, 0, 0, 1)),
    7: ((0, 1, 0, 0), (0, 0, 1, 0)),
    8: ((-1, 1, 1, 2),),
    9: ((1, -1, 1, 0), (-1, 1, 0, 1)),
    10: ((1, 1, 1, 0), (-1, 0, 0, 1)),
    11: ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)),
}
EXPECTED = {
    1: (9, 101), 2: (18, 33), 3: (6, 31), 4: (18, 19),
    5: (6, 30), 6: (18, 12), 7: (18, 14), 8: (6, 15),
    9: (9, 11), 10: (2, 12), 11: (1, 10),
}
REPRESENTATIVES, orbits, seen = {}, {}, set()
for n, forms in FORMS.items():
    r = rref(tuple(tuple(F(v) for v in vector)
                   for vector in Matrix(forms).nullspace()))
    assert r in SPACES
    h = HULLS[r]
    orbit = {frozenset(mapping[i] for i in h) for mapping in GROUP_ACTIONS}
    assert (len(orbit), len(h)) == EXPECTED[n]
    assert not (seen & orbit)
    assert orbit <= set(HULLS.values())
    seen |= orbit
    REPRESENTATIVES[n] = h
    orbits[n] = orbit
    for i, j in product(h, repeat=2):
        assert mul(i, j) in h
assert seen == set(HULLS.values())


def rank_mod(matrix, p=5):
    a = np.array(matrix, dtype=np.int64, copy=True) % p
    rows, cols = a.shape
    rank = 0
    for col in range(cols):
        choices = np.flatnonzero(a[rank:, col])
        if not len(choices):
            continue
        pivot = rank + int(choices[0])
        a[[rank, pivot]] = a[[pivot, rank]]
        a[rank, col:] = a[rank, col:] * pow(int(a[rank, col]), -1, p) % p
        active = np.flatnonzero(a[rank+1:, col]) + rank + 1
        if len(active):
            a[active, col:] = (a[active, col:]
                               - a[active, col, None] * a[rank, col:]) % p
        rank += 1
        if rank == rows:
            break
    return rank


def bar_matrix(h, degree):
    actors = tuple(sorted(h - BAND - {IDENTITY}))
    q = len(actors)
    codomain = tuple(product(range(2), product(actors, repeat=degree-1), range(2)))
    row_index = {x: i for i, x in enumerate(codomain)}
    domain = tuple(product(range(2), product(actors, repeat=degree), range(2)))
    matrix = np.zeros((len(codomain), len(domain)), dtype=np.int64)
    for col, (w, word, v) in enumerate(domain):
        sigma, tau = PAIRS[word[0]]
        B = AUG[tau]
        for j in range(2):
            matrix[row_index[j, word[1:], v], col] += B[j][w]
        for pos in range(degree-1):
            m = mul(word[pos], word[pos+1])
            if m in actors:
                newword = word[:pos] + (m,) + word[pos+2:]
                matrix[row_index[w, newword, v], col] += (-1) ** (pos+1)
        A = AUG[PAIRS[word[-1]][0]]
        for i in range(2):
            matrix[row_index[w, word[:-1], i], col] += (-1) ** degree * A[i][v]
    assert matrix.shape == (4 * q ** (degree-1), 4 * q ** degree)
    return matrix


def fourth_zero(h):
    q = len(h - BAND - {IDENTITY})
    if q == 0:
        return {'q': 0, 'd2_rank_mod5': 0, 'd3_rank_mod5': 0,
                'degree2_rank': 0, 'H4_mod5_dimension': 0}
    d2, d3 = bar_matrix(h, 2), bar_matrix(h, 3)
    assert not np.any(d2 @ d3)
    r2, r3 = rank_mod(d2), rank_mod(d3)
    assert r2 + r3 == 4 * q ** 2
    return {'q': q, 'd2_rank_mod5': r2, 'd3_rank_mod5': r3,
            'degree2_rank': 4 * q ** 2, 'H4_mod5_dimension': 0}


RANKS = {n: fourth_zero(REPRESENTATIVES[n]) for n in (4, 7, 8, 9, 10, 11)}


def cocycle(form, m, n):
    j, i = PAIRS[m][1][0], PAIRS[n][0][0]
    return 0 if j == 0 or i == 0 else form[(j-1)*2+i-1]


H5 = REPRESENTATIVES[5]
numbered = (IDENTITY,) + tuple(sorted(H5 - {IDENTITY}))
position = {i: p for p, i in enumerate(numbered)}
residues = {}
for m in numbered:
    sequence, positions, x = [], {}, m
    while x not in positions:
        positions[x] = len(sequence)
        sequence.append(x)
        x = mul(x, m)
    group = sequence[positions[x]:]
    order = len(group)
    idem = next(e for e in group if all(mul(e, h) == mul(h, e) == h for h in group))
    generator = mul(idem, m)
    residue = sum(cocycle(FORMS[5][0], h, generator) for h in group) % order
    if residue:
        residues[position[m]] = {'period': order, 'residue': residue}
assert set(residues) == {10, 11, 17, 18, 20, 21, 25, 26}
for m, n, p in product(numbered, repeat=3):
    L = FORMS[5][0]
    assert (cocycle(L, n, p) - cocycle(L, mul(m, n), p)
            + cocycle(L, m, mul(n, p)) - cocycle(L, m, n)) == 0

forbidden = {numbered[i] for i in residues}
core = BAND | {IDENTITY}
optional = tuple(sorted(H5 - core - forbidden))
assert len(optional) == 12
closed = []
for mask in range(1 << len(optional)):
    selected = core | {optional[i] for i in range(len(optional)) if mask & (1 << i)}
    if all(mul(x, y) in selected for x, y in product(selected, repeat=2)):
        closed.append(frozenset(selected))
maximal = [s for s in closed if not any(s < t for t in closed)]
assert len(closed) == 154 and len(maximal) == 9
assert {len(s) for s in maximal} == {16}
SAFE = []
for s in sorted(maximal, key=lambda x: tuple(sorted(x))):
    data = fourth_zero(s)
    data['outside_actor_numbers'] = sorted(position[i] for i in s - BAND)
    assert (data['d2_rank_mod5'], data['d3_rank_mod5']) == (21, 123)
    SAFE.append(data)

result = {
    'author': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode',
    'who': 'TOME_VI_B',
    'check_scope': 'source-exposed new exact implementation',
    'classification_status': 'PASS',
    'actor_pairs': len(PAIRS),
    'proper_individual_spaces_by_rank': dict(sorted(Counter(map(len, PROPER_INDIVIDUAL)).items())),
    'proper_join_spaces_by_rank': dict(sorted(Counter(map(len, SPACES)).items())),
    'exact_joins_performed': joins,
    'orbit_count_with_opposition': len(FORMS),
    'representatives': {str(n): {'orbit_size': len(orbits[n]),
                                'hull_order': len(REPRESENTATIVES[n]),
                                'balanced_forms': FORMS[n]}
                        for n in FORMS},
    'fourth_homology_zero_checks': RANKS,
    'orbit5_forbidden_cyclic_residues': residues,
    'orbit5_optional_actors': len(optional),
    'orbit5_subsets_checked': 1 << len(optional),
    'orbit5_closed_submonoids': len(closed),
    'orbit5_maximal_allowed_submonoids': SAFE,
    'orbit6_nonconstant_pairs': [PAIRS[i] for i in sorted(REPRESENTATIVES[6] - BAND)],
    'orbit6_cup_primitives': 'separate explicit-formula check: three_by_three_cups.py and three_by_three_cup_output.json',
}
Path(__file__).with_name('three_by_three_check_output.json').write_text(
    json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
