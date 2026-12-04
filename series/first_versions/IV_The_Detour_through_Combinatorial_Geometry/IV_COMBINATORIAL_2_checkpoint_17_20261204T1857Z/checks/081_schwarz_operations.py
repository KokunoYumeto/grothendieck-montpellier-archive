"""Exact writer certificate for unit 081, reconstructed from definitions.

No source verdict or coverage row is generated here. The finite computations
supplement the prose proofs; Roman'kov and the compact lifting theorem are
not inferred from a finite test. Run with the Python standard library.
"""
from collections import Counter, deque
from itertools import permutations, product
from math import gcd
from pathlib import Path
import json

RESULTS = []


def record(name, **data):
    RESULTS.append(dict(name=name, status="PASS", **data))
    print(name, "PASS", flush=True)


def red(w):
    stack = []
    for t in w:
        if stack and stack[-1] == -t:
            stack.pop()
        else:
            stack.append(t)
    return tuple(stack)


def cat(*words):
    return red(t for w in words for t in w)


def inverse(w):
    return tuple(-t for t in reversed(w))


def subst(w, f):
    return cat(*(f[t - 1] if t > 0 else inverse(f[-t - 1]) for t in w))


def compose(f, g):
    return tuple(subst(w, f) for w in g)


x, y = (1,), (2,)
z = inverse(cat(x, y))
Id = (x, y)
R = (inverse(x), y)
P = (inverse(y), inverse(x))
C = (y, z)
assert compose(R, compose(P, R)) == (y, x)
assert compose(C, compose(R, P)) == (cat(x, y), y)
assert compose(C, compose(C, C)) == Id
assert compose(P, P) == Id
R02 = (inverse(x), cat(x, x, y))
S = compose(R, R02)
assert S == (x, cat(inverse(x), inverse(x), y))
assert compose(S, (x, cat(x, x, y))) == Id
assert subst(z, S) == cat(z, x, x)
record("free-word Nielsen generators and the source shear", identities=7)


def commword(a, b):
    return cat(a, b, inverse(a), inverse(b))


c = commword(x, y)
assert commword(y, x) == inverse(c)
assert commword(inverse(x), y) == cat(inverse(x), inverse(c), x)
assert commword(x, inverse(y)) == cat(inverse(y), inverse(c), y)
assert commword(y, z) == cat(inverse(cat(x, y)), c, x, y)
assert commword(x, z) == cat(inverse(y), inverse(c), y)
record("all displayed peripheral commutator identities", identities=5)


def perm_mul(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def perm_parity(a):
    return sum(a[i] > a[j] for i in range(len(a)) for j in range(i + 1, len(a))) % 2


def finite_table(elements, mul):
    index = {x: i for i, x in enumerate(elements)}
    table = [[index[mul(a, b)] for b in elements] for a in elements]
    ident = next(i for i, row in enumerate(table) if row == list(range(len(elements))))
    inv = [next(j for j in range(len(elements)) if table[i][j] == ident) for i in range(len(elements))]
    return table, ident, inv


def generated(table, ident, gens):
    seen = {ident}
    queue = [ident]
    for a in queue:
        for g in gens:
            v = table[a][g]
            if v not in seen:
                seen.add(v)
                queue.append(v)
    return seen


def order(table, ident, a):
    t, n = ident, 0
    while True:
        t = table[t][a]
        n += 1
        if t == ident:
            return n


A4 = [p for p in permutations(range(4)) if not perm_parity(p)]
t4, e4, i4 = finite_table(A4, perm_mul)
o4 = [order(t4, e4, i) for i in range(12)]
gp4 = [(a, b) for a in range(12) for b in range(12) if len(generated(t4, e4, (a, b))) == 12]
types = Counter((o4[a], o4[b], o4[i4[t4[a][b]]]) for a, b in gp4)
assert len(gp4) == 96
assert types == {(3, 3, 2): 24, (3, 2, 3): 24, (2, 3, 3): 24, (3, 3, 3): 24}
inner_orbits = []
remaining = set(gp4)
while remaining:
    a, b = next(iter(remaining))
    orbit = {(t4[t4[g][a]][i4[g]], t4[t4[g][b]][i4[g]]) for g in range(12)}
    assert len(orbit) == 12
    inner_orbits.append(orbit)
    remaining -= orbit
assert len(inner_orbits) == 8
S4 = list(permutations(range(4)))
lookup4 = {p: i for i, p in enumerate(A4)}
remaining = set(gp4)
full_orbits = []
while remaining:
    a, b = next(iter(remaining))
    orbit = set()
    for g in S4:
        gi = tuple(g.index(j) for j in range(4))
        orbit.add((lookup4[perm_mul(perm_mul(g, A4[a]), gi)],
                   lookup4[perm_mul(perm_mul(g, A4[b]), gi)]))
    assert len(orbit) == 24
    full_orbits.append(orbit)
    remaining -= orbit
assert len(full_orbits) == 4
record("tetrahedral pair counts and the three marking sets", pairs=96,
       inner_classes=8, full_classes=4, type_counts={str(k): v for k, v in types.items()})


def cycle(n, entries):
    a = list(range(n))
    for i, j in zip(entries, entries[1:] + entries[:1]):
        a[i - 1] = j - 1
    return tuple(a)


aa, bb = cycle(4, [1, 2, 3]), cycle(4, [1, 2, 4])
assert perm_mul(aa, bb) == perm_mul(cycle(4, [1, 3]), cycle(4, [2, 4]))
assert perm_mul(tuple(aa.index(j) for j in range(4)), bb) == cycle(4, [2, 4, 3])
record("worked tetrahedral packet transition", original_type=[3, 3, 2], new_type=[3, 3, 3])

exp_units = {}
for n, expected in [(6, 2), (12, 4), (30, 8), (60, 16)]:
    units = [u for u in range(n) if gcd(u, n) == 1]
    assert len(units) == expected
    exp_units[n] = units
assert exp_units[6] == [1, 5]
record("finite exponent unit groups", units=exp_units)

S3 = list(permutations(range(3)))
t3, e3, i3 = finite_table(S3, perm_mul)
counts = Counter()
for a in range(6):
    for b in range(6):
        if len(generated(t3, e3, (a, b))) == 6:
            counts[(perm_parity(S3[a]), perm_parity(S3[b]))] += 1
assert counts == {(0, 1): 6, (1, 0): 6, (1, 1): 6}
record("Gaschutz generating-lift count for S3 to C2", counts={str(k): v for k, v in counts.items()})


def matrix2_mul(a, b, n):
    return ((a[0] * b[0] + a[1] * b[2]) % n,
            (a[0] * b[1] + a[1] * b[3]) % n,
            (a[2] * b[0] + a[3] * b[2]) % n,
            (a[2] * b[1] + a[3] * b[3]) % n)


for n in (2, 3, 4, 5, 6, 8, 9, 10, 12):
    target = {a for a in product(range(n), repeat=4) if (a[0] * a[3] - a[1] * a[2]) % n == 1}
    gens = [(1, 1, 0, 1), (1, 0, 1, 1)]
    seen = {(1, 0, 0, 1)}
    queue = list(seen)
    for a in queue:
        for g in gens:
            b = matrix2_mul(a, g, n)
            if b not in seen:
                seen.add(b)
                queue.append(b)
    assert seen == target
    record(f"elementary SL2 generation modulo {n}", order=len(seen))

gl5 = [a for a in product(range(5), repeat=4) if (a[0] * a[3] - a[1] * a[2]) % 5]
discrete5 = [a for a in gl5 if (a[0] * a[3] - a[1] * a[2]) % 5 in (1, 4)]
assert (2, 0, 0, 1) in gl5 and (2, 0, 0, 1) not in discrete5
assert (len(gl5), len(discrete5)) == (480, 240)
record("C5 squared determinant obstruction", full=480, determinant_sign_subgroup=240)

for p, r in [(2, 1), (2, 2), (3, 1)]:
    n = p ** (r + 1)
    mats = [a for a in product(range(n), repeat=4) if gcd(a[0] * a[3] - a[1] * a[2], n) == 1]
    seeds = [v for v in product(range(p ** r), repeat=2) if v != (0, 0)]
    orbit = {((m[0] * v[0] + m[1] * v[1]) % n, (m[2] * v[0] + m[3] * v[1]) % n)
             for m in mats for v in seeds}
    missed = {v for v in product(range(n), repeat=2) if v != (0, 0)} - orbit
    expected = {(p ** r * i, p ** r * j) for i, j in product(range(p), repeat=2) if (i, j) != (0, 0)}
    assert missed == expected
    record(f"Roman'kov finite augmentation layer p={p}, r={r}",
           ambient_dimension=n*n-1, generated_dimension=len(orbit), missing=len(missed),
           note="Independent basis vectors indexed by nonzero group elements; illustrative finite layer only.")


# The 256 matrices are encoded independently by their five binary row masks.
def hmatrix(code):
    a, b, c, d, e, f, g, h = [(code >> i) & 1 for i in range(8)]
    return (1 + (a << 1) + (c << 2) + (d << 3) + (e << 4),
            2 + (a << 2) + (f << 3) + (g << 4),
            4 + (b << 3) + (h << 4), 8 + (b << 4), 16)


def binary_matrix_mul(a, b):
    result = []
    for row in a:
        v = 0
        for k in range(5):
            if (row >> k) & 1:
                v ^= b[k]
        result.append(v)
    return tuple(result)


hmats = [hmatrix(i) for i in range(256)]
ht, he, hi = finite_table(hmats, binary_matrix_mul)
assert he == 0
D = [j for j in range(256) if j & 0b10000111 == 0]
assert len(D) == 16
assert all(ht[i][j] == i ^ j for i in D for j in D)
powers = [[0] * 9 for _ in range(256)]
for a in range(256):
    for k in range(1, 9):
        powers[a][k] = ht[powers[a][k - 1]][a]
    assert powers[a][8] == 0
    assert powers[a][4] == ((a & 1) * ((a >> 1) & 1)) << 4
    assert all(ht[powers[a][4]][b] == ht[b][powers[a][4]] for b in range(256))
assert any(powers[a][4] != 0 for a in range(256))
record("order-256 matrix group, elementary abelian D and exponent eight", products=65536, D_order=16)

for m in range(256):
    a, b = m & 1, (m >> 1) & 1
    for v in D:
        d, e, f, g = (v >> 3) & 1, (v >> 4) & 1, (v >> 5) & 1, (v >> 6) & 1
        out = ((d ^ a*f) << 3) | ((e ^ a*g ^ b*d ^ a*b*f) << 4) | (f << 5) | ((g ^ b*f) << 6)
        assert ht[ht[m][v]][hi[m]] == out
record("full normal-subgroup conjugation formula", cases=256*16)

quotient = lambda m: (m & 1, (m >> 2) & 1, (m >> 1) & 1, (m >> 7) & 1)
for u in range(256):
    a, c, b, h = quotient(u)
    for v in range(256):
        A, Cc, B, Hh = quotient(v)
        assert quotient(ht[u][v]) == (a ^ A, c ^ Cc ^ a*A, b ^ B, h ^ Hh ^ b*B)
record("C4 squared quotient law", products=65536)

def hcomm(a, b):
    return ht[ht[ht[a][b]][hi[a]]][hi[b]]


def iota(pair):
    k = hcomm(*pair)
    assert (k >> 5) & 1
    return ((k >> 4) & 1) ^ (((k >> 3) & 1) * ((k >> 6) & 1))


X = 1
for t in range(2):
    Y = 2 | (t << 6)
    K = hcomm(X, Y)
    assert K == (1 << 5) | (1 << 6) | (t << 4)
    assert len(generated(ht, 0, (X, Y))) == 256
    assert ht[ht[X][K]][hi[X]] ^ K == (1 << 3) | (1 << 4)
    assert ht[ht[Y][K]][hi[Y]] ^ K == 1 << 6
    assert ht[ht[Y][(1 << 3) | (1 << 4)]][hi[Y]] == 1 << 3
    assert iota((X, Y)) == t
record("both generating seeds and their entire constructive D calculation", seeds=2)

all_gen = []
subgroup_sizes = Counter()
for a in range(256):
    for b in range(256):
        size = len(generated(ht, 0, (a, b)))
        subgroup_sizes[size] += 1
        if size == 256:
            all_gen.append((a, b))
            assert (a & 1)*((b >> 1) & 1) ^ (b & 1)*((a >> 1) & 1)
assert len(all_gen) == 24576
assert Counter(iota(pair) for pair in all_gen) == {0: 12288, 1: 12288}
record("all 65536 matrix pairs generated explicitly", generating_pairs=24576,
       invariant_fibres={0: 12288, 1: 12288}, subgroup_size_histogram=dict(subgroup_sizes))

comm_classes = set()
for k in D:
    if (k >> 5) & 1:
        orbit = frozenset(ht[ht[m][k]][hi[m]] for m in range(256))
        assert len(orbit) == 4
        comm_classes.add(orbit)
assert len(comm_classes) == 2
record("exact two conjugacy classes of possible generating commutators", classes=2, sizes=[4, 4])

perms3 = list(permutations(range(3)))


def moves(pair):
    a, b = pair
    triple = [a, b, hi[ht[a][b]]]
    result = []
    for s in perms3:
        tr = [triple[s[i]] for i in range(3)]
        if perm_parity(s):
            tr = [hi[t] for t in tr]
        assert ht[ht[tr[0]][tr[1]]][tr[2]] == 0
        result.append((tr[0], tr[1]))
    for i, j in [(0, 1), (0, 2), (1, 2)]:
        for coordinate in (i, j):
            for exponent in (3, 5, 7):
                tr = triple[:]
                tr[coordinate] = powers[tr[coordinate]][exponent]
                omitted = 3 - i - j
                if omitted == 0:
                    tr[0] = hi[ht[tr[1]][tr[2]]]
                elif omitted == 1:
                    tr[1] = ht[hi[tr[0]]][hi[tr[2]]]
                else:
                    tr[2] = hi[ht[tr[0]][tr[1]]]
                assert ht[ht[tr[0]][tr[1]]][tr[2]] == 0
                result.append((tr[0], tr[1]))
    return result


gen_set = set(all_gen)
remaining = set(all_gen)
orbits = []
checked = 0
while remaining:
    start = min(remaining)
    seen = {start}
    queue = [start]
    for pair in queue:
        value = iota(pair)
        for new in moves(pair):
            assert new in gen_set
            assert iota(new) == value
            checked += 1
            if new not in seen:
                seen.add(new)
                queue.append(new)
    orbits.append(len(seen))
    remaining -= seen
assert sorted(orbits) == [12288, 12288]
record("every signed move and every coordinate odd power in all three bases",
       checked_moves=checked, elementary_orbits=sorted(orbits))

out = dict(unit="081", convention="right-to-left composition; [A,B]=ABA^-1B^-1; exact arithmetic",
           results=RESULTS, all_pass=True, record_count=len(RESULTS))
Path(__file__).with_suffix('.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(dict(all_pass=True, records=len(RESULTS))))
