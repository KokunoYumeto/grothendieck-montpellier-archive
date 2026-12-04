"""Independent exact audit of the examples and conventions in unit 007.

No writer certificate is imported. General categorical and sheaf arguments
are assessed separately in the accompanying authored audit report.
"""
from itertools import permutations, product
from pathlib import Path
import json
import sympy as sp


G = list(permutations(range(3)))
one = tuple(range(3))


def mul(a, b):
    return tuple(a[b[i]] for i in range(3))


def inv(a):
    return tuple(a.index(i) for i in range(3))


def subgroup(S):
    return one in S and all(mul(a, b) in S for a in S for b in S)


subs = [frozenset(G[i] for i in range(6) if (mask >> i) & 1)
        for mask in range(64)]
subs = [H for H in subs if subgroup(H)]
assert len(subs) == 6


def cosets(H):
    return sorted({frozenset(mul(a, h) for h in H) for a in G},
                  key=lambda c: sorted(c))


def left_action(C, a):
    return tuple(C.index(frozenset(mul(a, x) for x in c)) for c in C)


action_rows = []
for H in subs:
    C = cosets(H)
    A = {a: left_action(C, a) for a in G}
    core = set.intersection(*(set(mul(mul(a, h), inv(a)) for h in H) for a in G))
    kernel = {a for a in G if A[a] == tuple(range(len(C)))}
    assert kernel == core
    normalizer = {a for a in G if {mul(mul(inv(a), h), a) for h in H} == H}
    centralizer = [p for p in permutations(range(len(C)))
                   if all(tuple(p[A[a][i]] for i in range(len(C))) ==
                          tuple(A[a][p[i]] for i in range(len(C))) for a in G)]
    assert len(centralizer) == len(normalizer) // len(H)
    for a in normalizer:
        right_inverse = tuple(C.index(frozenset(mul(mul(next(iter(c)), inv(a)), h)
                                                  for h in H)) for c in C)
        assert right_inverse in centralizer
    action_rows.append({'subgroup_order': len(H), 'cosets': len(C),
                        'core_order': len(core), 'commuting_automorphisms': len(centralizer)})
    for K in subs:
        D = cosets(K)
        B = {a: left_action(D, a) for a in G}
        fixed = [j for j in range(len(D)) if all(B[h][j] == j for h in H)]
        for j in fixed:
            f = tuple(B[next(iter(c))][j] for c in C)
            for i, c in enumerate(C):
                assert all(B[g][j] == f[i] for g in c)
            assert all(f[A[a][i]] == B[a][f[i]] for a in G for i in range(len(C)))

# Left-torsor commuting maps are right multiplications and reverse products.
for a, b, g in product(G, repeat=3):
    assert mul(mul(g, b), a) == mul(g, mul(b, a))

# Right-torsor commuting maps are left multiplications; basepoint conjugates.
for s, a, g in product(G, repeat=3):
    # The point s*g has old coordinates s*g and new coordinates g.
    from_new_origin = mul(mul(s, a), g)
    from_old_origin = mul(mul(mul(s, a), inv(s)), mul(s, g))
    assert from_new_origin == from_old_origin


def orbit_classes(items, moves):
    remaining = set(items)
    answer = []
    while remaining:
        start = next(iter(remaining))
        orbit = {start}
        pending = [start]
        while pending:
            p = pending.pop()
            for q in moves(p):
                if q not in orbit:
                    orbit.add(q)
                    pending.append(q)
        remaining -= orbit
        answer.append(frozenset(orbit))
    return answer


classes = orbit_classes(product(range(4), range(2)),
                        lambda z: [((z[0] + g) % 4, (z[1] - g) % 2) for g in range(4)])
assert len(classes) == 2 and sorted(map(len, classes)) == [4, 4]
for c in classes:
    assert len({(a + e) % 2 for a, e in c}) == 1
markings = [tuple((a + e) % 2 for e in range(2)) for a in range(4)]
assert markings[0] == markings[2] and markings[1] == markings[3]
assert len(set(markings)) == 2

# Extension and subsequent association, reduced independently to triples.
triples = list(product(range(4), range(2), range(2)))
extended = orbit_classes(triples, lambda z:
    [((z[0] + g) % 4, (z[1] - g) % 2, z[2]) for g in range(4)] +
    [(z[0], (z[1] + h) % 2, (z[2] - h) % 2) for h in range(2)])
assert len(extended) == 2
assert all(len({(a + h + x) % 2 for a, h, x in c}) == 1 for c in extended)


def f4mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 4:
            a ^= 7
    return r


def frob(a):
    return f4mul(a, a)


for a, b in product(range(4), repeat=2):
    assert frob(a ^ b) == (frob(a) ^ frob(b))
    assert frob(f4mul(a, b)) == f4mul(frob(a), frob(b))
    assert frob(frob(a)) == a
for a, x, y in product(range(4), repeat=3):
    assert (frob(f4mul(a, x)), frob(f4mul(a, y))) == (
        f4mul(frob(a), frob(x)), f4mul(frob(a), frob(y)))

triangle = sp.Matrix([[1, -sp.Rational(1, 2), -sp.Rational(1, 2)],
                      [0, sp.sqrt(3)/2, -sp.sqrt(3)/2]])
assert triangle.rank() == 2
assert triangle.nullspace() == [sp.Matrix([1, 1, 1])]
zero_sum_basis = sp.Matrix([[1, 0], [-1, 1], [0, -1]])
assert (triangle * zero_sum_basis).det() != 0

report = {
    'S3_subgroups': action_rows,
    'all_36_fixed_point_hom_space_pairs': 'checked by actual action maps',
    'opposite_multiplication_and_origin_conjugation': 'all S3 triples',
    'C4_C2_associated_classes': [sorted(c) for c in classes],
    'C4_C2_extension_associativity': 'two consistent triple quotient classes',
    'F4_semilinear_field_and_module_transport': 'all scalar/vector inputs checked',
    'triangle_permutation_plane': 'rank two; constants kernel; zero-sum restriction invertible',
    'scope': 'finite and exact examples only; general torsor, category and cohomology proofs independently read'
}
target = Path(__file__).with_suffix('.json')
target.write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report))
