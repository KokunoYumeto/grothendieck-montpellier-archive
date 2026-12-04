"""Independent exact finite checks for unit 065, written by its non-writing reader.

No chapter-writer checker or supplied computation is imported. Enumerations verify
bounded models and displayed examples; the all-group argument was read separately.
Integer arrays also represent rational arrays after the explicitly stated scaling.
"""
from collections import Counter
from itertools import permutations, product
from math import gcd
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[2]
records = []


def record(name, **details):
    records.append(dict(name=name, status="PASS", **details))


def table(elements, multiply):
    positions = {x: i for i, x in enumerate(elements)}
    T = [[positions[multiply(x, y)] for y in elements] for x in elements]
    n = len(T)
    identity = next(i for i in range(n) if all(T[i][j] == j == T[j][i] for j in range(n)))
    assert all(T[T[a][b]][c] == T[a][T[b][c]] for a, b, c in product(range(n), repeat=3))
    assert all(len(set(row)) == n for row in T)
    assert all(len({T[i][j] for i in range(n)}) == n for j in range(n))
    inverse = [next(j for j in range(n) if T[i][j] == identity == T[j][i]) for i in range(n)]
    return T, identity, inverse


def cyclic(n):
    return table(list(range(n)), lambda a, b: (a + b) % n)


def perm_group(n, even=False):
    elements = list(permutations(range(n)))
    if even:
        elements = [p for p in elements if sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n)) % 2 == 0]
    return elements, table(elements, lambda a, b: tuple(a[b[i]] for i in range(n)))


def convolution(f, g, T):
    out = [0] * len(T)
    for x, u in enumerate(f):
        if u:
            for y, v in enumerate(g):
                if v:
                    out[T[x][y]] += u * v
    return out


def partials(f):
    total = 0
    ans = [0]
    for value in sorted(f, reverse=True):
        total += value
        ans.append(total)
    return ans


def right_cycles(T, d):
    todo = set(range(len(T)))
    cycles = []
    while todo:
        start = min(todo)
        cycle, x = [], start
        while x not in cycle:
            cycle.append(x)
            todo.remove(x)
            x = T[x][d]
        assert x == start
        cycles.append(cycle)
    return cycles


def expected_profile(m, overlap, alpha, beta, n):
    return [alpha + beta] * overlap + [alpha] * (m - overlap) + [beta] * (m - overlap) + [0] * (n - 2 * m + overlap)


S3_elements, S3 = perm_group(3)
_, A4 = perm_group(4, even=True)
D8 = table(list(product(range(4), range(2))), lambda a, b: ((a[0] + (-1) ** a[1] * b[0]) % 4, (a[1] + b[1]) % 2))
groups = [(f"C{n}", cyclic(n)) for n in range(2, 13)] + [("D8", D8), ("S3", S3), ("A4", A4)]
totals = Counter()
for name, (T, e, inverse) in groups:
    n = len(T)
    cycles = {d: right_cycles(T, d) for d in range(n) if d != e}
    maximum = [-1] * (n + 1)
    instances = []
    for mask in range(1 << n):
        A = {i for i in range(n) if mask >> i & 1}
        m = len(A)
        for d, components in cycles.items():
            overlap = len(A & {T[x][d] for x in A})
            full = sum(all(x in A for x in orbit) for orbit in components)
            segments = sum(sum(x in A and orbit[(j - 1) % len(orbit)] not in A for j, x in enumerate(orbit)) for orbit in components)
            assert m - overlap == segments
            maximum[m] = max(maximum[m], overlap)
            instances.append((m, overlap, segments, full))
            f = [int(i in A) for i in range(n)]
            for alpha, beta in [(1, 1), (3, 1), (3, 2)]:
                g = [0] * n
                g[e], g[d] = alpha, beta
                actual = sorted(convolution(f, g, T), reverse=True)
                expected = expected_profile(m, overlap, alpha, beta, n)
                assert actual == expected and sum(actual) == m * (alpha + beta)
                P = partials(actual)
                for k in range(n + 1):
                    formula = (alpha + beta) * min(k, overlap) + alpha * min(max(k - overlap, 0), m - overlap) + beta * min(max(k - m, 0), m - overlap)
                    assert P[k] == formula
                    if alpha == beta == 1:
                        assert P[k] == min(2 * k, k + overlap, 2 * m)
                totals['weighted_profiles'] += 1
                totals['partial_sum_tests'] += n + 1
            totals['support_displacement_pairs'] += 1
    expected_max = [0] + [m if gcd(m, n) > 1 else m - 1 for m in range(1, n + 1)]
    assert maximum == expected_max
    maximizing = 0
    for m, r, segments, full in instances:
        assert (r == maximum[m]) == (segments == m - maximum[m])
        if r == maximum[m]:
            maximizing += 1
            if m and maximum[m] == m:
                assert full > 0 and segments == 0
            elif m:
                assert segments == 1
    totals['maximizing_placements'] += maximizing
    record(name + ': complete subset and displacement enumeration', order=n, support_displacement_pairs=len(instances), maximum_by_cardinality=maximum, maximizing_placements=maximizing, weights=['1,1', '3,1', '3,2 (equivalently 3/2,1 after scaling)'])

# Strict majorization is tested for every abstract feasible overlap pair,
# independently of which particular finite group realizes it.
strict_cases = 0
for m in range(1, 17):
    for r in range(m):
        for R in range(r + 1, m + 1):
            for alpha, beta in [(1, 1), (3, 1), (7, 2)]:
                lo = partials(expected_profile(m, r, alpha, beta, 2 * m))
                hi = partials(expected_profile(m, R, alpha, beta, 2 * m))
                assert all(a <= b for a, b in zip(lo, hi))
                assert hi[r + 1] - lo[r + 1] == beta
                strict_cases += 1
record('every strict overlap comparison through size 16', cases=strict_cases, strict_index='r+1', exact_gap='beta')

# Atom positions are varied independently in a noncommutative group.
T, e, inverse = S3
atom_cases = 0
for mask in range(64):
    A = {i for i in range(6) if mask >> i & 1}
    for b, c in product(range(6), repeat=2):
        if b == c:
            continue
        d = T[c][inverse[b]]
        Ab, Ac = {T[x][b] for x in A}, {T[x][c] for x in A}
        r = len(Ab & Ac)
        assert r == len(A & {T[x][d] for x in A})
        g = [0] * 6
        g[b], g[c] = 3, 1
        assert sorted(convolution([int(i in A) for i in range(6)], g, T), reverse=True) == expected_profile(len(A), r, 3, 1, 6)
        atom_cases += 1
b = S3_elements.index((1, 0, 2)); c = S3_elements.index((1, 2, 0))
d, wrong = T[c][inverse[b]], T[inverse[b]][c]
A = {e, d}
assert len(A & {T[x][d] for x in A}) == 2
assert len(A & {T[x][wrong] for x in A}) == 0
record('noncommutative atom order and wrong-word witness', atom_location_pairs=atom_cases, displacement=S3_elements[d], wrong_word=S3_elements[wrong])

# The elementary Cauchy argument: cyclic orbits of product-one p-tuples.
for name, model in [('S3', S3), ('A4', A4)]:
    T, e, inverse = model
    for p in [2, 3]:
        tuples = set()
        for prefix in product(range(len(T)), repeat=p - 1):
            value = e
            for x in prefix:
                value = T[value][x]
            tuples.add(prefix + (inverse[value],))
        fixed = [u for u in tuples if u == u[1:] + u[:1]]
        assert len(tuples) == len(T) ** (p - 1)
        assert all(u[1:] + u[:1] in tuples for u in tuples)
        assert len(fixed) % p == 0 and len(fixed) > 1
        record(f'Cauchy cyclic action: {name}, p={p}', tuples=len(tuples), fixed_tuples=len(fixed))

# Infinite-order orbits are tested in the actual integers, with no modular wrap.
integer_cases = 0
for mask in range(1 << 9):
    A = {i - 4 for i in range(9) if mask >> i & 1}
    for d in [-3, -2, -1, 1, 2, 3]:
        overlap = len(A & {x + d for x in A})
        starts = sum(x - d not in A for x in A)
        assert len(A) - overlap == starts
        if A:
            assert overlap <= len(A) - 1
            if overlap == len(A) - 1:
                start = next(x for x in A if x - d not in A)
                assert A == {start + j * d for j in range(len(A))}
        integer_cases += 1
record('actual integer segments and equality', support_step_pairs=integer_cases, ambient='Z, not a finite quotient')

# Rational weak competitors may have more nonzero coordinates or smaller mass.
for n, m in [(3, 2), (4, 2), (4, 3)]:
    T, e, inverse = cyclic(n)
    Fs = [v for v in product(range(3), repeat=n) if sum(v) <= 2 * m]
    Gs = [v for v in product(range(5), repeat=n) if max(v) <= 4 and sum(v) <= 6]
    D = m if gcd(m, n) > 1 else m - 1
    bound = [4 * x for x in partials(expected_profile(m, D, 2, 1, n))]
    comparisons = enlarged = reduced = 0
    for f, g in product(Fs, Gs):
        actual = partials(convolution(f, g, T))
        assert all(a <= b for a, b in zip(actual, bound))
        comparisons += 1
        enlarged += sum(v > 0 for v in f) > m or sum(v > 0 for v in g) > 2
        reduced += sum(f) < 2 * m or sum(g) < 6
    record(f'weak half-grid replacements C{n}, m={m}', pairs=comparisons, enlarged_support_pairs=enlarged, reduced_mass_pairs=reduced, scaling='both inputs multiplied by 2; convolution and comparison by 4')

def sparse_convolution(A, b, c, alpha, beta, multiply):
    out = Counter()
    for x in A:
        out[multiply(x, b)] += alpha
        out[multiply(x, c)] += beta
    return sorted(out.values(), reverse=True)

add = lambda x, y: x + y
assert sparse_convolution({0, 1, 2, 3}, 0, 1, 2, 1, add) == [3, 3, 3, 2, 1]
assert sparse_convolution({0, 1, 3, 4}, 0, 1, 2, 1, add) == [3, 3, 2, 2, 1, 1]
assert sparse_convolution({0, 1, 4, 5}, 0, 1, 2, 1, add) == [3, 3, 2, 2, 1, 1]
assert sparse_convolution({0, 3, 6, 1}, 0, 3, 3, 1, lambda a, b: (a + b) % 9) == [4, 4, 4, 3, 1]
assert sparse_convolution({0, 1, 3}, 0, 3, 3, 1, lambda a, b: (a + b) % 6) == [4, 4, 3, 1]
assert sparse_convolution({0, 2, 4}, 0, 2, 3, 1, lambda a, b: (a + b) % 6) == [4, 4, 4]
mixed = lambda a, b: (a[0] + b[0], (a[1] + b[1]) % 2)
assert sparse_convolution({(0, 0), (0, 1)}, (0, 0), (0, 1), 1, 1, mixed) == [2, 2]
assert sparse_convolution({(0, 0), (1, 0)}, (0, 0), (1, 0), 1, 1, mixed) == [2, 1, 1]
T, _, _ = cyclic(4)
assert convolution([2, 1, 1, 0], [4, 2, 2, 0], T) == [10, 8, 10, 4]
record('all displayed numerical profiles', Z=['33321', '332211'], C9='44431', C6=['4431', '444'], mixed_Z_C2=['22', '211'], fractional_C4='(5/2,2,5/2,1)')

result = {'status': 'PASS', 'reviewer': 'root; independent of unit writer', 'date': '2026-12-04', 'source_sha256': hashlib.sha256((ROOT/'book/chapters/065_sharp_two_point_concentration.tex').read_bytes()).hexdigest(), 'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), 'scope': 'Exact bounded examples, exhaustive finite supports and rational weak grids; not a replacement for the general proof.', 'totals': dict(totals), 'records': records}
Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'status': result['status'], 'records': len(records), 'totals': dict(totals)}))
