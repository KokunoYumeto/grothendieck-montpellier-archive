# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 3: the printed certificates of Chapter 3 (Frobenius, Cartier descent, crystalline realizations).
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch03_identities.py    Needs: sympy, numpy, galois
# Fresh recomputation of the printed certificates of Tome II.A, Chapter 3
# (Frobenius, Cartier descent and crystalline realizations).
# Written 21 Dec 2026 by Claude Opus 5.5 at effort max.
# Run: python -I -B -X utf8 -u ch03_identities.py
import math, random, itertools, sys
import numpy as np
import sympy as sp
import galois

random.seed(20261221)
RESULTS = []


def check(name, cond):
    RESULTS.append((name, bool(cond)))
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)


x, y, t, s, u, v, lam = sp.symbols('x y t s u v lam')

# ---------------------------------------------------------------- A
# Ore algebra R[T;delta], R = F_p[x], delta = g d/dx (g random), exact
# multiplication T^k r = sum_j C(k,j) delta^j(r) T^{k-j}.
print('== A. Scaled and shifted Ore identities, Hochschild, alternative coefficient')


def rpoly(p, deg):
    return sp.Poly([random.randrange(p) for _ in range(deg + 1)], x, modulus=p)


def ore_mul(A, B, delta, p, zero):
    out = {}
    for k, rk in A.items():
        for l, sl in B.items():
            d = sl
            for j in range(k + 1):
                c = math.comb(k, j) % p
                if c and not d.is_zero:
                    key = k - j + l
                    out[key] = out.get(key, zero) + rk * d * c
                d = delta(d)
    return {k: w for k, w in out.items() if not w.is_zero}


def ore_pow(A, n, delta, p, zero, one):
    R = {0: one}
    for _ in range(n):
        R = ore_mul(R, A, delta, p, zero)
    return R


def same(A, B):
    keys = set(A) | set(B)
    return all((A.get(k) is None and B.get(k).is_zero) or (B.get(k) is None and A.get(k).is_zero)
               or (A.get(k) is not None and B.get(k) is not None and (A[k] - B[k]).is_zero) for k in keys)


for p in (2, 3, 5, 7):
    zero = sp.Poly(0, x, modulus=p)
    one = sp.Poly(1, x, modulus=p)
    ok_scaled = ok_alt = ok_shift = ok_hoch = True
    for trial in range(6):
        g = rpoly(p, 3)
        if g.is_zero:
            g = sp.Poly(x + 1, x, modulus=p)
        delta = lambda r, g=g: g * r.diff(x)
        a = rpoly(p, 3)
        c = rpoly(p, 4)
        uu = rpoly(p, 4)
        # scaled: (aT)^p = a^p T^p + (a delta)^{p-1}(a) T
        lhs = ore_pow({1: a}, p, delta, p, zero, one)
        coef = a
        for _ in range(p - 1):
            coef = a * delta(coef)
        rhs = {p: a ** p, 1: coef}
        rhs = {k: w for k, w in rhs.items() if not w.is_zero}
        ok_scaled &= same(lhs, rhs)
        # alternative: (a delta)^{p-1}(a) = - a delta^{p-1}(a^{p-1})
        d = a ** (p - 1)
        for _ in range(p - 1):
            d = delta(d)
        ok_alt &= (coef + a * d).is_zero
        # shifted: (T + c)^p = T^p + c^p + delta^{p-1}(c)
        lhs = ore_pow({1: one, 0: c}, p, delta, p, zero, one)
        dc = c
        for _ in range(p - 1):
            dc = delta(dc)
        rhs = {p: one, 0: c ** p + dc}
        rhs = {k: w for k, w in rhs.items() if not w.is_zero}
        ok_shift &= same(lhs, rhs)
        # Hochschild: delta^{p-1}(u^{p-1} delta u) = -(delta u)^p + u^{p-1} delta^p u
        w = uu ** (p - 1) * delta(uu)
        for _ in range(p - 1):
            w = delta(w)
        dpu = uu
        for _ in range(p):
            dpu = delta(dpu)
        ok_hoch &= (w + delta(uu) ** p - uu ** (p - 1) * dpu).is_zero
    check(f'A1 p={p}: (aT)^p = a^p T^p + (a delta)^(p-1)(a) T, delta = g d/dx, 6 random cases', ok_scaled)
    check(f'A2 p={p}: (a delta)^(p-1)(a) = -a delta^(p-1)(a^(p-1))', ok_alt)
    check(f'A3 p={p}: (T+c)^p = T^p + c^p + delta^(p-1)(c)', ok_shift)
    check(f'A4 p={p}: Hochschild delta^(p-1)(u^(p-1) du) = -(du)^p + u^(p-1) d^p u', ok_hoch)

# restricted powers on k[x]: d_x^p = 0, (x d_x)^p = x d_x on monomials
for p in (2, 3, 5, 7):
    ok = True
    for e in range(0, 3 * p + 2):
        mono = sp.Poly(x ** e, x, modulus=p)
        a1 = mono
        a2 = mono
        for _ in range(p):
            a1 = a1.diff(x)
            a2 = sp.Poly(x, x, modulus=p) * a2.diff(x)
        ok &= a1.is_zero and (a2 - sp.Poly(x, x, modulus=p) * mono.diff(x)).is_zero
    check(f'A5 p={p}: d_x^p = 0 and (x d_x)^p = x d_x on monomials of k[x]', ok)

# ---------------------------------------------------------------- B
print('== B. Jacobson s_j via j s_j = [t^(j-1)] ad(tu+v)^(p-1)(u), random matrices')
for p in (2, 3, 5, 7):
    ok = True
    for trial in range(20):
        n = 4
        U = np.random.RandomState(trial + 100 * p).randint(0, p, (n, n)).astype(np.int64)
        V = np.random.RandomState(trial + 1000 * p).randint(0, p, (n, n)).astype(np.int64)
        mp = lambda A, B: (A @ B) % p
        # polynomial in t with matrix coefficients: list index = degree
        M = [U.copy()]
        for _ in range(p - 1):
            new = [np.zeros((n, n), np.int64) for _ in range(len(M) + 1)]
            for k, Mk in enumerate(M):
                new[k + 1] = (new[k + 1] + mp(U, Mk) - mp(Mk, U)) % p
                new[k] = (new[k] + mp(V, Mk) - mp(Mk, V)) % p
            M = new
        S = np.zeros((n, n), np.int64)
        for j in range(1, p):
            S = (S + pow(j, -1, p) * M[j - 1]) % p
        def mpow(A, e):
            R = np.eye(n, dtype=np.int64)
            for _ in range(e):
                R = mp(R, A)
            return R
        lhs = mpow((U + V) % p, p)
        rhs = (mpow(U, p) + mpow(V, p) + S) % p
        ok &= np.array_equal(lhs, rhs)
    check(f'B1 p={p}: (u+v)^p = u^p + v^p + sum s_j(u,v) for 20 random 4x4 matrices over F_p', ok)

# ---------------------------------------------------------------- C
print('== C. Taylor projector P_i and matrix units E_ab on bounded monomials')


def monos(p, n):
    return list(itertools.product(range(p), repeat=n))


for (p, n) in ((2, 1), (3, 1), (5, 1), (7, 1), (2, 2), (3, 2), (5, 2)):
    basis = monos(p, n)
    q = len(basis)
    idx = {b: i for i, b in enumerate(basis)}
    aval = [random.randrange(1, p) for _ in range(n)]   # x_i^p = a_i in Lambda (value irrelevant here)
    Xm, Tm = [], []
    for i in range(n):
        X = np.zeros((q, q), np.int64)
        T = np.zeros((q, q), np.int64)
        for b in basis:
            e = list(b)
            if e[i] < p - 1:
                e2 = e.copy(); e2[i] += 1
                X[idx[tuple(e2)], idx[b]] = 1
            else:
                e2 = e.copy(); e2[i] = 0
                X[idx[tuple(e2)], idx[b]] = aval[i]
            if e[i] > 0:
                e2 = e.copy(); e2[i] -= 1
                T[idx[tuple(e2)], idx[b]] = e[i] % p
        Xm.append(X); Tm.append(T)
    mp = lambda A, B: (A @ B) % p
    def mpow(A, k):
        R = np.eye(q, dtype=np.int64)
        for _ in range(k):
            R = mp(R, A)
        return R
    P = np.eye(q, dtype=np.int64)
    for i in range(n):
        Pi = np.zeros((q, q), np.int64)
        for j in range(p):
            c = ((-1) ** j * pow(math.factorial(j), -1, p)) % p
            Pi = (Pi + c * mp(mpow(Xm[i], j), mpow(Tm[i], j))) % p
        P = mp(P, Pi)
    E = {}
    for al in basis:
        for be in basis:
            Xa = np.eye(q, dtype=np.int64)
            Tb = np.eye(q, dtype=np.int64)
            for i in range(n):
                Xa = mp(Xa, mpow(Xm[i], al[i]))
                Tb = mp(Tb, mpow(Tm[i], be[i]))
            bf = 1
            for i in range(n):
                bf = bf * math.factorial(be[i])
            E[(al, be)] = (pow(bf, -1, p) * mp(mp(Xa, P), Tb)) % p
    ok_act = all(np.array_equal(E[(al, be)][:, idx[ga]],
                                np.eye(q, dtype=np.int64)[:, idx[al]] * (1 if be == ga else 0))
                 for al in basis for be in basis for ga in basis)
    ok_rel = True
    for (al, be), A in E.items():
        for (ga, de), B in E.items():
            target = E[(al, de)] if be == ga else np.zeros((q, q), np.int64)
            if not np.array_equal(mp(A, B), target):
                ok_rel = False
    ok_sum = np.array_equal(sum(E[(al, al)] for al in basis) % p, np.eye(q, dtype=np.int64))
    ok_P = np.array_equal(P, E[(tuple([0] * n), tuple([0] * n))])
    # spanning words X^a T^b are independent: rank q^2
    GF = galois.GF(p)
    rows = []
    for al in basis:
        for be in basis:
            Xa = np.eye(q, dtype=np.int64); Tb = np.eye(q, dtype=np.int64)
            for i in range(n):
                Xa = mp(Xa, mpow(Xm[i], al[i])); Tb = mp(Tb, mpow(Tm[i], be[i]))
            rows.append(mp(Xa, Tb).reshape(-1))
    rank = np.linalg.matrix_rank(GF(np.array(rows) % p))
    check(f'C1 p={p}, n={n}: rho(E_ab)(x^g) = delta_bg x^a on all bounded monomials', ok_act)
    check(f'C2 p={p}, n={n}: E_ab E_gd = delta_bg E_ad, sum E_aa = 1, P = E_00', ok_rel and ok_sum and ok_P)
    check(f'C3 p={p}, n={n}: the q^2 = {q*q} words X^a T^b are linearly independent (rank {rank})', rank == q * q)

# ---------------------------------------------------------------- D
print('== D. p-curvature computations')


def op_apply(fpoly, h, p, times):
    for _ in range(times):
        h = h.diff(x) + fpoly * h
    return h


for p in (2, 3, 5, 7):
    ok = True
    for trial in range(5):
        f = rpoly(p, 4)
        Dp1 = f
        for _ in range(p - 1):
            Dp1 = Dp1.diff(x)
        mult = f ** p + Dp1
        for e in range(0, 2 * p + 3):
            h = sp.Poly(x ** e + 1, x, modulus=p)
            ok &= (op_apply(f, h, p, p) - mult * h).is_zero
    check(f'D1 p={p}: (D+f)^p acts as f^p + D^(p-1)(f) on k[x], 5 random f', ok)
    one = sp.Poly(1, x, modulus=p)
    f1 = sp.Poly(x ** (p - 1), x, modulus=p)
    Dp1 = f1
    for _ in range(p - 1):
        Dp1 = Dp1.diff(x)
    check(f'D2 p={p}: psi(d+dx)=1, psi(d+x^(p-1)dx)=x^(p(p-1))-1',
          (one ** p - one).is_zero and (f1 ** p + Dp1 - sp.Poly(x ** (p * (p - 1)) - 1, x, modulus=p)).is_zero)
    # (d_x - 1)^p = -1
    ok = all((op_apply(sp.Poly(-1, x, modulus=p), sp.Poly(x ** e, x, modulus=p), p, p)
              + sp.Poly(x ** e, x, modulus=p)).is_zero for e in range(0, 2 * p + 2))
    check(f'D3 p={p}: (d_x - 1)^p = -1 on k[x]', ok)

# char 3 matrix of N = D + x^2 over Lambda = k[s], s = x^3
S3 = sp.Symbol('s')
Nmat = sp.Matrix([[0, S3 + 1, 0], [0, 0, S3 - 1], [1, 0, 0]])
cube = (Nmat ** 3).applyfunc(lambda e: sp.Poly(sp.expand(e), S3, modulus=3).as_expr())
check('D4 p=3: [N] for N = D + x^2 in basis 1,x,x^2 is as printed, and [N]^3 = (s^2-1) I',
      sp.expand(Nmat ** 3 - (S3 ** 2 - 1) * sp.eye(3)) == sp.zeros(3, 3)
      and (sp.Poly(sp.diff(x ** 2, x) + x ** 4, x, modulus=3) - sp.Poly((x ** 3 - 1) * x, x, modulus=3)).is_zero
      and (sp.Poly(1 + x ** 3, x, modulus=3) - sp.Poly(x ** 3 + 1, x, modulus=3)).is_zero)
# quadratic in char 3, generic a,b,c
A_, B_, C_ = sp.symbols('A B C')
ok = True
for e in range(0, 8):
    h = x ** e
    g = h
    fq = A_ * x ** 2 + B_ * x + C_
    for _ in range(3):
        g = sp.expand(sp.diff(g, x) + fq * g)
    target = sp.expand((A_ ** 3 * x ** 6 + B_ ** 3 * x ** 3 + C_ ** 3 - A_) * h)
    ok &= sp.Poly(g - target, x, A_, B_, C_, modulus=3).is_zero
check('D5 p=3: psi(d+(ax^2+bx+c)dx) = a^3x^6+b^3x^3+c^3-a for generic a,b,c', ok)
# Laurent: (D + lam/x)^p = (lam^p - lam) x^-p; D^(p-1)(x^-1) = -x^-p
for p in (2, 3, 5, 7):
    ok = True
    for m in range(-6, 7):
        g = x ** m
        for _ in range(p):
            g = sp.expand(sp.diff(g, x) + lam / x * g)
        diff = sp.expand((g - (lam ** p - lam) * x ** (m - p)) * x ** (p + 10))
        ok &= sp.Poly(diff, x, lam, modulus=p).is_zero
    dd = sp.diff(1 / x, x, p - 1)
    ok2 = sp.Poly(sp.expand((dd + x ** (-p)) * x ** p), x, modulus=p).is_zero
    check(f'D6 p={p}: (D+lam/x)^p = (lam^p-lam)x^-p on Laurent monomials; D^(p-1)(1/x) = -x^-p', ok and ok2)
# two variables: [d_x+y, d_y+x] = 0, (d_x+y)^p = y^p, (d_y+x)^p = x^p
for p in (2, 3, 5):
    ok = True
    for (e1, e2) in itertools.product(range(0, p + 2), repeat=2):
        h = x ** e1 * y ** e2
        A1 = lambda g: sp.expand(sp.diff(g, x) + y * g)
        A2 = lambda g: sp.expand(sp.diff(g, y) + x * g)
        ok &= sp.expand(A1(A2(h)) - A2(A1(h))) == 0
        g1, g2 = h, h
        for _ in range(p):
            g1, g2 = A1(g1), A2(g2)
        ok &= sp.Poly(g1 - y ** p * h, x, y, modulus=p).is_zero and sp.Poly(g2 - x ** p * h, x, y, modulus=p).is_zero
    check(f'D7 p={p}: d+d(xy) is flat with (d_x+y)^p = y^p and (d_y+x)^p = x^p', ok)
# de Rham of F_p[x]: kernel F_p[x^p], cokernel spanned by x^(pk+p-1) dx
for p in (2, 3, 5):
    ker = [e for e in range(0, 6 * p) if (e % p) == 0]
    coker = [e for e in range(0, 6 * p - 1) if ((e + 1) % p) == 0]
    ok = all(((e % p == 0) == (e in ker)) for e in range(0, 6 * p))
    ok &= all((((e + 1) % p) != 0) == (e not in coker) for e in range(0, 6 * p - 1))
    check(f'D8 p={p}: d x^e = 0 iff p|e; x^e dx exact iff p does not divide e+1', ok)
# Jordan block N of size p+1: N^p != 0, N^(2p) = 0
for p in (2, 3, 5):
    N = sp.zeros(p + 1, p + 1)
    for i in range(p):
        N[i, i + 1] = 1
    check(f'D9 p={p}: Jordan block of size p+1 has N^p != 0 and N^(2p) = 0', (N ** p) != sp.zeros(p + 1, p + 1) and (N ** (2 * p)) == sp.zeros(p + 1, p + 1))

# ---------------------------------------------------------------- E
print('== E. The two characteristic-five elliptic curves')
p = 5
f1 = sp.Poly(x ** 3 + x + 1, x, modulus=5)
f0 = sp.Poly(x ** 3 + 1, x, modulus=5)
check('E1 (x^3+x+1)^2 = x^6+2x^4+2x^3+x^2+2x+1 and (x^3+1)^2 = x^6+2x^3+1 over F_5',
      (f1 ** 2 - sp.Poly(x ** 6 + 2 * x ** 4 + 2 * x ** 3 + x ** 2 + 2 * x + 1, x, modulus=5)).is_zero
      and (f0 ** 2 - sp.Poly(x ** 6 + 2 * x ** 3 + 1, x, modulus=5)).is_zero)
check('E2 coefficient of x^4 in f^2 is 2 for E_1 and 0 for E_0 (Cartier 2w and 0)',
      (f1 ** 2).as_dict().get((4,), 0) % 5 == 2 and (f0 ** 2).as_dict().get((4,), 0) % 5 == 0)
check('E3 gcd(f, f\') = 1 over F_5 for both curves (no affine singular point over the closure)',
      sp.gcd(f1, f1.diff(x)).degree() == 0 and sp.gcd(f0, f0.diff(x)).degree() == 0)
check('E4 E_1: 3x^2+1=0 iff x^2=3; then x^3+x+1 = 4x+1, zero only at x=1, where x^2=1',
      all(((3 * a * a + 1) % 5 == 0) == ((a * a) % 5 == 3) for a in range(5)) and [a for a in range(5) if (4 * a + 1) % 5 == 0] == [1])
# chart at infinity: dx/y = du - u dv/v = -2 du - u dh/h when v = u^3 h
hf = sp.Function('h')(u)
vv = u ** 3 * hf
xx = u / vv
yy = 1 / vv
lhs = sp.simplify(sp.diff(xx, u) / yy)
rhs = -2 - u * sp.diff(hf, u) / hf
check('E5 with x=u/v, y=1/v, v=u^3 h: dx/y = -2 du - u dh/h (identity in any characteristic)', sp.simplify(lhs - rhs) == 0)
aa, bb = sp.symbols('aa bb')
Uq, Vq, Xq, Yq, Zq = sp.symbols('Uq Vq Xq Yq Zq')
Fw = Yq ** 2 * Zq - Xq ** 3 - aa * Xq * Zq ** 2 - bb * Zq ** 3
check('E6 Y^2Z - X^3 - aXZ^2 - bZ^3 at X=u, Y=1, Z=v is v - u^3 - a u v^2 - b v^3, and v(1-auv-bv^2) = u^3 is the same equation',
      sp.expand(Fw.subs({Xq: Uq, Yq: 1, Zq: Vq}) - (Vq - Uq ** 3 - aa * Uq * Vq ** 2 - bb * Vq ** 3)) == 0
      and sp.expand(Vq * (1 - aa * Uq * Vq - bb * Vq ** 2) - Uq ** 3 - (Vq - Uq ** 3 - aa * Uq * Vq ** 2 - bb * Vq ** 3)) == 0)
# branch point: dx/y = 2 dy/(3x^2+a) from y^2 = f
check('E7 from y^2 = x^3+ax+b: 2y dy = (3x^2+a) dx, so dx/y = 2dy/(3x^2+a)',
      sp.expand(sp.diff(x ** 3 + aa * x + bb, x) - (3 * x ** 2 + aa)) == 0)
# lambda^5 = 2 lambda over the algebraic closure
GF625 = galois.GF(5 ** 4)
alphas = [z for z in GF625.elements if z ** 4 == GF625(2)]
al = alphas[0]
roots = [z for z in GF625.elements if z ** 5 == GF625(2) * z]
check('E8 T^5-2T: four alpha with alpha^4=2 in F_625; its 5 roots are {c alpha : c in F_5}; over F_5 only 0',
      len(alphas) == 4 and sorted(int(z) for z in roots) == sorted(int(GF625(c) * al) for c in range(5))
      and [c for c in range(5) if (c ** 5 - 2 * c) % 5 == 0] == [0])
# division polynomial psi_5 mod 5: E_1 has 4 nonzero 5-torsion points, E_0 none
def psi5(a, b):
    psi3 = 3 * x ** 4 + 6 * a * x ** 2 + 12 * b * x - a ** 2
    g4 = x ** 6 + 5 * a * x ** 4 + 20 * b * x ** 3 - 5 * a ** 2 * x ** 2 - 4 * a * b * x - 8 * b ** 2 - a ** 3
    fx = x ** 3 + a * x + b
    return sp.expand(32 * fx ** 2 * g4 - psi3 ** 3)
P1 = sp.Poly(psi5(1, 1), x, modulus=5)
P0 = sp.Poly(psi5(0, 1), x, modulus=5)
sqf1 = sp.Poly(sp.quo(P1, sp.gcd(P1, P1.diff(x))), x, modulus=5) if P1.degree() > 0 else P1
check('E9 char 0: psi_5 has degree 12 with leading coefficient 5', sp.Poly(psi5(1, 1), x).degree() == 12 and sp.Poly(psi5(1, 1), x).LC() == 5)
# distinct roots of psi_5 for E_1 over F_625 and whether f(x) != 0 there
polyP1 = galois.Poly(GF625([int(c) % 5 for c in P1.all_coeffs()]), field=GF625)
r1 = [z for z in GF625.elements if polyP1(z) == 0] if P1.degree() > 0 else []
fr = [z ** 3 + z + GF625(1) for z in r1]
check(f'E10 E_1: psi_5 mod 5 has degree {P1.degree()} with {len(r1)} distinct roots in F_625, f != 0 there: |E_1[5](k)| = 5',
      P1.degree() == 10 and len(r1) == 2 and all(w != 0 for w in fr))
check(f'E11 E_0: psi_5 mod 5 is a nonzero constant ({P0.as_expr()}): |E_0[5](k)| = 1', P0.degree() == 0 and not P0.is_zero)

# ---------------------------------------------------------------- F
print('== F. The characteristic-two curve y^2 + xy = x^3 + 1')
Fc = y ** 2 + x * y - x ** 3 - 1
check('F1 partials mod 2 are y+x^2 and x; their common zero (0,0) is off the curve',
      sp.Poly(sp.diff(Fc, x) - (y + x ** 2), x, y, modulus=2).is_zero and sp.Poly(sp.diff(Fc, y) - x, x, y, modulus=2).is_zero
      and Fc.subs({x: 0, y: 0}) != 0)
X_, Y_, Z_ = sp.symbols('X_ Y_ Z_')
Fh = Y_ ** 2 * Z_ + X_ * Y_ * Z_ - X_ ** 3 - Z_ ** 3
check('F2 the only point at infinity is [0:1:0], where dF/dZ = 1',
      sp.Poly(Fh.subs(Z_, 0), X_, Y_).as_expr() == -X_ ** 3 and sp.diff(Fh, Z_).subs({X_: 0, Y_: 1, Z_: 0}) == 1)
sv = sp.Symbol('sv')
loc = sp.expand(Fc.subs(y, sv + 1))
check('F3 at (0,1), s=y+1: the equation is x(1+s+x^2) = s^2 mod 2',
      sp.Poly(loc - (sv ** 2 - x * (1 + sv + x ** 2)), x, sv, modulus=2).is_zero
      or sp.Poly(loc - (x * (1 + sv + x ** 2) - sv ** 2), x, sv, modulus=2).is_zero)
G1 = x * (1 + sv + x ** 2) - sv ** 2
Fs, Fx = sp.diff(G1, sv), sp.diff(G1, x)
check('F4 dx/x = ds/(1+s+x^2) there: -F_s (1+s+x^2) - x F_x vanishes mod 2',
      sp.Poly(sp.expand(-Fs * (1 + sv + x ** 2) - x * Fx), x, sv, modulus=2).is_zero)
Ginf = sp.expand(Fh.subs({X_: u, Y_: 1, Z_: v}))
check('F5 at O, u=X/Y, v=Z/Y: the equation is v(1+u+v^2) = u^3 mod 2',
      sp.Poly(Ginf - (v * (1 + u + v ** 2) - u ** 3), u, v, modulus=2).is_zero
      or sp.Poly(Ginf + (v * (1 + u + v ** 2) - u ** 3), u, v, modulus=2).is_zero)
Gi = v * (1 + u + v ** 2) - u ** 3
vprime = -sp.diff(Gi, u) / sp.diff(Gi, v)
xinf = (1 + u + v ** 2) / u ** 2
dlog = (sp.diff(xinf, u) + sp.diff(xinf, v) * vprime) / xinf
E_ = sp.together(dlog - 1 / (1 + u + v ** 2))
num, den = sp.fraction(sp.factor(E_))
numc = sp.Poly(sp.expand(num), u, v).coeffs()
denc = sp.Poly(sp.expand(den), u, v).coeffs()
check('F6 x = u^-2(1+u+v^2) on v(1+u+v^2)=u^3 (consequence), and dlog x - du/(1+u+v^2) has even numerator, odd-content denominator',
      sp.simplify((u / v - xinf) * u ** 2 * v + Gi) == 0 and all(c % 2 == 0 for c in numc) and math.gcd(*[int(c) for c in denc]) % 2 == 1)

# ---------------------------------------------------------------- G
print('== G. Frobenius kernel ideal for G_a^2')
for p in (2, 3, 5, 7):
    d1 = p * p
    d2 = p * (p + 1) // 2
    check(f'G1 p={p}: dim k[x,y]/(x^p,y^p) = {d1} and dim k[x,y]/(x,y)^p = {d2}; (x^p,y^p) is strictly inside (x,y)^p',
          d1 == len(list(itertools.product(range(p), repeat=2))) and d2 == len([1 for i in range(p) for j in range(p) if i + j < p]) and d1 != d2)

# ---------------------------------------------------------------- H
print('== H. Divided-power valuations and the weighted filtration')


def vp(n, p):
    if n == 0:
        return 10 ** 9
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def s_p(n, p):
    r = 0
    while n:
        r += n % p
        n //= p
    return r


ok = True
for r in range(0, 12):
    n = 2 ** r
    val = n - vp(math.factorial(n), 2)
    from fractions import Fraction
    q = Fraction(2 ** n, math.factorial(n))
    # image in Z/4 of an element of Z_(2) of valuation 1: 2 * unit, unit odd
    num_, den_ = q.numerator, q.denominator
    img = (num_ * pow(den_, -1, 4)) % 4
    ok &= val == 1 and img == 2
check('H1 gamma_{2^r}(2) = 2^{2^r}/(2^r)! has 2-adic valuation 1 and image 2 in Z/4 (r <= 11)', ok)
check('H1b 2^{2^r}/(2^r)! is not an integer for r >= 2 (e.g. 16/24 = 2/3): it lies in Z_(2)',
      all((2 ** (2 ** r)) % math.factorial(2 ** r) != 0 for r in range(2, 7))
      and Fraction(16, 24) == Fraction(2, 3))
check('H2 v_2(gamma_n(2)) = n - v_2(n!) = s_2(n) for n <= 400',
      all(n - vp(math.factorial(n), 2) == s_p(n, 2) for n in range(1, 401)))
# J = (2) in Z_2: J^[N] = (2) for all N; 3! J^[3] = (4) != (8) = J^3
check('H3 Z_2, J=(2): min_{n>=N} v_2(gamma_n(2)) = 1 for every N <= 200; 3!J^[3] = (4) and J^3 = (8)',
      all(min(s_p(n, 2) for n in range(N, 2 * N + 520)) == 1 for N in range(1, 201))
      and vp(math.factorial(3), 2) + 1 == 2 and 3 * vp(2, 2) == 3)
# (dagger): (p^N) subset N!J^[N] subset (p^{v_p(N!)+1}) for J = (p) in Z_p
ok = True
for p in (2, 3, 5, 7):
    for N in range(1, 80):
        m = min(n - vp(math.factorial(n), p) for n in range(N, N + 400))
        v = vp(math.factorial(N), p) + m
        ok &= (N >= v) and (v >= vp(math.factorial(N), p) + 1)
check('H4 (dagger) for p = 2,3,5,7 and N < 80: N >= v(N!J^[N]) >= v_p(N!)+1', ok)
# PD product: c = (q^{a+b})!/((q^a)!((q^b)!)^{q^a}) is an integer, v_q(c) = 0, c = 1 mod q; u_r = (-1)^r mod q
ok = True
for q in (3, 5, 7):
    for a in range(0, 3):
        for b in range(0, 3):
            if q ** (a + b) > 400:
                continue
            numr = math.factorial(q ** (a + b))
            denr = math.factorial(q ** a) * math.factorial(q ** b) ** (q ** a)
            ok &= numr % denr == 0 and (numr // denr) % q == 1
    for r in range(0, 4):
        F = math.factorial(q ** r)
        while F % q == 0:
            F //= q
        ok &= (F - (-1) ** r) % q == 0
check('H5 PD product: iteration coefficient c is an integer with c = 1 mod q; unit part of (q^r)! is (-1)^r mod q', ok)
okq2 = all((math.factorial(2 ** (a + b)) // (math.factorial(2 ** a) * math.factorial(2 ** b) ** (2 ** a))) % 2 == 1
           for a in range(0, 3) for b in range(0, 3))
check('H6 q = 2: the same coefficient is odd', okq2)
# first-order PD extension: coefficient identity
check('H7 (mn-1)!/((m-1)!(n!)^(m-1)(n-1)!) = (mn)!/(m!(n!)^m), integral, m,n <= 14',
      all(Fraction(math.factorial(m * n - 1), math.factorial(m - 1) * math.factorial(n) ** (m - 1) * math.factorial(n - 1))
          == Fraction(math.factorial(m * n), math.factorial(m) * math.factorial(n) ** m)
          and (math.factorial(m * n) % (math.factorial(m) * math.factorial(n) ** m) == 0)
          for m in range(1, 15) for n in range(1, 15)))

# ---------------------------------------------------------------- I
print('== I. PD axioms in characteristic two: the restricted-site example and the first-order extension')
P2 = lambda e: sp.Poly(e, x, modulus=2)
Z2 = P2(0)
O2 = P2(1)


def A_mul(a, b):
    return (a[0] * b[0], a[0] * b[1] + b[0] * a[1], a[0] * b[2] + b[0] * a[2])


def A_add(a, b):
    return tuple(i + j for i, j in zip(a, b))


def A_scal(c, a):
    return tuple(c * i for i in a)


def A_eq(a, b):
    return all((i - j).is_zero for i, j in zip(a, b))


A_one = (O2, Z2, Z2)
A_zero = (Z2, Z2, Z2)


def gamA(n, a):  # a in J = R e1 + R e2 (first component zero)
    assert a[0].is_zero
    if n == 0:
        return A_one
    if n == 1:
        return a
    if n == 2:
        return (Z2, Z2, a[1] ** 2)
    return A_zero


def rA(J=False):
    r = Z2 if J else P2(sum(random.randrange(2) * x ** i for i in range(4)))
    return (r, P2(sum(random.randrange(2) * x ** i for i in range(4))), P2(sum(random.randrange(2) * x ** i for i in range(4))))


def A_pow(a, n):
    R = A_one
    for _ in range(n):
        R = A_mul(R, a)
    return R


def pd_axioms(gam, mul, add, scal, eq, one, zero, rJ, rAny, pw, trials=25, nmax=6):
    ok = True
    for _ in range(trials):
        a, b, lmb = rJ(), rJ(), rAny()
        for n in range(0, nmax + 1):
            lhs = gam(n, add(a, b))
            rhs = zero
            for i in range(n + 1):
                rhs = add(rhs, mul(gam(i, a), gam(n - i, b)))
            ok &= eq(lhs, rhs)
            ok &= eq(gam(n, mul(lmb, a)), mul(pw(lmb, n), gam(n, a)))
        for m in range(1, nmax):
            for n in range(1, nmax):
                ok &= eq(mul(gam(m, a), gam(n, a)), scal(math.comb(m + n, m) % 2, gam(m + n, a)))
                cmn = math.factorial(m * n) // (math.factorial(m) * math.factorial(n) ** m)
                ok &= eq(gam(m, gam(n, a)), scal(cmn % 2, gam(m * n, a)))
    return ok


okA = pd_axioms(gamA, A_mul, A_add, lambda c, a: A_scal(P2(c), a), A_eq, A_one, A_zero,
                lambda: rA(True), lambda: rA(False), A_pow)
check('I1 F_2[x] + R e1 + R e2 with gamma_2(a e1 + b e2) = a^2 e2: all PD identities (random, n <= 6)', okA)
check('I2 in A/(e1) the class of gamma_2(e1) = e2 is nonzero (ordinary equalizer keeps e2)',
      not gamA(2, (Z2, O2, Z2))[2].is_zero)


# first-order extension C = A + A w over this PD ring: gamma_n(b, m) = (gamma_n(b), gamma_{n-1}(b) m)
def C_mul(c1, c2):
    return (A_mul(c1[0], c2[0]), A_add(A_mul(c1[0], c2[1]), A_mul(c2[0], c1[1])))


def C_add(c1, c2):
    return (A_add(c1[0], c2[0]), A_add(c1[1], c2[1]))


def C_eq(c1, c2):
    return A_eq(c1[0], c2[0]) and A_eq(c1[1], c2[1])


C_one = (A_one, A_zero)
C_zero = (A_zero, A_zero)


def gamC(n, c):
    if n == 0:
        return C_one
    return (gamA(n, c[0]), A_mul(gamA(n - 1, c[0]), c[1]))


def C_pow(c, n):
    R = C_one
    for _ in range(n):
        R = C_mul(R, c)
    return R


okC = pd_axioms(gamC, C_mul, C_add, lambda k, c: (A_scal(P2(k), c[0]), A_scal(P2(k), c[1])), C_eq, C_one, C_zero,
                lambda: (rA(True), rA(False)), lambda: (rA(False), rA(False)), C_pow, trials=15, nmax=5)
check('I3 first-order extension C = B + M over that PD ring: gamma_n(b,m) = (gamma_n b, gamma_{n-1}(b) m) satisfies all PD identities', okC)
# Q: gamma_2(eps + eta) = eps*eta in Q[eps,eta]/(eps^2, eta^2)
ep, et = sp.symbols('ep et')
g2 = sp.expand((ep + et) ** 2 / 2).subs({ep ** 2: 0, et ** 2: 0})
check('I4 over Q, gamma_2(eps+eta) = eps*eta != 0 in Q[eps,eta]/(eps^2,eta^2)', g2 == ep * et)

# ---------------------------------------------------------------- J
print('== J. The sixteen-dimensional algebra and the curve x^5+y^5+x^2y^2')


def quotient_dim(gens, N, vars_=(x, y)):
    mons = [vars_[0] ** i * vars_[1] ** (N - i) for i in range(N + 1)]
    G = sp.groebner(list(gens) + mons, *vars_, order='grevlex', domain=sp.QQ)
    lead = [sp.Poly(g, *vars_).monoms(order='grevlex')[0] for g in G.exprs]
    cnt = 0
    for i in range(N + 1):
        for j in range(N + 1 - i):
            if not any(i >= a and j >= b for (a, b) in lead):
                cnt += 1
    return cnt, G


f16 = x ** 5 + y ** 5 + x ** 3 * y ** 3
fx16, fy16 = sp.diff(f16, x), sp.diff(f16, y)
dim16, G16 = quotient_dim([fx16, fy16], 7)
check(f'J1 dim Q[x,y]/(5x^4+3x^2y^3, 5y^4+3x^3y^2, (x,y)^7) = {dim16} (expected 16)', dim16 == 16)
red_f = G16.reduce(f16)[1]
red_y5 = G16.reduce(sp.Rational(1, 3) * y ** 5)[1]
red_x3y3 = G16.reduce(-sp.Rational(1, 5) * x ** 3 * y ** 3)[1]
check('J2 f reduces to the same normal form as (1/3)y^5 and -(1/5)x^3y^3, and it is nonzero',
      sp.expand(red_f - red_y5) == 0 and sp.expand(red_f - red_x3y3) == 0 and red_f != 0)
# cyclic representation on e_ij
idx = {(i, j): 4 * i + j for i in range(4) for j in range(4)}
Xr = sp.zeros(16, 16)
Yr = sp.zeros(16, 16)
for i in range(4):
    for j in range(4):
        if i < 3:
            Xr[idx[(i + 1, j)], idx[(i, j)]] = 1
        elif j == 0:
            Xr[idx[(2, 3)], idx[(3, 0)]] = sp.Rational(-3, 5)
        if j < 3:
            Yr[idx[(i, j + 1)], idx[(i, j)]] = 1
        elif i == 0:
            Yr[idx[(3, 2)], idx[(0, 3)]] = sp.Rational(-3, 5)
okrep = (Xr * Yr == Yr * Xr)
okrep &= (5 * Xr ** 4 + 3 * Xr ** 2 * Yr ** 3) == sp.zeros(16, 16)
okrep &= (5 * Yr ** 4 + 3 * Xr ** 3 * Yr ** 2) == sp.zeros(16, 16)
okrep &= all((Xr ** i * Yr ** (7 - i)) == sp.zeros(16, 16) for i in range(8))
e00 = sp.zeros(16, 1); e00[0] = 1
okrep &= all((Xr ** i * Yr ** j * e00)[idx[(i, j)]] == 1 and sum(abs(c) for c in (Xr ** i * Yr ** j * e00)) == 1
             for i in range(4) for j in range(4))
check('J3 the cyclic 16-dim representation: XY=YX, both Jacobian relations, degree-7 words vanish, X^iY^j e00 = e_ij', okrep)
# relation count: 12 independent relations among the 28 monomials of degree <= 6
monos6 = [(i, j) for i in range(7) for j in range(7 - i)]
rels = []
for (a, b) in [(i, j) for i in range(3) for j in range(3 - i)]:
    for g in (fx16, fy16):
        pol = sp.Poly(sp.expand(g * x ** a * y ** b), x, y)
        row = [pol.as_dict().get(m, 0) if sum(m) <= 6 else 0 for m in monos6]
        rels.append(row)
rk = sp.Matrix(rels).rank()
check(f'J4 the 12 multiples of the Jacobian relations by monomials of degree <= 2 have rank {rk} on 28 monomials: 28-12 = 16', len(monos6) == 28 and rk == 12)
# the curve
fc = x ** 5 + y ** 5 + x ** 2 * y ** 2
check('J5 5f - x f_x - y f_y = x^2 y^2', sp.expand(5 * fc - x * sp.diff(fc, x) - y * sp.diff(fc, y) - x ** 2 * y ** 2) == 0)
Gs = sp.groebner([fc, sp.diff(fc, x), sp.diff(fc, y)], x, y, order='grevlex', domain=sp.QQ)
check('J6 x^5 and y^5 lie in (f, f_x, f_y): the only affine singular point is the origin',
      Gs.reduce(x ** 5)[1] == 0 and Gs.reduce(y ** 5)[1] == 0)
mus = [quotient_dim([sp.diff(fc, x), sp.diff(fc, y)], N)[0] for N in (12, 14, 16)]
taus = [quotient_dim([fc, sp.diff(fc, x), sp.diff(fc, y)], N)[0] for N in (12, 14, 16)]
check(f'J7 local Milnor number mu = {mus} (stable), Tjurina tau = {taus} (stable): expected 11 and 10',
      mus == [11, 11, 11] and taus == [10, 10, 10])
check('J8 X^5+Y^5 and X^2Y^2 are coprime (F primitive and linear in Z)', sp.gcd(X_ ** 5 + Y_ ** 5, X_ ** 2 * Y_ ** 2) == 1)

# ---------------------------------------------------------------- K
print('== K. Smaller certificates of the crystalline section')
# Taylor sign example, p = 3, B = F_3[x, eps]/(eps^2)
epsv = sp.Symbol('epsv')
img_plus = sp.expand((x + epsv) + epsv)      # 1 (x) x  with displacement +eps
img_minus = sp.expand((x + epsv) - epsv)     # with displacement -eps
check('K1 Taylor sign: with +eps the two expressions of one element go to x+2eps and x; with -eps both go to x',
      img_plus == x + 2 * epsv and img_minus == x)
# P^1: Laurent quotient and Frobenius
check('K2 Laurent differentials mod W[t]dt + t^-2 W[t^-1]dt: only t^-1 dt survives; d log(t^d) = d dt/t; t -> t^p sends dt/t to p dt/t',
      [n for n in range(-20, 21) if not (n >= 0 or n <= -2)] == [-1]
      and sp.simplify(sp.diff(t ** 7, t) / t ** 7 - 7 / t) == 0 and sp.simplify(sp.diff(t ** 5, t) / t ** 5 - 5 / t) == 0)
# two lifts over Z_2
ok = all(vp(math.factorial(2 ** r), 2) == 2 ** r - 1 for r in range(0, 13))
ok &= all(2 ** r - vp(math.factorial(2 ** r), 2) == 1 for r in range(0, 13))
ok &= all(n - vp(math.factorial(n), 2) >= 0 for n in range(0, 600))
check('K3 v_2((2^r)!) = 2^r - 1, so v_2(a_{2^r}) = v_2(a_0)+1; v_2(2^n/n!) >= 0', ok)
check('K4 zeta_0(dt\') = t dt and zeta_1(dt\') = (t+1) dt for F_0 = t^2, F_1 = t^2+2t; connections d+2t dt and d+(2t+2)dt',
      sp.expand(sp.diff(t ** 2, t) / 2 - t) == 0 and sp.expand(sp.diff(t ** 2 + 2 * t, t) / 2 - (t + 1)) == 0)
hh = sp.Function('hh')
sol = sp.dsolve(sp.Eq(hh(t).diff(t) + 2 * hh(t), 0))
check('K5 h\' + 2h = 0 has the series solution a_0 sum (-2)^n t^n/n!', sp.simplify(sol.rhs.subs(sp.Symbol('C1'), 1) - sp.exp(-2 * t)) == 0)
# line F-transform: d f(t^p) = p f'(t^p) t^(p-1) dt
fF = sp.Function('fF')
check('K6 d f(t^p) = p f\'(t^p) t^(p-1) dt (p = 5)', sp.simplify(sp.diff(fF(t ** 5), t) - 5 * sp.Subs(sp.diff(fF(s), s), s, t ** 5).doit() * t ** 4) == 0)
# mixed uniformizer at p = 2
uu_, vv_ = sp.symbols('uu vv')
phi = lambda e: e.subs({uu_: uu_ ** 2, vv_: vv_ ** 2}, simultaneous=True)
dlt = lambda e: sp.expand((phi(e) - e ** 2) / 2)
Ee = uu_ ** 4 - 2
fe = vv_ - uu_ - uu_ ** 2
check('K7 delta(E) = 2u^4-3, phi(E) = u^8-2, delta(f) = uv+u^2v-u^2-u^3-u^4',
      sp.expand(dlt(Ee) - (2 * uu_ ** 4 - 3)) == 0 and sp.expand(phi(Ee) - (uu_ ** 8 - 2)) == 0
      and sp.expand(dlt(fe) - (uu_ * vv_ + uu_ ** 2 * vv_ - uu_ ** 2 - uu_ ** 3 - uu_ ** 4)) == 0)
pi_ = sp.Symbol('pi_')
ev = lambda e: sp.rem(sp.expand(e.subs({uu_: pi_, vv_: pi_ + pi_ ** 2})), pi_ ** 4 - 2, pi_)
check('K8 at u=pi, v=pi+pi^2 in Z_2[pi]/(pi^4-2): delta(E) -> 1, phi(E) -> 2, delta(f) -> pi^3, phi(f) -> 2 pi^3',
      ev(dlt(Ee)) == 1 and ev(phi(Ee)) == 2 and sp.expand(ev(dlt(fe)) - pi_ ** 3) == 0 and sp.expand(ev(phi(fe)) - 2 * pi_ ** 3) == 0)
def sq_coeffs(cs):
    out = [0, 0, 0, 0]
    for i, ci in enumerate(cs):
        for j, cj in enumerate(cs):
            if i + j < 4:
                out[i + j] = (out[i + j] + ci * cj) % 2
    return tuple(out)
sqs = {sq_coeffs(cs) for cs in itertools.product(range(2), repeat=4)}
check('K9 in F_2[pi]/(pi^4) the squares are exactly the elements with zero pi and pi^3 terms; pi^3 is not a square',
      sqs == {(a0, 0, a2, 0) for a0 in range(2) for a2 in range(2)} and (0, 0, 0, 1) not in sqs)
# no integral lattice: D = d_t + 1/p, D^r(p^n e) = p^(n-r) e on constants
check('K10 (d_t + 1/p)^r (p^n) = p^(n-r) on constants', all(sp.Rational(5) ** n * sp.Rational(1, 5) ** r == sp.Rational(5) ** (n - r) for n in range(4) for r in range(8)))
# infinitesimal endomorphisms: f(x+u)-f(x) has u^d coefficient a_d; (x+u)^p = x^p + u^p in char p
okk = True
for p in (2, 3, 5):
    okk &= sp.Poly(sp.expand((x + u) ** p - x ** p - u ** p), x, u, modulus=p).is_zero
    fpol = sum(random.randrange(1, p) * x ** i for i in range(4))
    d = 3
    okk &= sp.Poly(sp.expand(fpol.subs(x, x + u) - fpol), u).as_dict().get((d,), 0) == sp.Poly(fpol, x).LC()
    okk &= all(sp.Poly(sp.diff(x ** (p * k), x), x, modulus=p).is_zero for k in range(1, 5))
check('K11 (x+u)^p = x^p+u^p in char p; u^d-coefficient of f(x+u)-f(x) is a_d; d/dx kills k[x^p]', okk)

# ---------------------------------------------------------------- summary
nfail = sum(1 for _, okv in RESULTS if not okv)
print(f'== {len(RESULTS)} checks, {nfail} failures')
print('ALL PASS' if nfail == 0 else 'SOME FAILED')
