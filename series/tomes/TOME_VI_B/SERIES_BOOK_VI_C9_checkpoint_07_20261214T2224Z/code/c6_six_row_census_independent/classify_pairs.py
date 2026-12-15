#!/usr/bin/env python3
"""Exact rational classification of the independently enumerated actual pairs.

Requires python-flint 0.9.0. No expected counts or source census is an input.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6.
"""
from collections import Counter
from itertools import product
from pathlib import Path
from time import perf_counter
import json
from flint import fmpq, fmpq_mat

BASE = Path(__file__).resolve().parent
CHARACTERS = [(1,) + x for x in product((-1, 0, 1), repeat=5)]
ZERO = (fmpq(0),) * 6
H = tuple(3 ** i for i in range(6))


def rows_basis(rows, columns=6):
    if not rows:
        return []
    m, rank = fmpq_mat(rows).rref()
    return [tuple(m[i, j] for j in range(columns)) for i in range(rank)]


def pivots(rows):
    return [next(i for i, x in enumerate(row) if x) for row in rows]


def kernel(rows, columns):
    rr = rows_basis(rows, columns)
    ps = pivots(rr)
    result = []
    for j in range(columns):
        if j in ps:
            continue
        v = [fmpq(0) for _ in range(columns)]
        v[j] = fmpq(1)
        for i, p in enumerate(ps):
            v[p] = -rr[i][j]
        result.append(tuple(v))
    return result


def multiply(table, v, w):
    ans = [fmpq(0) for _ in range(6)]
    for i, a in enumerate(v, 1):
        if a:
            for j, b in enumerate(w, 1):
                k = table[7 * i + j]
                if b and k:
                    ans[k - 1] += a * b
    return tuple(ans)


def subtract_subspace(v, subspace):
    v = list(v)
    for row, p in zip(subspace, pivots(subspace)):
        a = v[p]
        if a:
            v = [x - a * y for x, y in zip(v, row)]
    return tuple(v)


def linear_combination(coefficients, vectors):
    return tuple(sum((a * row[j] for a, row in zip(coefficients, vectors)), fmpq(0))
                 for j in range(6))


def corners(table, radical, square, characters):
    quotient = rows_basis([subtract_subspace(v, square) for v in radical])
    ps = pivots(quotient)
    size = len(quotient)
    left = [subtract_subspace(multiply(table, H, v), square) for v in quotient]
    right = [subtract_subspace(multiply(table, v, H), square) for v in quotient]
    eigenvalues = [sum(a * b for a, b in zip(H, ch)) for ch in characters]
    assert len(set(eigenvalues)) == len(characters)
    result = {}
    for i, lam in enumerate(eigenvalues):
        for j, mu in enumerate(eigenvalues):
            equations = [[left[col][ps[row]] - (lam if row == col else 0)
                          for col in range(size)] for row in range(size)]
            equations += [[right[col][ps[row]] - (mu if row == col else 0)
                           for col in range(size)] for row in range(size)]
            vectors = kernel(equations, size)
            result[i, j] = [linear_combination(v, quotient) for v in vectors]
    assert sum(map(len, result.values())) == size
    square_corner = None
    if len(square) == 1:
        c = square[0]
        lc, rc = multiply(table, H, c), multiply(table, c, H)
        matches = [(i, j) for i, lam in enumerate(eigenvalues)
                   for j, mu in enumerate(eigenvalues)
                   if lc == tuple(lam * x for x in c) and rc == tuple(mu * x for x in c)]
        assert len(matches) == 1
        square_corner = matches[0]
    return result, square_corner


def algebra_invariants(table):
    trace = [0] + [sum(table[7 * s + t] == t for t in range(1, 7))
                   for s in range(1, 7)]
    gram = [[trace[table[7 * s + t]] for t in range(1, 7)] for s in range(1, 7)]
    semisimple_dimension = fmpq_mat(gram).rank()
    characters = []
    for ch in CHARACTERS:
        full = (0,) + ch
        if all(full[table[7 * s + t]] == full[s] * full[t]
               for s in range(2, 7) for t in range(2, 7)):
            characters.append(ch)
    info = dict(semisimple_dimension=semisimple_dimension, characters=characters)
    if len(characters) != semisimple_dimension:
        info['excluded'] = 'nonsplit semisimple quotient: B615'
        return info
    if semisimple_dimension not in (2, 3):
        info['excluded'] = 'split quotient with at least four vertices'
        return info
    radical = kernel(characters, 6)
    assert len(radical) == 6 - semisimple_dimension
    square = rows_basis([multiply(table, v, w) for v in radical for w in radical])
    info.update(radical=radical, square=square)
    if len(square) > 1:
        info['excluded'] = 'radical square dimension at least two'
        return info
    cube = rows_basis([multiply(table, v, w) for v in radical for w in square])
    assert not cube  # a one-dimensional J^2 cannot equal J^3 in a nilpotent ideal
    co, sc = corners(table, radical, square, characters)
    info.update(corners=co, square_corner=sc)
    return info


def serialize(vectors):
    return [[str(x) for x in row] for row in vectors]


def disposition(table, acts, matrices, info):
    if 'excluded' in info:
        return info['excluded'], None
    chars = info['characters']
    socle = tuple(matrices[a][0] for a in acts[1:])
    top = tuple(matrices[a][2] for a in acts[1:])
    e, f = chars.index(top), chars.index(socle)
    assert e != f
    co = info['corners']
    dims = {ij: len(v) for ij, v in co.items() if v}
    family = None
    multiplication_witness = None
    if len(chars) == 3:
        g = next(i for i in range(3) if i not in (e, f))
        if not info['square']:
            if dims == {(f, e): 2, (g, f): 1}:
                family = 'parallel_two_then_one'
            elif dims == {(f, e): 1, (g, e): 1, (f, g): 1}:
                family = 'triangle_bypass'
        elif info['square_corner'] == (e, e) and dims == {(f, e): 1, (e, f): 1}:
            family = 'nakayama_five_times_Q'
    elif (len(info['square']) == 1 and info['square_corner'] == (e, e)
          and dims == {(e, e): 1, (f, e): 1, (e, f): 1}):
        x, a, b = co[e, e][0], co[e, f][0], co[f, e][0]
        xx, ab = multiply(table, x, x), multiply(table, a, b)
        if xx != ZERO and ab != ZERO:
            family = 'square_equals_ab'
            multiplication_witness = dict(x=serialize([x])[0], a=serialize([a])[0],
                                          b=serialize([b])[0], xx=serialize([xx])[0],
                                          ab=serialize([ab])[0])
    if family is None:
        return 'other radical-layer structure: structural exclusion', None
    certificate = dict(
        family=family, characters=chars, top_character=e, socle_character=f,
        radical_basis=serialize(info['radical']), radical_square_basis=serialize(info['square']),
        arrow_corners=[dict(target=i, source=j, dimension=k) for (i, j), k in sorted(dims.items())],
        radical_square_corner=info['square_corner'], multiplication_witness=multiplication_witness,
    )
    return family, certificate


def main():
    start = perf_counter()
    row_data = json.loads((BASE / 'row_actions.json').read_text())
    matrices = [tuple(x['upper_triangular']) for x in row_data['matrices']]
    hmul = row_data['multiplication']
    cache, counts, unit_counts = {}, Counter(), Counter()
    total = 0
    with (BASE / 'pairs.jsonl').open() as source, (BASE / 'survivors.jsonl').open('w') as saved:
        for total, line in enumerate(source, 1):
            pair = json.loads(line)
            table, acts = tuple(pair['table']), pair['actions']
            assert all(acts[table[7 * i + j]] == hmul[acts[i]][acts[j]]
                       for i in range(7) for j in range(7))
            if table not in cache:
                cache[table] = algebra_invariants(table)
            result, certificate = disposition(table, acts, matrices, cache[table])
            counts[result] += 1
            unit_counts[(result, pair['units'])] += 1
            if certificate is not None:
                pair.update(certificate)
                pair['enumeration_line'] = total
                saved.write(json.dumps(pair, separators=(',', ':')) + '\n')
            if total % 2000 == 0:
                print(json.dumps(dict(processed=total, algebras=len(cache), seconds=perf_counter()-start)), flush=True)
    report = dict(
        attribution='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6',
        exact_field='Q; python-flint fmpq_mat, with no modular rank substitution',
        pairs=total, distinct_actual_monoids=len(cache), seconds=perf_counter()-start,
        counts=dict(sorted(counts.items())),
        counts_by_unit_group=[dict(disposition=k, units=u, count=n)
                              for (k, u), n in sorted(unit_counts.items())],
    )
    (BASE / 'classification_counts.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2), flush=True)


if __name__ == '__main__':
    main()
