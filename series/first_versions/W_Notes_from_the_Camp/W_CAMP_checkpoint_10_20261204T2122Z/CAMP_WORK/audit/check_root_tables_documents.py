"""Exact arithmetic verification of the authored root-system tables.

This program verifies specified mathematical calculations; it does not
generate reading records or infer the contents of source pages.
Run from any directory. Requires sympy. Its printed report is a certificate
of these finite calculations, not a proof of all the cited general theorems.
"""
import itertools
from collections import Counter
import sympy as s

z = s.Symbol('z')
eye = s.eye(8)
e = [eye[:, i] for i in range(8)]
alpha = [(e[0] + e[7] - sum(e[1:7], s.zeros(8, 1))) / 2,
         e[0] + e[1], e[1] - e[0]]
alpha += [e[i-1] - e[i-2] for i in range(3, 8)]
roots8 = []
for i, j in itertools.combinations(range(8), 2):
    roots8 += [a*e[i] + b*e[j] for a, b in itertools.product([-1, 1], repeat=2)]
roots8 += [s.Matrix(t)/2 for t in itertools.product([-1, 1], repeat=8)
           if t.count(-1) % 2 == 0]

def verify(name, basis, roots, expected_count, expected_h, expected_exp):
    M = s.Matrix.hstack(*basis)
    gram = M.T*M
    n = len(basis)
    A = s.Matrix([[2*(a.T*b)[0]/(a.T*a)[0] for b in basis] for a in basis])
    coroots = s.Matrix.hstack(*[2*a/(a.T*a)[0] for a in basis])
    weights = M*A.inv()
    assert coroots.T*weights == s.eye(n)
    coords = [gram.inv()*M.T*r for r in roots]
    assert len(roots) == expected_count
    assert all(all(x.q == 1 for x in t) for t in coords)
    assert all(all(x >= 0 for x in t) or all(x <= 0 for x in t) for t in coords)
    positive = [t for t in coords if all(x >= 0 for x in t)]
    counts = Counter(int(sum(t)) for t in positive)
    exponents = [h for h in sorted(counts) for _ in range(counts[h]-counts[h+1])]
    assert exponents == expected_exp
    highest = max(positive, key=lambda t: sum(t))
    assert 1+sum(highest) == expected_h
    rho = weights*s.ones(n, 1)
    assert 2*rho == sum([M*t for t in positive], s.zeros(M.rows, 1))
    c = s.eye(n)
    for i in range(n):
        refl = s.eye(n)
        refl[i, :] = refl[i, :] - A[i, :]
        assert refl.T*gram*refl == gram
        c = c*refl
    assert c**expected_h == s.eye(n)
    assert all(c**d != s.eye(n) for d in s.divisors(expected_h) if d < expected_h)

    # A nonzero adjugate column at a primitive h-th root gives a Coxeter
    # eigenvector. Nonzero pairings are verified in Q[z]/Phi_h, exactly.
    mod = s.Poly(s.cyclotomic_poly(expected_h, z), z)
    matrix = c-z*s.eye(n)
    v = s.Matrix([s.rem(s.Poly((-1)**i * matrix.minor_submatrix(0, i).det(), z), mod).as_expr()
                  for i in range(n)])
    assert any(v)
    assert all(s.rem(s.Poly(t, z), mod).is_zero for t in matrix*v)
    assert all(not s.rem(s.Poly((t.T*gram*v)[0], z), mod).is_zero for t in coords)
    print(name)
    print('root count:', len(roots), 'Cartan determinant:', A.det())
    print('Cartan matrix:', A.tolist())
    print('weight columns in simple basis:', A.inv().tolist())
    print('rho ambient:', list(rho), 'rho simple:', list(A.inv()*s.ones(n, 1)))
    print('rho norm:', (rho.T*rho)[0], 'highest root:', list(highest))
    print('height exponents:', exponents, 'degree product:', s.prod(i+1 for i in exponents))
    print('Coxeter characteristic polynomial:', s.factor(c.charpoly(z).as_expr()))
    print('Primitive Coxeter eigenvector has nonzero pairing with all', len(roots), 'roots: PASS')
    return M, A, weights, rho

for n, count, h, exp in [
    (8, 240, 30, [1,7,11,13,17,19,23,29]),
    (7, 126, 18, [1,5,7,9,11,13,17]),
    (6, 72, 12, [1,4,5,7,8,11])]:
    roots = [r for r in roots8 if (n == 8 or r[6]+r[7] == 0)
             and (n != 6 or r[6]-r[5] == 0)]
    M, A, W, rho = verify('E'+str(n), alpha[:n], roots, count, h, exp)
    if n == 7:
        v = rho+W[:, 6]
        assert (v.T*v)[0] == 228
        print('E7 minimum:', list(v), 'norm', (v.T*v)[0])
    if n == 6:
        mu = (e[7]-e[6]-e[5])/3
        assert (M.T*mu)[0] == s.Rational(1,2)
        assert not all(x.q == 1 for x in A.inv()*M.T*(3*mu))
        assert all(x.q == 1 for x in A.inv()*M.T*(6*mu))
        print('Transcribed mu is not a weight; 2mu has exact order three: PASS')

f = [s.eye(4)[:,i] for i in range(4)]
basis = [f[0]-f[1], f[1]-f[2], f[2], (f[3]-f[0]-f[1]-f[2])/2]
roots = [a*v for v in f for a in [-1,1]]
roots += [a*f[i]+b*f[j] for i,j in itertools.combinations(range(4),2)
          for a,b in itertools.product([-1,1],repeat=2)]
roots += [s.Matrix(t)/2 for t in itertools.product([-1,1],repeat=4)]
M,A,W,rho = verify('F4', basis, roots, 48, 12, [1,5,7,11])
assert list(2*rho) == [5,3,1,11]
assert (rho.T*rho)[0] == 39
T = s.Matrix([[1,1,0,0],[1,-1,0,0],[0,0,1,1],[0,0,1,-1]])
assert T.T*T == 2*s.eye(4)
assert {tuple(T*r) for r in roots} == {tuple(2*r/(r.T*r)[0]) for r in roots}
print('F4 similarity to coroot system and minimum 39 -> 78: PASS')
print('All specified exact root-table computations passed.')
