"""Exact finite calculations for unit 083; no source or coverage verdicts.

Constructs free-word substitutions, the six coordinate inversions, the
dihedral detector, finite matrix images, and nonabelian exponent controls.
It neither imports the source paper's checker nor reads the chapter.
"""
from collections import deque
from itertools import permutations, product
from math import gcd, lcm
from pathlib import Path
import json

records = []


def record(name, **data):
    records.append(dict(name=name, status="PASS", **data))


def word(*parts):
    out = []
    for part in parts:
        for letter in part:
            if out and out[-1] == -letter:
                out.pop()
            else:
                out.append(letter)
    return tuple(out)


def inverse(w):
    return tuple(-x for x in reversed(w))


def subst(alpha, w):
    return word(*(alpha[x - 1] if x > 0 else inverse(alpha[-x - 1]) for x in w))


def compose(alpha, beta):
    return tuple(subst(alpha, w) for w in beta)


X, Y = (1,), (2,)
I = (X, Y)
H = (X, Y, (-2, -1))


def perm_sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))


def pc(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def pi(p):
    return tuple(p.index(i) for i in range(len(p)))


S3 = list(permutations(range(3)))
signed = {
    p: tuple(H[p[i]] if perm_sign(p) == 1 else inverse(H[p[i]]) for i in range(2))
    for p in S3
}
for p, q in product(S3, repeat=2):
    assert compose(signed[p], signed[q]) == signed[pc(p, q)]
record("signed permutation substitutions", group_law_pairs=36)

labels = [((0, 1), 0), ((0, 1), 1), ((1, 2), 1), ((1, 2), 2), ((0, 2), 0), ((0, 2), 2)]
inversions = [
    ((-1,), Y),
    (X, (-2,)),
    ((1, 2, 2), (-2,)),
    ((-2, -1, -2), Y),
    ((-1,), (1, 1, 2)),
    (X, (-1, -2, -1)),
]
for (J, i), alpha in zip(labels, inversions):
    assert compose(alpha, alpha) == I
    for j in J:
        assert subst(alpha, H[j]) == (inverse(H[j]) if i == j else H[j])
    assert word(*(subst(alpha, h) for h in H)) == ()
for p, ((J, i), alpha) in product(S3, zip(labels, inversions)):
    target = (tuple(sorted(p[j] for j in J)), p[i])
    assert compose(compose(signed[p], alpha), signed[pi(p)]) == inversions[labels.index(target)]
assert len(set(inversions)) == 6
record("six inversions derived in their own bases", inversions=6, conjugacy_identities=36)


def abelian(alpha):
    a = [sum(x == 1 for x in w) - sum(x == -1 for x in w) for w in alpha]
    b = [sum(x == 2 for x in w) - sum(x == -2 for x in w) for w in alpha]
    return (a[0], a[1], b[0], b[1])


def mm(A, B, n=None):
    a, b, c, d = A
    e, f, g, h = B
    v = (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)
    return tuple(x % n for x in v) if n is not None else v


matrices = list(map(abelian, inversions))
assert matrices == [(-1, 0, 0, 1), (1, 0, 0, -1), (1, 0, 2, -1), (-1, 0, -2, 1), (-1, 2, 0, 1), (1, -2, 0, -1)]
assert len({tuple(x % 3 for x in A) for A in matrices}) == 6
commuting = []
for i, j in product(range(6), repeat=2):
    expected = labels[i][0] == labels[j][0]
    assert (compose(inversions[i], inversions[j]) == compose(inversions[j], inversions[i])) == expected
    assert (mm(matrices[i], matrices[j], 3) == mm(matrices[j], matrices[i], 3)) == expected
    if expected:
        commuting.append([i + 1, j + 1])
record("complete commuting criterion", ordered_pairs=36, commuting_pairs=commuting)

R, Q = inversions[0], inversions[3]
assert compose(R, Q) == ((-2, 1, -2), Y)
assert compose(Q, R) == ((2, 1, 2), Y)
assert tuple(x % 3 for x in abelian(compose(R, Q))) == (1, 0, 1, 1)
assert tuple(x % 3 for x in abelian(compose(Q, R))) == (1, 0, 2, 1)
record("wrong transposition detector", RQ_x=[-2, 1, -2], QR_x=[2, 1, 2], modulus=3)

a = Q
b = compose(inversions[0], inversions[1])
ab = compose(a, b)
assert b == ((-1,), (-2,))
assert ab == compose(b, a) == ((2, 1, 2), (-2,))
assert compose(ab, ab) == I
for p in S3:
    ca = compose(compose(signed[p], a), signed[pi(p)])
    cb = compose(compose(signed[p], b), signed[pi(p)])
    assert compose(compose(ca, cb), compose(ca, cb)) == I
record("missing relation as actual free-word identity", conjugate_relations=6, ab_images=ab)


def factor_reduce(w):
    out = []
    for J, v in w:
        if not v:
            continue
        if out and out[-1][0] == J:
            v ^= out.pop()[1]
            if not v:
                continue
        out.append((J, v))
    return out


formal = [((1, 2), 2), ((0, 1), 3)] * 2
assert factor_reduce(formal) == formal
for k in range(1, 21):
    assert len(factor_reduce(formal * k)) == 4 * k
record("formal reduced-syllable control", initial_syllables=4, powers_checked=20)


def generated_permutations(gens):
    identity = tuple(range(len(gens[0])))
    seen = {identity}
    todo = deque([identity])
    while todo:
        p = todo.popleft()
        for q in gens:
            z = pc(p, q)
            if z not in seen:
                seen.add(z)
                todo.append(z)
    return seen


r = tuple(-t % 4 for t in range(4))
s = tuple((1 - t) % 4 for t in range(4))
D8 = generated_permutations([r, s])
assert len(D8) == 8
rsrs = pc(pc(r, s), pc(r, s))
assert rsrs == (2, 3, 0, 1)
for group in [D8]:
    assert all(pc(g, rsrs) == pc(rsrs, g) for g in group)
record("continuous finite detector", quotient_order=8, abab_image=rsrs)


def units(n):
    return [i for i in range(n) if gcd(i, n) == 1]


for n in range(1, 501):
    assert (set(units(n)) == {1 % n, (-1) % n}) == (n in {1, 2, 3, 4, 6})
record("unit classification finite control", integers_checked=500, surviving_exponents=[1, 2, 3, 4, 6])


def generated_matrices(n, gens):
    ident = (1 % n, 0, 0, 1 % n)
    seen = {ident}
    todo = deque([ident])
    while todo:
        p = todo.popleft()
        for q in gens:
            z = mm(p, q, n)
            if z not in seen:
                seen.add(z)
                todo.append(z)
    return seen


def det(A, n):
    a, b, c, d = A
    return (a * d - b * c) % n


matrix_groups = {}
image_data = []
for n in [2, 3, 4, 5, 6, 8, 12]:
    GL = {A for A in product(range(n), repeat=4) if gcd(det(A, n), n) == 1}
    discrete_expected = {A for A in GL if det(A, n) in {1 % n, (-1) % n}}
    gens = [(0, 1, 1, 0), ((-1) % n, 0, 0, 1), (1, 1, 0, 1)]
    discrete = generated_matrices(n, gens)
    full = generated_matrices(n, gens + [(u, 0, 0, 1) for u in units(n)])
    assert discrete == discrete_expected
    assert full == GL
    fibers = {u: sum(det(A, n) == u for A in GL) for u in units(n)}
    assert len(set(fibers.values())) == 1
    matrix_groups[n] = (GL, discrete)
    image_data.append(dict(n=n, full=len(GL), discrete=len(discrete), determinant_fibers=fibers))
record("complete finite matrix operation images", levels=image_data)

GL4, D4 = matrix_groups[4]
GL12, D12 = matrix_groups[12]
assert len(GL4) == len(D4) == 96
for A in matrix_groups[2][0]:
    assert sum(tuple(x % 2 for x in B) == A for B in GL4) == 16
assert len(GL12) == 4608 and len(D12) == 2304
extra = (5, 0, 0, 1)
assert extra in GL12 and extra not in D12
other = {mm(extra, A, 12) for A in D12}
assert len(other) == 2304 and other.isdisjoint(D12) and other | D12 == GL12
assert {det(A, 12) for A in D12} == {1, 11}
assert {det(A, 12) for A in other} == {5, 7}
assert mm(extra, extra, 12) == (1, 0, 0, 1)
assert {(tuple(x % 4 for x in A), tuple(x % 3 for x in A)) for A in GL12} == set(product(GL4, matrix_groups[3][0]))
record("worked exponent-four and exponent-twelve examples", GL4=96, lift_fibers=16, GL12=4608, discrete12=2304, orbits12=[2304, 2304], determinant_sets=[[1, 11], [5, 7]])


def ppower(p, k):
    z = tuple(range(len(p)))
    for _ in range(k):
        z = pc(z, p)
    return z


def order(p):
    z = p
    k = 1
    while z != tuple(range(len(p))):
        z = pc(z, p)
        k += 1
    return k


def family(A, B, J, u, v):
    C = pi(pc(A, B))
    if J == (0, 1):
        AA, BB = ppower(A, u), ppower(B, v)
    elif J == (1, 2):
        BB, CC = ppower(B, u), ppower(C, v)
        AA = pc(pi(CC), pi(BB))
    elif J == (0, 2):
        AA, CC = ppower(A, u), ppower(C, v)
        BB = pc(pi(AA), pi(CC))
    else:
        raise ValueError(J)
    return AA, BB


nonabelian_controls = []
for G, n, modulus, name in [(D8, 4, 12, "D8"), (set(permutations(range(3))), 6, 30, "S3")]:
    assert lcm(*(order(g) for g in G)) == n
    count = 0
    for A, B, J, u, v in product(G, G, [(0, 1), (1, 2), (0, 2)], units(modulus), units(modulus)):
        assert family(A, B, J, u, v) == family(A, B, J, u % n, v % n)
        assert u % n in {1, n - 1} and v % n in {1, n - 1}
        count += 1
    nonabelian_controls.append(dict(group=name, exponent=n, modulus=modulus, all_pair_operations=count))
record("nonabelian uniform sign reduction controls", targets=nonabelian_controls)

exponents = []
for d, even_only, expected, structure in [(4, True, 6, [2]), (4, False, 12, [2, 2]), (5, True, 30, [2, 4]), (5, False, 60, [2, 2, 4])]:
    G = [p for p in permutations(range(d)) if not even_only or perm_sign(p) == 1]
    e = lcm(*(order(p) for p in G))
    assert e == expected
    if e == 6:
        generators = [5]
    elif e == 12:
        generators = [5, 7]
    elif e == 30:
        generators = [29, 7]
    else:
        generators = [59, 19, 7]
    products = {1}
    for g, k in zip(generators, structure):
        assert pow(g, k, e) == 1 and all(pow(g, j, e) != 1 for j in range(1, k))
        products = {a * pow(g, j, e) % e for a in products for j in range(k)}
    assert products == set(units(e))
    exponents.append(dict(group=("A" if even_only else "S") + str(d), order=len(G), exponent=e, units_structure=structure, unit_generators=generators))
record("source exceptional exponent table control", groups=exponents)

assert len(matrix_groups[2][0]) == 6
assert {tuple(x % 2 for x in abelian(signed[p])) for p in S3} == matrix_groups[2][0]
record("universal exponent-two quotient action", quotient_order=4, signed_image_order=6, unit_group_order=1)

out = Path(__file__).with_suffix('.json')
out.write_text(json.dumps({"scope": "Exact mathematical calculations; no source-reading or coverage inference", "records": records, "count": len(records)}, indent=2) + '\n')
print(json.dumps({"records": len(records), "status": "PASS", "output": str(out)}))
