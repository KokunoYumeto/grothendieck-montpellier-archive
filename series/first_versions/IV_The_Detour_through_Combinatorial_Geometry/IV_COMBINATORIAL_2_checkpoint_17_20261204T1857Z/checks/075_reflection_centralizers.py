"""Exact checks authored after reading cote 72 and Hu's original proofs.

Exhaustive invariant-subspace checks use all reduced-row-echelon subspaces,
not an enumeration of only the predicted candidates. Symbolic checks cover
the rank-one centralizer law and the two-generator quadratic stabilizer.
This program creates computational evidence, not semantic reading records.
"""
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import json
import sympy as S


def rref(rows, p, width):
    a = [[x % p for x in row] for row in rows if any(x % p for x in row)]
    rank = 0
    for j in range(width):
        pivot = next((i for i in range(rank, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        a[rank] = [(x * pow(a[rank][j], -1, p)) % p for x in a[rank]]
        for i in range(len(a)):
            if i != rank and a[i][j]:
                scale = a[i][j]
                a[i] = [(x - scale * y) % p for x, y in zip(a[i], a[rank])]
        rank += 1
        if rank == len(a):
            break
    return tuple(tuple(row) for row in a[:rank])


def nullspace(rows, p, width):
    red = rref(rows, p, width)
    pivots = [next(j for j, x in enumerate(row) if x) for row in red]
    vectors = []
    for j in range(width):
        if j in pivots:
            continue
        v = [0] * width
        v[j] = 1
        for k, pivot in enumerate(pivots):
            v[pivot] = -red[k][j] % p
        vectors.append(v)
    return rref(vectors, p, width)


@lru_cache(None)
def subspaces(width, p):
    answer = []
    for rank in range(width + 1):
        for pivots in combinations(range(width), rank):
            slots = [(i, j) for i in range(rank) for j in range(pivots[i] + 1, width)
                     if j not in pivots]
            for values in product(range(p), repeat=len(slots)):
                rows = [[0] * width for _ in range(rank)]
                for i, j in enumerate(pivots):
                    rows[i][j] = 1
                for (i, j), x in zip(slots, values):
                    rows[i][j] = x
                answer.append(tuple(tuple(row) for row in rows))
    assert len(set(answer)) == len(answer)
    return tuple(answer)


def belongs(v, rows, p):
    w = list(v)
    for row in rows:
        j = next(j for j, x in enumerate(row) if x)
        if w[j]:
            scale = w[j]
            w = [(x - scale * y) % p for x, y in zip(w, row)]
    return not any(w)


def model(p, diagonal, beta):
    n = len(beta)
    dim = n + 2
    unit = [[int(i == j) for j in range(dim)] for i in range(dim)]
    hs = []
    for i, di in enumerate(diagonal):
        h = [0] * dim
        h[0] = -int(i == 0) % p
        h[i + 1] = di % p
        if i:
            h[i] = -1 % p
        if i < n:
            h[i + 2] = -beta[i] % p
        hs.append(h)
    kernel = nullspace(hs, p, dim)
    assert len(kernel) == 1
    candidates = {(), tuple(tuple(x) for x in unit),
                  tuple(tuple(x) for x in unit[1:]), kernel}
    for i, b in enumerate(beta):
        if b == 0:
            candidates.add(tuple(tuple(x) for x in unit[i + 2:]))
            candidates.add(nullspace(hs[:i + 1], p, dim))
    stable = set()
    for rows in subspaces(dim, p):
        ok = True
        for v in rows:
            for i, h in enumerate(hs):
                value = sum(x * y for x, y in zip(h, v)) % p
                if value:
                    w = list(v)
                    w[i + 1] = (w[i + 1] - value) % p
                    if not belongs(w, rows, p):
                        ok = False
                        break
            if not ok:
                break
        if ok:
            stable.add(rows)
    assert stable == candidates, (p, diagonal, beta, stable ^ candidates)
    coincidences = sum(diagonal[i] % p == 0
                       and (i == 0 or beta[i - 1] == 0)
                       and (i == n or beta[i] == 0) for i in range(n + 1))
    predicted_count = 4 + 2 * beta.count(0) - coincidences
    assert len(stable) == predicted_count
    if n >= 2:
        has_hyperplane = any(len(w) == n and all(v[0] == 0 for v in w) for w in stable)
        criterion = beta[0] == 0 or (beta[1] == 0 and
                    (diagonal[0] * diagonal[1] - beta[0]) % p == 0)
        assert has_hyperplane == criterion
    return len(stable), len(subspaces(dim, p))


families = []
total_models = total_subspaces = 0
for p, n in [(2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (5, 1), (5, 2), (7, 1)]:
    counts = []
    for beta in product(range(p), repeat=n):
        count, searched = model(p, (2 % p,) * (n + 1), beta)
        counts.append(count)
        total_models += 1
        total_subspaces += searched
    families.append({'field': p, 'n': n, 'models': len(counts),
                     'distinct_invariant_counts': sorted(set(counts))})

# The source also states the field theorem for invertible pseudoreflections.
# Test all invertible diagonal parameters in ranks three and four over F3.
for n in [1, 2]:
    for diagonal in product([0, 2], repeat=n + 1):
        for beta in product(range(3), repeat=n):
            count, searched = model(3, diagonal, beta)
            total_models += 1
            total_subspaces += searched

rho, t, u = S.symbols('rho t u')
N = S.Matrix([[rho, 0, 0], [1, 0, 0], [1, 0, 0]])
I = S.eye(3)
assert N * N == rho * N
assert S.expand((I + t * N) * (I + u * N) - (I + (t + u + rho*t*u)*N)) == S.zeros(3)
assert S.simplify((I+t*N)*(I-t/(1+rho*t)*N)) == I
assert S.expand((I+t*N).det() - (1+rho*t)) == 0

b, h, x, y = S.symbols('b h x y')
rho1 = 4-b
quad = x*x-b*x*y+b*y*y-h*x
transformed = quad.subs({h:(1+rho1*t)*h, x:x+2*t*h, y:y+t*h}, simultaneous=True)
assert S.expand(transformed-quad+t*(2+rho1*t)*h*h) == 0

A, B, C, D, X, Y = S.symbols('A B C D X Y')
wedge = (A*X+B*Y)*Y-(C*X+D*Y)*X
assert S.expand(wedge.subs({B:0,D:A+rho*C})+C*X*(X+rho*Y)) == 0

# A connected Coxeter example with scalar commutant but a fixed line.
H = S.Matrix([[2,-1,-1],[-1,2,-1],[-1,-1,2]])
reflections = [S.eye(3)-S.eye(3)[:,i]*H[i,:] for i in range(3)]
delta = S.ones(3,1)
assert H.rank() == 2 and H*delta == S.zeros(3,1)
for i, reflection in enumerate(reflections):
    assert reflection*reflection == S.eye(3)
    assert reflection*delta == delta
    for j in range(i):
        assert (reflection*reflections[j])**3 == S.eye(3)
unknowns = S.symbols('m0:9')
M = S.Matrix(3,3,unknowns)
eqs = [x for reflection in reflections for x in M*reflection-reflection*M]
coefficients,_ = S.linear_eq_to_matrix(eqs,unknowns)
assert coefficients.rank() == 8

report = {'status':'PASS', 'field_models':total_models,
          'subspaces_independently_tested':total_subspaces,
          'reflection_families':families,
          'characteristic_two_all_zero_n2_count':model(2,(0,0,0),(0,0))[0],
          'general_diagonal_scope':'all diagonal entries 0 or 2 over F3, n=1,2',
          'symbolic_checks':['rank-one square','group law','inverse','determinant',
                             'n=1 quadratic stabilizer','marked-divisor identity',
                             'affine A2 Coxeter relations, radical and scalar commutant'],
          'limitations':'finite subspace examples and stated polynomial identities only; general proofs written separately'}
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ['status','field_models','subspaces_independently_tested','characteristic_two_all_zero_n2_count']}))
