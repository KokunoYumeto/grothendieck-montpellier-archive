#!/usr/bin/env python3
"""Recognize the required algebra and check its actual multiplicative bases.

GPT-6 Astra (OpenAI), ChatGPT Pro mode; 2026-12-13.
Source-exposed reconstruction.  Input is solely the fresh, exhausted
zero-six enumeration in this directory; no old census or certificate is read.
All linear algebra below uses exact fractions.
"""
from fractions import Fraction as F
from itertools import product, permutations
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
N = 5
ZERO = (F(0),) * N
UNIT = (F(1),) + (F(0),) * (N - 1)
STANDARD = [tuple(F(i == j) for j in range(N)) for i in range(N)]


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scale(s, a):
    return tuple(F(s) * x for x in a)


def sub(a, b):
    return add(a, scale(-1, b))


def rref(rows, n=N):
    a = [list(map(F, row)) for row in rows if any(row)]
    pivot = 0
    for j in range(n):
        at = next((i for i in range(pivot, len(a)) if a[i][j]), None)
        if at is None:
            continue
        a[pivot], a[at] = a[at], a[pivot]
        d = a[pivot][j]
        a[pivot] = [x / d for x in a[pivot]]
        for i in range(len(a)):
            if i != pivot and a[i][j]:
                d = a[i][j]
                a[i] = [x - d * y for x, y in zip(a[i], a[pivot])]
        pivot += 1
        if pivot == len(a):
            break
    return [tuple(row) for row in a[:pivot]]


def nullspace(rows):
    r = rref(rows)
    pivots = [next(j for j, x in enumerate(row) if x) for row in r]
    answer = []
    for j in range(N):
        if j in pivots:
            continue
        v = [F(0)] * N
        v[j] = F(1)
        for p, row in zip(pivots, r):
            v[p] = -row[j]
        answer.append(tuple(v))
    return answer


def contains(basis, v):
    return len(rref(basis + [v])) == len(basis)


def encode(v):
    return [str(x) for x in v]


def canonical(t):
    flat = tuple(t[a][b] for a in range(2, 6) for b in range(2, 6))
    for tail in permutations(range(2, 6)):
        p = (0, 1) + tail
        inv = tuple(p.index(i) for i in range(6))
        other = tuple(p[t[inv[a]][inv[b]]]
                      for a in range(2, 6) for b in range(2, 6))
        assert flat <= other


def canonical_key(t):
    keys = []
    for tail in permutations(range(2, 6)):
        p = (0, 1) + tail
        inv = tuple(p.index(i) for i in range(6))
        keys.append(tuple(p[t[inv[a]][inv[b]]]
                          for a in range(6) for b in range(6)))
    return min(keys)


def check(t, index):
    assert all(t[0][i] == t[i][0] == 0 for i in range(6))
    assert all(t[1][i] == t[i][1] == i for i in range(6))
    assert all(t[t[a][b]][c] == t[a][t[b][c]]
               for a, b, c in product(range(6), repeat=3))
    canonical(t)

    chars = []
    for tail in product((-1, 0, 1), repeat=4):
        rho = (0, 1) + tail
        if all(rho[t[a][b]] == rho[a] * rho[b]
               for a in range(2, 6) for b in range(2, 6)):
            chars.append(rho[1:])
    if len(chars) != 2 or len(rref(chars)) != 2:
        return None

    def mul(a, b):
        out = [F(0)] * N
        for i, x in enumerate(a, 1):
            if not x:
                continue
            for j, y in enumerate(b, 1):
                k = t[i][j]
                if y and k:
                    out[k - 1] += x * y
        return tuple(out)

    J = rref(nullspace(chars))
    J2 = rref([mul(x, y) for x in J for y in J])
    if len(J) != 3 or len(J2) != 1:
        return None
    J3 = rref([mul(x, y) for x in J2 for y in J] +
              [mul(x, y) for x in J for y in J2])
    if J3:
        return None
    # J is now a nilpotent ideal and A/J is exactly Q x Q, so J=rad A.
    assert all(contains(J, mul(x, y)) and contains(J, mul(y, x))
               for x in J for y in STANDARD)

    rho, sigma = chars
    i = next(i for i in range(N) if rho[i] != sigma[i])
    x = scale(F(1, rho[i] - sigma[i]),
              sub(STANDARD[i], scale(sigma[i], UNIT)))
    x2 = mul(x, x)
    x3 = mul(x2, x)
    x4 = mul(x3, x)
    x5 = mul(x4, x)
    # Hermite idempotent lift: 10t^3-15t^4+6t^5 is 0 mod t^3 and
    # 1 mod (t-1)^3.  Since (x^2-x)^3=0, it is an idempotent.
    e = add(add(scale(10, x3), scale(-15, x4)), scale(6, x5))
    f = sub(UNIT, e)
    assert mul(e, e) == e and mul(f, f) == f
    assert mul(e, f) == mul(f, e) == ZERO

    def corners(e, f):
        return [rref([mul(mul(p, z), q) for z in J])
                for p, q in ((e, e), (e, f), (f, e), (f, f))]

    C = corners(e, f)
    if tuple(map(len, C)) == (1, 1, 1, 0):
        e, f = f, e
        C = corners(e, f)
    if tuple(map(len, C)) != (0, 1, 1, 1):
        return None
    a, b = C[1][0], C[2][0]
    c = mul(b, a)
    if mul(a, b) != ZERO or c == ZERO or not contains(J2, c):
        return None
    assert len(rref([e, f, a, b, c])) == N
    assert all(mul(c, z) == mul(z, c) == ZERO for z in J)

    I = rref([b, c])
    assert len(I) == 2
    assert all(contains(I, mul(x, y)) and contains(I, mul(y, x))
               for x in I for y in STANDARD)
    relations, generators = [], []
    for i, v in enumerate(STANDARD, 1):
        if contains(I, v):
            relations.append([i, 0])
            generators.append(v)
    for i in range(N):
        for j in range(i + 1, N):
            v = sub(STANDARD[i], STANDARD[j])
            if contains(I, v):
                relations.append([i + 1, j + 1])
                generators.append(v)
    assert rref(generators) == I, (index, t, I, relations)
    selected, selected_vectors = [], []
    for relation, v in zip(relations, generators):
        if len(rref(selected_vectors + [v])) > len(selected_vectors):
            selected.append(relation)
            selected_vectors.append(v)

    # Unique canonical remainder gives independently reviewable quotient data.
    pivots = [next(j for j, x in enumerate(row) if x) for row in I]

    def remainder(v):
        v = list(v)
        for p, row in zip(pivots, I):
            d = v[p]
            v = [x - d * y for x, y in zip(v, row)]
        return tuple(v)

    return dict(census_index=index, table=t, characters=chars,
                e=encode(e), f=encode(f), a=encode(a), b=encode(b),
                c=encode(c), radical_basis=list(map(encode, J)),
                ideal_basis=list(map(encode, I)),
                quotient_images=[encode(remainder(v)) for v in STANDARD],
                spanning_relations=relations, independent_relations=selected,
                relation_rank=len(rref(generators)))


def main():
    raw = (HERE / 'zero_six_tables.tsv').read_text().splitlines()
    tables = []
    for line in raw:
        flat = list(map(int, line.split()))
        assert len(flat) == 36 and all(0 <= x < 6 for x in flat)
        tables.append([flat[6 * i:6 * i + 6] for i in range(6)])
    assert len({tuple(sum(t, [])) for t in tables}) == len(tables)
    recognized = []
    for i, table in enumerate(tables, 1):
        item = check(table, i)
        if item is not None:
            recognized.append(item)
    key_to_index = {canonical_key(c['table']): c['census_index'] for c in recognized}
    opposite_classes = set()
    for c in recognized:
        key = canonical_key(c['table'])
        opposite = canonical_key([list(row) for row in zip(*c['table'])])
        assert opposite in key_to_index
        c['opposite_census_index'] = key_to_index[opposite]
        opposite_classes.add(min(key, opposite))
    result = dict(complete_input_census=True, input_tables=len(tables),
                  all_input_tables_associative_and_canonical=True,
                  recognized_nakayama_bases=len(recognized),
                  recognized_classes_up_to_opposites=len(opposite_classes),
                  every_common_annihilator_spanned_by_basis_relations=True,
                  basis_label_convention='zero 0; identity 1; contracted basis 1,...,5',
                  cases=recognized)
    path = HERE / 'nakayama_bases.json'
    path.write_text(json.dumps(result, indent=2) + '\n')
    tex = [r'\begin{array}{c|c|c}',
           r'\text{table}&(t_{22}t_{23}t_{24}t_{25};\ldots;t_{52}t_{53}t_{54}t_{55})'
           r'&\text{a basis of }I\\\hline']
    for i, c in enumerate(recognized, 1):
        word = ';'.join(''.join(map(str, row[2:])) for row in c['table'][2:])
        gens = []
        for a, b in c['independent_relations']:
            gens.append('q_{%d}' % a if b == 0 else 'q_{%d}-q_{%d}' % (a, b))
        tex.append('%d&%s&%s\\\\' % (i, word, ',\\ '.join(gens)))
    tex.append(r'\end{array}')
    (HERE / 'nakayama_bases_table.tex').write_text('\n'.join(tex) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'cases'}))


if __name__ == '__main__':
    main()
