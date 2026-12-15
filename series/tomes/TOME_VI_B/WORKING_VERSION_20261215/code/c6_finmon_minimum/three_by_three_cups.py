#!/usr/bin/env python3
"""Generate and verify rational cup primitives for the 12-element hull.

No historical primitive or matrix is read. Exact Fraction arithmetic only.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


TRANS = tuple(product(range(3), repeat=3))
FORMS = ((0, -1, 1, 0), (0, 0, 0, 1))


def aug(f):
    return tuple(tuple(int(f[j] == i) - int(f[0] == i)
                       for j in (1, 2)) for i in (1, 2))


def balanced(pair, form):
    s, t = pair
    a, b = aug(s), aug(t)
    return all(sum(b[u][j] * form[2*u+i] for u in range(2))
               == sum(a[v][i] * form[2*j+v] for v in range(2))
               for j, i in product(range(2), repeat=2))


identity = ((0, 1, 2), (0, 1, 2))
pairs = (identity,) + tuple(p for p in product(TRANS, repeat=2)
                           if p != identity and all(balanced(p, L) for L in FORMS))
assert len(pairs) == 12
index = {p: i for i, p in enumerate(pairs)}


def compose(a, b):
    return tuple(a[i] for i in b)


def mul(i, j):
    s, t = pairs[i]
    a, b = pairs[j]
    return index[compose(s, a), compose(b, t)]


TABLE = {(i, j): mul(i, j) for i, j in product(range(12), repeat=2)}


def cochain(L, m, n):
    j, i = pairs[m][1][0], pairs[n][0][0]
    return 0 if i == 0 or j == 0 else L[2*(j-1)+i-1]


def rhs(word):
    m, n, p, q = word
    x = cochain(FORMS[0], m, n)
    y = cochain(FORMS[1], m, n)
    xx = cochain(FORMS[0], p, q)
    yy = cochain(FORMS[1], p, q)
    return (x*xx, x*yy, y*yy)


triples = tuple(product(range(1, 12), repeat=3))
triple_index = {w: i for i, w in enumerate(triples)}
N = len(triples)


def coboundary_row(word):
    m, n, p, q = word
    terms = [(1, (n, p, q)), (-1, (TABLE[m, n], p, q)),
             (1, (m, TABLE[n, p], q)), (-1, (m, n, TABLE[p, q])),
             (1, (m, n, p))]
    out = Counter()
    for sign, triple in terms:
        if 0 not in triple:
            out[triple_index[triple]] += sign
    return {i: F(v) for i, v in out.items() if v}


pivots = {}
equations = 0
for word in product(range(1, 12), repeat=4):
    row = coboundary_row(word)
    values = list(map(F, rhs(word)))
    while row:
        lead = min(row)
        coeff = row[lead]
        if lead not in pivots:
            row = {i: x / coeff for i, x in row.items()}
            values = [x / coeff for x in values]
            pivots[lead] = (row, values)
            break
        old, old_values = pivots[lead]
        for i, v in old.items():
            vnew = row.get(i, F(0)) - coeff*v
            if vnew:
                row[i] = vnew
            elif i in row:
                del row[i]
        values = [x - coeff*y for x, y in zip(values, old_values)]
    else:
        assert not any(values), ('inconsistent', word, values)
    equations += 1
    if equations % 4000 == 0:
        print(f'Exact equations {equations}; pivot count {len(pivots)}', flush=True)

solutions = [[F(0)]*N for _ in range(3)]
for lead in sorted(pivots, reverse=True):
    row, values = pivots[lead]
    for j in range(3):
        solutions[j][lead] = values[j] - sum(v*solutions[j][i]
                                             for i, v in row.items() if i != lead)

for word in product(range(1, 12), repeat=4):
    row = coboundary_row(word)
    for j, target in enumerate(rhs(word)):
        assert sum(v*solutions[j][i] for i, v in row.items()) == target

# A subsequent symbolic simplification gives much shorter primitives:
# v_ij(m,n,p)=u_i(m,n)u_j(n,p). The printed proof derives their identity.
closed_solutions = []
for i, j in ((0, 0), (0, 1), (1, 1)):
    closed_solutions.append([F(cochain(FORMS[i], m, n)
                               * cochain(FORMS[j], n, p))
                             for m, n, p in triples])
for word in product(range(1, 12), repeat=4):
    row = coboundary_row(word)
    for j, target in enumerate(rhs(word)):
        assert sum(v*closed_solutions[j][i] for i, v in row.items()) == target

# A concrete altered primitive must fail the full coboundary check.
bad = closed_solutions[0].copy()
bad[triple_index[1, 1, 1]] += 1
bad_equations = sum(sum(v*bad[i] for i, v in coboundary_row(word).items())
                    != rhs(word)[0] for word in product(range(1, 12), repeat=4))
assert bad_equations > 0

cert = {
    'author': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode',
    'who': 'TOME_VI_B',
    'actor_pairs_identity_first': pairs,
    'forms': FORMS,
    'primitive_order': ['u1_square', 'u1_times_u2', 'u2_square'],
    'closed_formula': 'v_ij(m,n,p)=u_i(m,n)*u_j(n,p)',
    'primitives': [[{'word': triples[i], 'numerator': x.numerator,
                     'denominator': x.denominator}
                    for i, x in enumerate(solution) if x]
                   for solution in closed_solutions],
}
summary = {
    'status': 'PASS', 'monoid_order': len(pairs),
    'normalized_triples': N,
    'normalized_quadruples_per_identity': 11**4,
    'exact_equations_solved': equations,
    'coboundary_rank_over_Q': len(pivots),
    'gaussian_primitive_support_sizes': [sum(bool(x) for x in s) for s in solutions],
    'closed_formula_primitive_support_sizes': [sum(bool(x) for x in s) for s in closed_solutions],
    'primitive_max_denominators': [max(x.denominator for x in s) for s in closed_solutions],
    'primitive_max_absolute_values': [str(max(map(abs, s))) for s in closed_solutions],
    'products_checked': ['u1^2', 'u1*u2', 'u2^2'],
    'altered_primitive_failed_equations': bad_equations,
}
base = Path(__file__).parent
(base/'three_by_three_cup_primitives.json').write_text(json.dumps(cert, indent=2)+'\n')
(base/'three_by_three_cup_output.json').write_text(json.dumps(summary, indent=2)+'\n')
print(json.dumps(summary, indent=2))
