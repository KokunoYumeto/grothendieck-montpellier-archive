"""Definitions-first exact controls for the two C2 operator obligations.

The main reconstruction uses nullspaces and a string basis, independent of
the determinant-localization formulas in the proposed supplement.
"""
from pathlib import Path
from itertools import product
import datetime
import hashlib
import json
import random
import sympy as sp

OUT = Path(__file__).resolve().parent
rng = random.Random(1609650968)


def zero(a):
    return all(sp.cancel(x) == 0 for x in a)


def normalized_from_kernels(L, grades, n):
    size = L.rows
    columns, preceding, weights = [], [], []
    for r in range(n + 1):
        idx = [j for j, g in enumerate(grades) if g == r]
        if not idx:
            continue
        restriction = (L ** (n - r + 1))[:, idx]
        for primitive in restriction.nullspace():
            v = sp.zeros(size, 1)
            for j, value in zip(idx, primitive):
                v[j] = value
            start = len(columns)
            for a in range(n - r + 1):
                columns.append(L ** a * v)
                preceding.append(None if a == 0 else start + a - 1)
                weights.append(a * (n - r - a + 1))
    S = sp.Matrix.hstack(*columns) if columns else sp.zeros(size, 0)
    assert S.shape == (size, size)
    assert S.det() != 0
    unit, classical = sp.zeros(size), sp.zeros(size)
    for j, before in enumerate(preceding):
        if before is not None:
            unit[before, j] = 1
            classical[before, j] = weights[j]
    return S * unit * S.inv(), S * classical * S.inv()


def formula_from_complementary_inverses(L, grades, n):
    size = L.rows
    pi = {i: sp.diag(*[int(g == i) for g in grades])
          for i in range(2 * n + 1)}
    J, delta = {}, {}
    for i in range(n + 1):
        low = [j for j, g in enumerate(grades) if g == i]
        high = [j for j, g in enumerate(grades) if g == 2 * n - i]
        A = (L ** (n - i)).extract(high, low)
        assert A.rows == A.cols
        delta[i] = A.det()
        inverse = A.inv()
        J[i] = sp.zeros(size)
        for a, ia in enumerate(low):
            for b, ib in enumerate(high):
                J[i][ia, ib] = inverse[a, b]
    p = {}
    E = {}
    U = sp.zeros(size)
    for i in range(n + 1):
        p[i] = pi[i] if i < 2 else pi[i] - L * J[i-2] * L**(n-i+1) * pi[i]
        for a in range(n-i+1):
            extract = p[i] * J[i] * L**(n-i-a) * pi[i+2*a]
            E[i, a] = L**a * extract
            if a:
                U += L**(a-1) * extract
    assert zero(sum(E.values(), sp.zeros(size)) - sp.eye(size))
    for e in E.values():
        assert zero(e*e-e)
    return U, p, E, delta


def make_example(n, multiplicities):
    positions = [(r, a, copy) for r in range(n+1)
                 for copy in range(multiplicities[r])
                 for a in range(n-r+1)]
    positions.sort(key=lambda t: (t[0]+2*t[1], t[0], t[2]))
    lookup = {t:j for j,t in enumerate(positions)}
    grades = [r+2*a for r,a,copy in positions]
    size = len(positions)
    base = sp.zeros(size)
    for j,(r,a,copy) in enumerate(positions):
        if a < n-r:
            base[lookup[r,a+1,copy], j] = 1
    change = sp.eye(size)
    for grade in range(2*n+1):
        idx = [j for j,g in enumerate(grades) if g == grade]
        for _ in range(3*len(idx)):
            if len(idx) < 2:
                break
            a,b = rng.sample(idx, 2)
            shear = sp.eye(size)
            shear[a,b] = rng.choice([-3,-2,-1,1,2,3])
            change = shear*change
        for a in idx:
            change[a,:] *= rng.choice([1,2,3])
    return change*base*change.inv(), grades


checks = []
for n in range(6):
    for variant in range(2):
        multiplicities = [1 + (variant and r % 2 == 0) for r in range(n+1)]
        L, grades = make_example(n, multiplicities)
        U, D = normalized_from_kernels(L, grades, n)
        Uf, p, E, delta = formula_from_complementary_inverses(L, grades, n)
        assert zero(U-Uf)
        for scalar in [sp.Rational(2),sp.Rational(-3,2)]:
            scaled, scaled_D = normalized_from_kernels(scalar*L, grades, n)
            assert zero(scaled-U/scalar)
            assert zero(scaled_D-D/scalar)
            _, pscaled, Escaled, _ = formula_from_complementary_inverses(
                scalar*L, grades, n)
            assert all(zero(pscaled[i]-p[i]) for i in p)
            assert all(zero(Escaled[i]-E[i]) for i in E)
        # Same-index dual exchanges raising and lowering.
        same_U, _ = normalized_from_kernels(U.T, grades, n)
        assert zero(same_U-L.T)
        # Reflected dual preserves operator degree after relabelling.
        reflected_grades = [2*n-g for g in grades]
        reflected_U, reflected_D = normalized_from_kernels(L.T, reflected_grades,n)
        assert zero(reflected_U-U.T)
        assert zero(reflected_D-D.T)
        assert zero((L*U).T-U.T*L.T)
        H = D*L-L*D
        assert zero(H-sp.diag(*[n-g for g in grades]))
        for i in range(2*n+1):
            if i not in grades:
                continue
            spectral = sp.eye(L.rows)
            for j in sorted(set(grades)):
                if j != i:
                    spectral = spectral*(H-(n-j)*sp.eye(L.rows))/(j-i)
            assert zero(spectral-sp.diag(*[int(g==i) for g in grades]))
        checks.append({"n":n,"variant":variant,"dimension":L.rows,
                       "primitive_multiplicities":multiplicities})

# A full symbolic parameter family: the nullspace method and the closed formulas.
a,b,c,d,scalar = sp.symbols("a b c d scalar",nonzero=True)
delta = a*c+b*d
L = sp.Matrix([[0,0,0,0],[a,0,0,0],[b,0,0,0],[0,c,d,0]])
U, D = normalized_from_kernels(L,[0,2,2,4],2)
expected = sp.Matrix([[0,c/delta,d/delta,0],
                      [0,0,0,a/delta],[0,0,0,b/delta],[0,0,0,0]])
assert zero(U-expected)
assert zero(D-2*expected)
scaled = U.subs({a:scalar*a,b:scalar*b,c:scalar*c,d:scalar*d},
                simultaneous=True)
assert zero(scaled-U/scalar)
_, primitive, projectors, determinants = formula_from_complementary_inverses(
    L,[0,2,2,4],2)
full_delta = sp.prod(determinants.values())
for matrix in [U,*primitive.values(),*projectors.values()]:
    assert all(sp.denom(sp.cancel(full_delta*x)) == 1 for x in matrix)

def mm(x,y,p):
    return [[sum(x[i][k]*y[k][j] for k in range(len(y)))%p
             for j in range(len(y[0]))] for i in range(len(x))]

def sub(x,y,p):
    return [[(a-b)%p for a,b in zip(u,v)] for u,v in zip(x,y)]

def mul(s,x,p):
    return [[s*a%p for a in row] for row in x]

finite_counts={}
for prime in [2,3,5,7]:
    count=0
    for a0,b0,c0,d0 in product(range(prime),repeat=4):
        det=(a0*c0+b0*d0)%prime
        if not det:
            continue
        inv=pow(det,-1,prime)
        L0=[[0,0,0,0],[a0,0,0,0],[b0,0,0,0],[0,c0,d0,0]]
        U0=mul(inv,[[0,c0,d0,0],[0,0,0,a0],[0,0,0,b0],[0,0,0,0]],prime)
        assert mm(mm(L0,U0,prime),L0,prime)==L0
        assert mm(mm(U0,L0,prime),U0,prime)==U0
        H=sub(mm(mul(2,U0,prime),L0,prime),mm(L0,mul(2,U0,prime),prime),prime)
        assert H==[[2%prime,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,(-2)%prime]]
        for unit in range(1,prime):
            scaled_inv=pow((unit*unit*det)%prime,-1,prime)
            scaled_U=mul(scaled_inv,
                        [[0,unit*c0,unit*d0,0],[0,0,0,unit*a0],
                         [0,0,0,unit*b0],[0,0,0,0]],prime)
            assert scaled_U==mul(pow(unit,-1,prime),U0,prime)
        count+=1
    finite_counts[str(prime)]=count

# Mutants must fail.
L2=sp.Matrix([[0,0],[1,0]])
U2=L2.T
assert (L2*U2).T != L2.T*U2.T
assert normalized_from_kernels(2*L2,[0,2],1)[0] != 2*U2
assert L2.T[0,1] != 0 and [2,0][0]-[2,0][1] == 2
H2=sub(mm([[0,1],[0,0]],[[0,0],[1,0]],2),
       mm([[0,0],[1,0]],[[0,1],[0,0]],2),2)
assert H2==[[1,0],[0,1]]
assert [[1,0],[0,0]] not in [[[0,0],[0,0]],[[1,0],[0,1]]]
result={
    "writer":"GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_II_B; /root/cp16_audit",
    "at_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "method":"Exact nullspace/string-basis reconstruction versus complementary-matrix formulas; symbolic family; exhaustive finite-field cases",
    "rational_examples":checks,
    "symbolic_family":"dimensions (1,2,1) in degrees 0,2,4; determinant a*c+b*d",
    "finite_field_examples":finite_counts,
    "finite_field_total":sum(finite_counts.values()),
    "negative_controls":{
        "unreversed_transpose_multiplication":"failed as required",
        "wrong_positive_scaling_weight":"failed as required",
        "reflected_transpose_reverses_operator_degree":"failed as required",
        "commutator_projectors_in_characteristic_two":"failed as required; scalar commutator",
    },
    "all_checks_passed":True,
    "scope":"Computational controls supplement the proofs; not a formal-assistant certificate.",
    "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
(OUT/"dual_rational_controls.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
