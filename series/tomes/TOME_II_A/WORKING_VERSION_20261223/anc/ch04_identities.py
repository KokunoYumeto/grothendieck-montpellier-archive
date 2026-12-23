# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 4: the printed identities and finite certificates of Chapter 4.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch04_identities.py    Needs: sympy, numpy, galois
# Fresh recomputation of printed certificates of Tome II.A, Chapter 4
# (finite groups, Dieudonne modules, co-Lie complexes, PD torsion).
# Written 21 Dec 2026 by Claude Opus 5.5 at effort max.
# Run: python -I -B -X utf8 -u ch04_identities.py
import math, random, itertools
import numpy as np
import sympy as sp
import galois

random.seed(20261221)
RESULTS = []


def check(name, cond):
    RESULTS.append((name, bool(cond)))
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)


def vp(n, p):
    n = abs(n)
    if n == 0:
        return 10 ** 9
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def vpq(fr, p):
    fr = sp.Rational(fr)
    return vp(fr.p, p) - vp(fr.q, p)


def sp_digits(n, p):
    s = 0
    while n:
        s += n % p
        n //= p
    return s


x, y, u, a, T = sp.symbols('x y u a T')

# ------------------------------------------------------------ A. restricted structure
print('== A. Jacobson identity, char-2 reduced subscheme, Hankel, factorial valuations')
ok = True
for p in (3, 5):
    for _ in range(4):
        X = np.array([[random.randrange(p) for _ in range(3)] for _ in range(3)], dtype=object)
        Y = np.array([[random.randrange(p) for _ in range(3)] for _ in range(3)], dtype=object)
        mp = lambda M: np.vectorize(lambda z: z % p)(M)
        lhs = mp(np.linalg.matrix_power(X + Y, p) - np.linalg.matrix_power(X, p) - np.linalg.matrix_power(Y, p))
        # ad(TX+Y)^{p-1}(X) as polynomial in T: list of matrix coefficients
        poly = {0: X.copy()}
        for _ in range(p - 1):
            new = {}
            for k, M in poly.items():
                for dk, Z in ((1, X), (0, Y)):
                    C = Z.dot(M) - M.dot(Z)
                    new[k + dk] = new.get(k + dk, np.zeros((3, 3), dtype=object)) + C
            poly = new
        rhs = np.zeros((3, 3), dtype=object)
        for i in range(1, p):
            coeff = poly.get(i - 1, np.zeros((3, 3), dtype=object))
            inv = pow(i, -1, p)
            rhs = rhs + coeff * inv
        ok &= bool((mp(rhs) == lhs).all())
check('A1 Jacobson: (X+Y)^p - X^p - Y^p = sum s_i, i s_i = [T^(i-1)] ad(TX+Y)^(p-1)(X) (p=3,5)', ok)

q = x ** 3 - a * x
diff = sp.expand(q.subs(x, x + y) - q - q.subs(x, y))
rem = sp.reduced(diff, [x ** 3 - a * x, y ** 3 - a * y], x, y, a, order='lex', modulus=2)[1]
check('A2 char 2: q=x^3-ax, q(x+y)-q(x)-q(y)=xy(x+y) mod 2 and not in (q(x),q(y))',
      sp.Poly(diff - x * y * (x + y), x, y, a, modulus=2).is_zero and sp.Poly(rem, x, y, a, modulus=2).is_zero is False)

ok = True
for n in range(1, 8):
    H = sp.Matrix(n, n, lambda i, j: sp.factorial(i + j))
    ok &= H.det() == sp.prod([sp.factorial(k) ** 2 for k in range(n)])
check('A3 Hankel det[(i+j)!]_{n x n} = prod (k!)^2 != 0 (n<=7): infinite rank', ok)

ok = all(vpq(sp.factorial(p * n) / sp.factorial(n) ** p, p) == sp_digits(n, p)
         for p in (2, 3, 5) for n in range(1, 120))
check('A4 v_p((pn)!/(n!)^p) = s_p(n)  (p=2,3,5; n<120)', ok)

ok = True
for p in (2, 3, 5, 7):
    w2 = sp.expand(((x ** p + y ** p) - (x + y) ** p) / p)
    if p == 2:
        ok &= sp.expand(w2 + x * y) == 0
    ok &= all(sp.Poly(w2, x, y).as_dict()[(i, p - i)] == -sp.binomial(p, i) / p for i in range(1, p))
check('A5 W_2: [a]+[b] has second coordinate (a^p+b^p-(a+b)^p)/p; at p=2 it is -ab', ok)

ok = True
b = sp.symbols('b')
for p in (2, 3, 5, 7):
    E = lambda c: sum((c * T) ** i / sp.factorial(i) for i in range(p))
    disc = sp.Poly(sp.expand(E(a) * E(b) - E(a + b)), T).as_dict().get((p,), 0)
    ok &= sp.expand(disc - sum(a ** i * b ** (p - i) / (sp.factorial(i) * sp.factorial(p - i)) for i in range(1, p))) == 0
    if p == 2:
        ok &= sp.expand(disc - a * b) == 0
check('A6 truncated exponentials: T^p coefficient of E_aE_b-E_(a+b) is sum a^i b^(p-i)/(i!(p-i)!); p=2: ab', ok)

ok = all(vpq(sp.Integer(2) ** (2 ** r) / sp.factorial(2 ** r), 2) == 1 for r in range(0, 9))
check('A7 gamma_(2^r)(2) = 2^(2^r)/(2^r)! has 2-adic valuation 1 (r<=8)', ok)

# ------------------------------------------------------------ B. integral duality examples
print('== B. Integral duality: lattices and the two rational-point controls')
ok = True
for p in (2, 3, 5, 7):
    A = sp.Matrix([[0, -p], [1, 0]])
    ok &= A * A == -p * sp.eye(2) and A * (-A) == p * sp.eye(2)
check('B1 A=[[0,-p],[1,0]]: A^2=-pI (F^2=-p sigma^2), A(-A)=pI', ok)

cnt = [sum(1 for yy in range(5) if (yy * yy - (xx ** 3 - xx)) % 5 == 0) for xx in range(5)]
coef = sp.Poly(sp.expand((x ** 3 - x) ** 2), x).as_dict().get((4,), 0) % 5
check('B2 y^2=x^3-x over F_5: affine counts (1,1,2,2,1), #E=8, Cartier coefficient -2=3 and 3^5=3',
      cnt == [1, 1, 2, 2, 1] and sum(cnt) + 1 == 8 and coef == 3 and pow(3, 5, 5) == 3)

Ah = sp.Matrix([[0, -1], [1, -1]])
A2 = sp.Matrix([[0, 1], [1, 1]])
ok = Ah ** 3 == sp.eye(2) and (Ah.applyfunc(lambda z: z % 2) == A2) and ((A2 - sp.eye(2)).det() % 2 == 1)


def count_solutions(m, functional):
    GF = galois.GF(2 ** m)
    c = 0
    for xe in GF.elements:
        for ye in GF.elements:
            if not functional:
                c += (ye ** 2 == xe) and (xe ** 2 + ye ** 2 == ye)
            else:
                c += (ye == xe ** 2) and (xe + ye == ye ** 2)
    return c


ok &= count_solutions(3, False) == 4 and count_solutions(1, False) == 1
ok &= count_solutions(3, True) == 4 and count_solutions(1, True) == 1
check('B3 char-2 etale lattice: A^3=I, A-I invertible mod 2, fixed and functional equations: 4 solutions over F_8, 1 over F_2', ok)

# ------------------------------------------------------------ C. global co-Lie obstructions
print('== C. Cyclic Jordan class, matrix check, small-prime controls, Klein-four system')
ok = True
for p in (5, 7, 11, 13):
    up = sp.expand(-sum(sp.binomial(p, i) * u ** i for i in range(1, p)))  # u^p in Z[C_p]
    ok &= sp.expand((1 + u) ** p - 1 - u ** p - sum(sp.binomial(p, i) * u ** i for i in range(1, p))) == 0
    quo = sp.Poly(sp.expand(up / p), u)
    red = {k[0]: c % p for k, c in quo.as_dict().items() if k[0] < 2 and c % p}
    ok &= red == {1: p - 1}
check('C1 Z[C_p]: u^p = -p(u + sum binom(p,i)/p u^i); u^p/p = -u mod (p,u^2)  (p=5,7,11,13)', ok)

ok = True
for p in (5, 7):
    J = np.array([[1, 1], [0, 1]], dtype=object)
    for _ in range(20):
        C = np.array([[random.randrange(p) for _ in range(2)] for _ in range(2)], dtype=object)
        S = np.zeros((2, 2), dtype=object)
        for i in range(p):
            Ji = np.array([[1, i], [0, 1]], dtype=object)
            Jmi = np.array([[1, -i], [0, 1]], dtype=object)
            S = S + Ji.dot(C).dot(Jmi)
        ok &= all(int(z) % p == 0 for z in S.flatten())
p = 3
nz = False
for C in itertools.product(range(3), repeat=4):
    Cm = np.array([[C[0], C[1]], [C[2], C[3]]], dtype=object)
    S = sum(np.array([[1, i], [0, 1]], dtype=object).dot(Cm).dot(np.array([[1, -i], [0, 1]], dtype=object)) for i in range(3))
    nz |= any(int(z) % 3 for z in S.flatten())
ok &= nz
M3 = sp.Matrix([[1, 1], [-3, -2]])
M2 = sp.Matrix([[1, 1], [0, -1]])
ok &= M3 ** 3 == sp.eye(2) and M3 != sp.eye(2) and M3.applyfunc(lambda z: z % 3) == sp.Matrix([[1, 1], [0, 1]])
ok &= M2 ** 2 == sp.eye(2) and M2.applyfunc(lambda z: z % 2) == sp.Matrix([[1, 1], [0, 1]])
check('C2 sum_i J^i C J^-i = 0 mod p for all C (p=5,7), not for p=3; [[1,1],[-3,-2]] order 3, [[1,1],[0,-1]] involution, both reduce to the Jordan block', ok)

# Klein four: T_i + 2A_i, conditions linear over F_2 in A_i mod 2
I2 = np.eye(2, dtype=int)
Cm = np.array([[0, 1], [1, 1]])
N = lambda D: np.block([[np.zeros((2, 2), int), D], [np.zeros((2, 2), int), np.zeros((2, 2), int)]])
T1 = np.eye(4, dtype=int) + N(I2)
T2 = np.eye(4, dtype=int) + N(Cm)
rows, rhs = [], []
def unit(idx):
    v = np.zeros(32, int); v[idx] = 1; return v
def lin(f):
    # f: maps (A1,A2) -> 4x4 integer matrix, affine; extract mod 2 linear system
    base = f(np.zeros((4, 4), int), np.zeros((4, 4), int)) % 2
    cols = []
    for k in range(32):
        A1 = np.zeros((4, 4), int); A2 = np.zeros((4, 4), int)
        (A1 if k < 16 else A2).flat[k % 16] = 1
        cols.append((f(A1, A2) - f(np.zeros((4, 4), int), np.zeros((4, 4), int))) % 2)
    for r in range(16):
        rows.append([c.flat[r] for c in cols]); rhs.append(base.flat[r])
lin(lambda A1, A2: N(I2) + T1.dot(A1) + A1.dot(T1))
lin(lambda A1, A2: N(Cm) + T2.dot(A2) + A2.dot(T2))
lin(lambda A1, A2: T1.dot(A2) + A1.dot(T2) - T2.dot(A1) - A2.dot(T1))
GF2 = galois.GF(2)
Mx = GF2(np.array(rows) % 2)
Aug = GF2(np.column_stack([np.array(rows) % 2, np.array(rhs) % 2]))
inconsistent = np.linalg.matrix_rank(Aug) > np.linalg.matrix_rank(Mx)
ok = inconsistent and (T1.dot(T2) == T2.dot(T1)).all() and ((T1.dot(T1) - np.eye(4, dtype=int)) % 2 == 0).all()
check('C3 Khare-Merkurjev representation: the mod-4 lifting conditions form an inconsistent F_2-linear system (no lift over Z/4)', ok)

# fixed spaces of the three involutions on k[E]+k[E] over F_2
E = [(0, 0), (1, 0), (0, 1), (1, 1)]
ok = True
for g in E[1:]:
    P = np.zeros((4, 4), int)
    for j, e in enumerate(E):
        P[E.index(((e[0] + g[0]) % 2, (e[1] + g[1]) % 2)), j] = 1
    P8 = np.block([[P, np.zeros((4, 4), int)], [np.zeros((4, 4), int), P]])
    ok &= 8 - np.linalg.matrix_rank(GF2((P8 - np.eye(8, dtype=int)) % 2)) == 4
check('C4 each involution of E fixes a 4-dimensional subspace of k[E]+k[E] (projective fixed locus P^3, codimension 4 in P^7)', ok)

# ------------------------------------------------------------ D. two-generator PD torsion
print('== D. Factorial valuations and the corner functional')
ok = True
for p in (2, 3, 5, 7):
    ok &= vpq(sp.factorial(p * p) / sp.factorial(p) ** p, p) == 1
    ok &= vpq(sp.factorial(p * p) / (sp.factorial(p) * sp.factorial(p) ** p), p) == 0
    for j in range(1, 4):
        r, s = p ** j, p ** (j + 1)
        ok &= vpq(sp.factorial(s) / sp.factorial(r) ** p, p) == 1
    for i in range(p):
        for jj in range(p):
            ok &= vpq(sp.factorial(i + p * jj) / sp.factorial(p) ** jj, p) == 0
check('D1 v_p((p^2)!/(p!)^p)=1, kappa unit, v_p(s!/(r!)^p)=1 for r=p^j, (i+pj)!/(p!)^j units (i,j<p)', ok)


def corner_test(p, s, r):
    idx = {}
    for m in range(s + 1):
        for n in range(s + 1):
            if m + n <= s + r:
                idx[(m, n)] = len(idx)
    rel = []
    def vec(d):
        v = [0] * len(idx)
        for k, c in d.items():
            v[idx[k]] = (v[idx[k]] + c) % p
        return v
    for (m, n) in idx:
        if (m + 1, n) in idx:
            rel.append(vec({(m + 1, n): m + 1, (m, n): -1}))
        if (m, n + 1) in idx:
            rel.append(vec({(m, n + 1): n + 1, (m, n): -1}))
        for h in range(1, s + 1):
            if m + h <= s and n + h <= s and m + n + h <= s + r:
                rel.append(vec({(m + h, n): math.comb(m + h, h), (m, n + h): -math.comb(n + h, h)}))
    corner = idx[(s, r)]
    kills = all(v[corner] % p == 0 for v in rel)
    tau = vec({(s, r): 1, (r, s): -1})
    GFp = galois.GF(p)
    R1 = np.linalg.matrix_rank(GFp(np.array(rel) % p))
    R2 = np.linalg.matrix_rank(GFp(np.array(rel + [tau]) % p))
    return kills and R2 == R1 + 1


ok = corner_test(2, 4, 2) and corner_test(3, 9, 3) and corner_test(2, 8, 4)
check('D2 degree (s+r,s,s): corner coefficient kills every relation mod p and tau is not in their span ((p,s,r)=(2,4,2),(3,9,3),(2,8,4))', ok)

ok = all((math.factorial(n * i) * math.factorial(n * j)) % (math.factorial(n) * (math.factorial(i) * math.factorial(j)) ** n) == 0
         for n in range(1, 11) for i in range(0, 6) for j in range(0, 6) if i + j > 0)
ok &= all(p * (p ** q - N) + N * (p - 1) == p ** (q + 1) - N for p in (2, 3, 5) for q in range(1, 5) for N in range(1, p ** q + 1))
check('D3 (ni)!(nj)!/(n!(i!j!)^n) integral; p(p^q-N)+N(p-1)=p^(q+1)-N', ok)

ok = True
for p in (2, 3, 5):
    for n in range(0, 5):
        ex = sp.Rational(p ** n - 1, p ** n)
        nxt = ex + sp.Rational(p - 1, p ** (n + 1))
        ok &= ex < 1 and nxt == sp.Rational(p ** (n + 1) - 1, p ** (n + 1))
check('D4 Tor classes w_n=a_n^(p^n-1)b_n^(p^n-1): exponents below 1, transition by a_(n+1)^(p-1)b_(n+1)^(p-1) gives w_(n+1)', ok)

# ------------------------------------------------------------ summary
nfail = sum(1 for _, okv in RESULTS if not okv)
print(f'== {len(RESULTS)} checks, {nfail} failures')
print('ALL PASS' if nfail == 0 else 'SOME FAILED')
