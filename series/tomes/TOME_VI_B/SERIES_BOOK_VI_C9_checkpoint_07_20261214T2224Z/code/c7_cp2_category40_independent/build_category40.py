"""One specified C40 construction and its exact CP77 identification.

New statement-first construction. No original C40 producer code or target
proof is read. The CP77 side is rebuilt from the already checked printed
annulus multiplication and twelve-pair quotient, not from its resolution.
This program verifies the finite formulas and actual maps only. The
homotopy input is the checked constant-minimal-act compression theorem
and the checked exact CP77 monoid theorem.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path


OUT = Path(__file__).resolve().parent
L = [None, (0, 0), (0, 1), (1, 0), (1, 1)]
O = [(0, 1, 2), (0, 0, 0), (0, 0, 1), (0, 0, 2),
     (1, 1, 1), (1, 1, 2), (2, 2, 2)]
D = [O[i] for i in [1, 2, 4, 6]]
A = [(l, theta) for l in L for theta in (O if l in L[:3] else D)]
AI = {a: i for i, a in enumerate(A)}
STATES = [(a, b, c) for a in range(2) for b in range(a, a + 3)
          for c in range(b, a + 3) if (a, b, c) not in [(1, 2, 2), (1, 3, 3)]]
SI = {s: i for i, s in enumerate(STATES)}
GAMMA = [(j, k) for j in range(2) for k in range(3)]
GI = {g: i for i, g in enumerate(GAMMA)}
CORE = [SI[(i, i, i)] for i in range(2)]


def lmul(l, m):
    if l is None:
        return m
    if m is None:
        return l
    return l[0], m[1]


def omul(theta, eta):
    return tuple(eta[theta[i]] for i in range(3))


def amul(a, b):
    l, theta = a
    m, eta = b
    return lmul(l, m), omul(theta, eta)


def nu(s):
    shift = 2 * (s[0] // 2)
    return tuple(x - shift for x in s)


def lam(l, t):
    if l is None:
        return t
    i, j = l
    return 2 * ((t + j) // 2) + i


def target_action(a, s):
    l, theta = a
    return nu(tuple(lam(l, s[theta[i]]) for i in range(3)))


def annulus_action(a, s):
    # Printed CP77/annulus convention normalizes selected coordinates first.
    l, theta = a
    selected = nu(tuple(s[theta[i]] for i in range(3)))
    return nu(tuple(lam(l, x) for x in selected))


def gamma_action(gamma, a):
    j, k = gamma
    l, theta = a
    return (j if l is None else l[1]), theta[k]


assert len(A) == 29 and len(STATES) == 10
assert len(set(A)) == 29 and len(set(STATES)) == 10
assert all(omul(a, b) in O for a in O for b in O)
assert all(omul(a, b) in D and omul(b, a) in D for a in O for b in D)
AT = [[AI[amul(a, b)] for b in A] for a in A]
assert all(AT[0][i] == i == AT[i][0] for i in range(29))
ACT = [[SI[target_action(a, s)] for s in STATES] for a in A]
assert ACT[0] == list(range(10))
assert all(target_action(a, s) == annulus_action(a, s) for a in A for s in STATES)
action_checks = 0
for i in range(29):
    for j in range(29):
        for s in range(10):
            assert ACT[i][ACT[j][s]] == ACT[AT[i][j]][s]
            action_checks += 1

K = {AI[((i, j), (k, k, k))]: (i, GI[(j, k)])
     for i in range(2) for j in range(2) for k in range(3)}
assert len(K) == 12
for a, (i, g) in K.items():
    assert ACT[a] == [CORE[i]] * 10
    for b in range(29):
        assert AT[a][b] in K and AT[b][a] in K
for a, (i, g) in K.items():
    for b, (_, h) in K.items():
        assert K[AT[a][b]] == (i, h)

# C40 numbering: A at object a=0, star identity=29, crossings=30,...,39.
CDOM = [0] * 29 + [1] * 11
CCOD = [0] * 29 + [1] + [0] * 10
CT = [[None] * 40 for _ in range(40)]
for g in range(40):
    for f in range(40):
        if CDOM[g] != CCOD[f]:
            continue
        if g < 29 and f < 29:
            z = AT[g][f]
        elif g < 29 and f >= 30:
            z = 30 + ACT[g][f - 30]
        elif g == 29 and f == 29:
            z = 29
        elif g >= 30 and f == 29:
            z = g
        else:
            raise AssertionError((g, f))
        CT[g][f] = z
assert sum(x is not None for row in CT for x in row) == 1142

# The dual compressed monoid P=(A\K) disjoint union (S x Gamma).
P = [('o', a) for a in range(29) if a not in K]
P += [('b', s, g) for s in range(10) for g in range(6)]
PI = {p: i for i, p in enumerate(P)}


def q_a(a):
    if a not in K:
        return ('o', a)
    i, g = K[a]
    return ('b', CORE[i], g)


def pmul(p, q):
    if p[0] == q[0] == 'o':
        return q_a(AT[p[1]][q[1]])
    if p[0] == 'o':
        return ('b', ACT[p[1]][q[1]], q[2])
    if q[0] == 'o':
        return ('b', p[1], GI[gamma_action(GAMMA[p[2]], A[q[1]])])
    return ('b', p[1], q[2])


assert len(P) == 77
PT = [[PI[pmul(p, q)] for q in P] for p in P]
Q_A = [PI[q_a(a)] for a in range(29)]

# Independently rebuild the checked CP77 labels as old A plus eight
# nonconstant annulus rows. Its twelve constant rows are the old K labels.
NONCORE = [s for s in range(10) if s not in CORE]
Q77 = [('o', a) for a in range(29)]
Q77 += [('n', s, g) for s in NONCORE for g in range(6)]
Q77I = {q: i for i, q in enumerate(Q77)}


def canonical(s, g):
    if s in CORE:
        i = CORE.index(s)
        j, k = GAMMA[g]
        return ('o', AI[((i, j), (k, k, k))])
    return ('n', s, g)


def q77mul(p, q):
    if p[0] == q[0] == 'o':
        return ('o', AT[p[1]][q[1]])
    if p[0] == 'o':
        s = SI[annulus_action(A[p[1]], STATES[q[1]])]
        return canonical(s, q[2])
    if q[0] == 'o':
        g = GI[gamma_action(GAMMA[p[2]], A[q[1]])]
        return canonical(p[1], g)
    return canonical(p[1], q[2])


assert len(Q77) == 77
Q77T = [[Q77I[q77mul(p, q)] for q in Q77] for p in Q77]
PHI = [Q77I[p if p[0] == 'o' else canonical(p[1], p[2])] for p in P]
assert sorted(PHI) == list(range(77))
iso_checks = 0
for i in range(77):
    for j in range(77):
        assert PHI[PT[i][j]] == Q77T[PHI[i]][PHI[j]]
        iso_checks += 1

# Actual functor C40 -> Kar(P;1,e), e=(core0,gamma0).
ONE = PI[('o', 0)]
E = PI[('b', CORE[0], GI[(0, 0)])]
IDEMP = [ONE, E]
HOM = {(u, v): {PT[IDEMP[v]][PT[n][IDEMP[u]]] for n in range(77)}
       for u in range(2) for v in range(2)}
assert {uv: len(s) for uv, s in HOM.items()} == {(0, 0): 77, (0, 1): 6, (1, 0): 10, (1, 1): 1}
F = Q_A + [E] + [PI[('b', s, GI[(0, 0)])] for s in range(10)]
assert len(F) == 40
assert all(F[f] in HOM[(CDOM[f], CCOD[f])] for f in range(40))
assert F[0] == ONE and F[29] == E
functor_checks = 0
for g in range(40):
    for f in range(40):
        if CT[g][f] is None:
            continue
        assert F[CT[g][f]] == PT[F[g]][F[f]]
        functor_checks += 1
assert functor_checks == 1142


def write(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')


def old_label(a):
    l, theta = a
    return {'l': '1' if l is None else f'x_{l[0]}{l[1]}', 'theta': theta}


write('category40_definition.json', {
    'objects': ['a', '*'], 'old_labels': [old_label(a) for a in A],
    'states': STATES, 'domains': CDOM, 'codomains': CCOD,
    'identities': [0, 29], 'composition_g_after_f': CT,
})
write('compressed77_definition.json', {
    'labels': P, 'state_labels': STATES, 'column_labels': GAMMA,
    'old_labels': [old_label(a) for a in A], 'multiplication': PT,
    'identity': ONE, 'old_monoid_map': Q_A,
})
write('cp77_identification.json', {
    'scope': 'Exact isomorphism to the printed CP77 monoid, reconstructed from its annulus quotient labels.',
    'checked_cp77_labels': Q77, 'checked_cp77_multiplication': Q77T,
    'compressed_to_checked_cp77': PHI, 'karoubi_idempotents': IDEMP,
    'category40_to_karoubi_arrow_map': F,
    'karoubi_homsets': {f'{u}->{v}': sorted(s) for (u, v), s in HOM.items()},
})
summary = {
    'created_at_utc': datetime.now(timezone.utc).isoformat(),
    'old_monoid_order': len(A), 'minimal_band_order': len(K),
    'minimal_band_shape': [2, 6], 'state_count': len(STATES),
    'category_arrow_count': len(CDOM), 'compressed_monoid_order': len(P),
    'action_law_equations': action_checks,
    'annulus_action_identifications': len(A) * len(STATES),
    'monoid_isomorphism_equations': iso_checks,
    'category_functor_equations': functor_checks,
    'homotopy_scope': 'Inherited checked constant-minimal-act compression plus exact checked CP77 theorem; actual functor and monoid isomorphism verified here.',
    'not_done': 'No original C40 target proof, producer program, historical census, CP77 resolution, or CP77 cup certificate was rerun.',
}
write('verification_summary.json', summary)
print(json.dumps(summary, indent=2))
