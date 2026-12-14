"""Exact contracted-algebra census rebuilt from the fresh zero-seven tables.

Source-exposed reconstruction. The source d_six_quotient_algebras.py and
the later algebra-basis recognition have been read. No historical output
is input; counts are consequences of exhausting the fresh tables.
"""
from collections import Counter, defaultdict
from itertools import product, permutations
from math import gcd, lcm
from pathlib import Path
import csv
import gzip
import json
import sys
import time

try:
    import flint
except ModuleNotFoundError:
    sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'work_notes/python_deps'))
    import flint
import numpy as np
from source_conventions import canonical_source

HERE = Path(__file__).parent
D = 6
UNIT = (1, 0, 0, 0, 0, 0)
ZERO = (0,) * D
ELEMENTS = [tuple(int(i == j) for i in range(D)) for j in range(D)]
PATTERNS = np.array([(1,) + v + (0,) for v in product((-1, 0, 1), repeat=5)], dtype=np.int64)
PAIR_VALUES = np.array([[v[i] * v[j] for i, j in product(range(D), repeat=2)]
                        for v in PATTERNS], dtype=np.int64)


def primitive(row):
    denominator = lcm(*(int(x.denominator) for x in row))
    values = [int(x * denominator) for x in row]
    divisor = gcd(*values)
    return tuple(x // divisor for x in values)


def span(rows, n=D):
    rows = list(rows)
    if not rows:
        return ()
    reduced, rank = flint.fmpq_mat(rows).rref()
    return tuple(primitive([reduced[i, j] for j in range(n)]) for i in range(rank))


def null_rows(rows, n=D):
    if not rows:
        return tuple(tuple(int(i == j) for i in range(n)) for j in range(n))
    reduced, rank = flint.fmpq_mat(rows).rref()
    pivots = [next(j for j in range(n) if reduced[i, j]) for i in range(rank)]
    basis = []
    for j in range(n):
        if j in pivots:
            continue
        v = [flint.fmpq(0)] * n
        v[j] = flint.fmpq(1)
        for i, p in enumerate(pivots):
            v[p] = -reduced[i, j]
        basis.append(v)
    return span(basis, n)


def multiply(v, w, table):
    out = [0] * D
    for i, a in enumerate(v):
        if a:
            for j, b in enumerate(w):
                z = table[i][j]
                if b and z >= 0:
                    out[z] += a * b
    return tuple(out)


def product_span(left, right, table):
    return span(multiply(a, b, table) for a in left for b in right)


def lift_idempotents(characters, table):
    count = len(characters)
    remainder = UNIT
    answer = []
    for chosen in range(count - 1):
        equations = [list(c) + [int(i == chosen)] for i, c in enumerate(characters)]
        reduced, rank = flint.fmpq_mat(equations).rref()
        assert rank == count
        x = [flint.fmpq(0)] * D
        for i in range(rank):
            p = next(j for j in range(D) if reduced[i, j])
            x[p] = reduced[i, D]
        x = multiply(multiply(remainder, x, table), remainder, table)
        for _ in range(4):
            square = multiply(x, x, table)
            if square == x:
                break
            cube = multiply(square, x, table)
            x = tuple(3 * a - 2 * b for a, b in zip(square, cube))
        assert multiply(x, x, table) == x
        answer.append(x)
        remainder = tuple(a - b for a, b in zip(remainder, x))
    answer.append(remainder)
    assert tuple(sum(e[i] for e in answer) for i in range(D)) == UNIT
    assert all(multiply(e, f, table) == (e if i == j else ZERO)
               for i, e in enumerate(answer) for j, f in enumerate(answer))
    return answer


def recognize_pd2_algebra(record, idempotents):
    """Recognize the two named algebra types before any row-module gate."""
    table, radical = record['contracted_table'], record['radical_basis']
    components = record['radical_components']
    r = len(idempotents)
    if r not in (2, 3) or record['radical_power_dimensions'][-2:] != [1, 0]:
        return None
    def corner(i, j):
        return span(multiply(multiply(idempotents[i], v, table), idempotents[j], table)
                    for v in radical)
    for i in range(r):
        for j in range(r):
            if i == j or components[i][j] != 1 or components[j][i] != 1:
                continue
            a, b = corner(i, j)[0], corner(j, i)[0]
            c = multiply(a, b, table)
            if not any(c) or any(multiply(b, a, table)):
                continue
            e, f = idempotents[i], idempotents[j]
            if r == 3:
                zindex = next(k for k in range(r) if k not in (i, j))
                z = idempotents[zindex]
                basis, names = [e, f, a, b, c, z], ['e', 'f', 'a', 'b', 'c', 'z']
                support = [(i, i), (j, j), (i, j), (j, i), (i, i), (zindex, zindex)]
                nonzero = {(2, 3): c}
                family = 'Nakayama5_times_Q'
            else:
                x = next((v for v in corner(i, i) if len(span([c, v])) == 2), None)
                if x is None:
                    continue
                square = multiply(x, x, table)
                if not any(square) or len(span([c, square])) != 1:
                    continue
                p = next(k for k in range(D) if c[k])
                scale = flint.fmpq(square[p]) / flint.fmpq(c[p])
                a = tuple(scale * y for y in a)
                c = square
                basis, names = [e, f, x, a, b, c], ['e', 'f', 'x', 'a', 'b', 'c']
                support = [(i, i), (j, j), (i, i), (i, j), (j, i), (i, i)]
                nonzero = {(2, 2): c, (3, 4): c}
                family = 'loop_cycle6'
            if len(span(basis)) != 6:
                continue
            rad_indices = [k for k, name in enumerate(names) if name in ('x', 'a', 'b', 'c')]
            if any(multiply(basis[k], basis[l], table) != nonzero.get((k, l), ZERO)
                   for k in rad_indices for l in rad_indices):
                continue
            if any(multiply(vertex, v, table) != (v if h == u else ZERO)
                   or multiply(v, vertex, table) != (v if h == w else ZERO)
                   for v, (u, w) in zip(basis, support)
                   for h, vertex in enumerate(idempotents)):
                continue
            return {'family': family, 'basis_names': names,
                    'basis': [[str(x) for x in v] for v in basis]}
    return None


def classify(table):
    zero = next(z for z in range(7) if all(table[z][i] == table[i][z] == z for i in range(7)))
    names = [i for i in range(7) if i != zero]
    index = {x: i for i, x in enumerate(names)}
    contracted = [[index.get(table[a][b], -1) for b in names] for a in names]
    trace = [sum(contracted[a][b] == b for b in range(D)) for a in range(D)]
    gram = [[trace[contracted[a][b]] if contracted[a][b] >= 0 else 0
             for b in range(D)] for a in range(D)]
    semidim = len(span(gram))
    radical = null_rows(gram)
    assert len(radical) == D - semidim
    assert span(list(radical) + list(product_span(ELEMENTS, radical, contracted))
                + list(product_span(radical, ELEMENTS, contracted))) == radical
    powers = [radical]
    while powers[-1]:
        powers.append(product_span(powers[-1], radical, contracted))
        assert len(powers) <= 7
    indices = np.array([contracted[i][j] if contracted[i][j] >= 0 else D
                        for i, j in product(range(D), repeat=2)], dtype=np.int64)
    characters = [tuple(int(x) for x in row[:D]) for row in
                  PATTERNS[np.all(PATTERNS[:, indices] == PAIR_VALUES, axis=1)]]
    record = {'zero': zero, 'contracted_table': contracted,
              'semisimple_dimension': semidim, 'radical_basis': radical,
              'radical_power_dimensions': [len(p) for p in powers], 'characters': characters}
    if semidim == 1:
        record['status'] = 'local'
    elif not radical:
        record['status'] = 'semisimple'
    elif len(characters) != semidim or len(span(characters)) != semidim:
        record['status'] = 'nonsplit_or_nonbasic'
    else:
        idempotents = lift_idempotents(characters, contracted)
        quiver, components = [], []
        for e in idempotents:
            qrow, crow = [], []
            for f in idempotents:
                space = span(multiply(multiply(e, v, contracted), f, contracted) for v in radical)
                qrow.append(len(span(list(space) + list(powers[1]))) - len(powers[1]))
                crow.append(len(space))
            quiver.append(qrow)
            components.append(crow)
        r = len(idempotents)
        qkey = min(tuple(quiver[p[i]][p[j]] for i, j in product(range(r), repeat=2))
                   for p in permutations(range(r)))
        record.update(status='split_basic', quiver=quiver, quiver_canonical=qkey,
                      radical_components=components,
                      vertex_idempotents=[[str(x) for x in e] for e in idempotents])
        record['raw_pd2_algebra_type'] = recognize_pd2_algebra(record, idempotents)
    return record


def main():
    start = time.monotonic()
    counts, raw_types = Counter(), Counter()
    raw_type_isoclasses = defaultdict(set)
    seen = set()
    number = 0
    with (HERE / 'source_convention_zero_seven.tsv').open() as source, \
            gzip.open(HERE / 'contracted_algebras.jsonl.gz', 'wt') as target:
        for census_index, row in enumerate(csv.DictReader(source, delimiter='\t')):
            word = row['table']
            table = [[int(word[7 * i + j]) for j in range(7)] for i in range(7)]
            for opposite in (False, True):
                oriented = [list(r) for r in zip(*table)] if opposite else table
                key = tuple(map(tuple, oriented))
                if key in seen:
                    continue
                seen.add(key)
                record = classify(oriented)
                record.update(index=number, census_index=census_index, opposite=opposite,
                              monoid_isomorphism_key=canonical_source(oriented))
                number += 1
                counts[record['status']] += 1
                raw = record.get('raw_pd2_algebra_type')
                if raw:
                    raw_types[raw['family']] += 1
                    raw_type_isoclasses[raw['family']].add(record['monoid_isomorphism_key'])
                target.write(json.dumps(record) + '\n')
            if census_index % 1000 == 0:
                print('algebras', census_index, 'literal_records', number,
                      dict(counts), 'seconds', round(time.monotonic() - start, 2), flush=True)
    summary = {'literal_oriented_records': number, 'counts': dict(counts),
               'named_algebra_types_before_row_gate_literal': dict(raw_types),
               'named_algebra_types_before_row_gate_monoid_isoclasses':
                   {k: len(v) for k, v in raw_type_isoclasses.items()},
               'seconds': time.monotonic() - start}
    (HERE / 'algebra_summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == '__main__':
    main()
