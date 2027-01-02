# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 2: the explicit identities printed in Chapter 2.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch02_identities.py    Needs: sympy
# Fresh recomputation of the explicit identities of Tome II.A, Chapter 2 (03_infinitesimal_sites.tex and its ch02_* files).
import itertools, math, random
import sympy as sp

FAILED = []
import time
T0 = time.time()
def report(name, ok, extra=''):
    extra = (extra + '  ' if extra else '') + f'[{time.time()-T0:.0f}s]'
    print(('PASS ' if ok else 'FAIL ') + name + ('  ' + extra if extra else ''), flush=True)
    if not ok: FAILED.append(name)

x, u, a, t, lam, X, Y = sp.symbols('x u a t lambda X Y')

# ---------- A: the actual-sheaf counterexample (prop:ci-actual-sheaf-counterexample, -kernel) ----------
g_a = a/(u + a)**2
G_a = u/(u + a)
f_a = a/((a - x)*(u + a))
f_x = u/((u + a)*(x + u))
Dop = lambda f: sp.diff((x + u)*f, u)
ok = sp.simplify(sp.diff(G_a, u) - g_a) == 0
ok &= sp.simplify((x + u)*f_a - (G_a + x/(a - x))) == 0
ok &= sp.simplify((x + u)*f_x - G_a) == 0
ok &= sp.simplify(Dop(f_a) - g_a) == 0 and sp.simplify(Dop(f_x) - g_a) == 0
F = sp.Function('F')
ok &= sp.simplify(Dop(F(x, u)) - ((x + u)*sp.diff(F(x, u), u) + F(x, u))) == 0
# substitution u = -x in (x+u) f = G_a + x f(x,0) forces f(x,0) = 1/(a-x)
f0 = sp.Symbol('f0')
sol = sp.solve(sp.Eq(0, G_a.subs(u, -x) + x*f0), f0)
ok &= len(sol) == 1 and sp.simplify(sol[0] - 1/(a - x)) == 0
# order one of D = t d/dt + 1:  D(hf) - h D(f) = t h' f
h = sp.Function('h'); fF = sp.Function('f')
Dt = lambda w: t*sp.diff(w, t) + w
ok &= sp.simplify(Dt(h(t)*fF(t)) - h(t)*Dt(fF(t)) - t*sp.diff(h(t), t)*fF(t)) == 0
report('A1 primitives, local boundaries, pole of the primitive, order of D', ok)

# kernel of q_h is (x+u)B_h, the telescoping Phi_S, the converse recursion, q_h(G) = -x Phi_S(g)
N = 9
rng = random.Random(20261221)
def rpoly(deg=3):
    return sum(sp.Rational(rng.randint(-5, 5)) * x**i for i in range(deg + 1))
def series_trunc(expr, var, n):
    return sp.expand(sp.series(expr, var, 0, n).removeO())
def q_h(coeffs, n=N):   # sum f_k (-x)^k, truncated x-adically at x^n
    return series_trunc(sum(c*(-x)**k for k, c in enumerate(coeffs)), x, n)
ok = True
hden = 1 + 2*x + 3*x**2             # h(0) != 0
b = [rpoly()/hden for _ in range(N + 1)]
fco = [sp.together(x*b[0])] + [sp.together(x*b[k] + b[k - 1]) for k in range(1, N + 1)]   # (x+u) * sum b_k u^k
ok &= q_h(fco[:N]) == 0                # vanishes modulo x^N (the tail starts at (-x)^N)
bb = [sp.cancel(fco[0]/x)]
for k in range(1, N):
    bb.append(sp.cancel((fco[k] - bb[k - 1])/x))
ok &= all(sp.simplify(bb[k] - b[k]) == 0 for k in range(N))
# Phi_S
gco = [rpoly()/hden for _ in range(N + 2)]
Phi = lambda co, n=N: series_trunc(sum((-x)**k * c / (k + 1) for k, c in enumerate(co)), x, n)
fco2 = [rpoly()/hden for _ in range(N + 3)]
Dco = [(k + 1)*(fco2[k] + x*fco2[k + 1]) for k in range(N + 2)]   # [u^k] D f
ok &= sp.expand(Phi(Dco) - series_trunc(fco2[0], x, N)) == 0
# coefficient identity [u^n] D f = (n+1)(f_n + x f_{n+1}) from the operator itself
fs = sum(fco2[k]*u**k for k in range(N + 3))
Dfs = sp.expand(sp.diff((x + u)*fs, u))
ok &= all(sp.simplify(Dfs.coeff(u, k) - Dco[k]) == 0 for k in range(N))
# converse: r = Phi(g) in S, f_n as in the text; check f_n + x f_{n+1} = g_n/(n+1)
r = sp.Symbol('r')
fn = lambda n: (-1)**n / x**n * (r - sum((-x)**k * gco[k]/(k + 1) for k in range(n)))
ok &= all(sp.simplify(fn(n) + x*fn(n + 1) - gco[n]/(n + 1)) == 0 for n in range(6))
# q_h(G) = -x Phi_S(g) for the zero-constant primitive G
Gco = [0] + [gco[k]/(k + 1) for k in range(N + 1)]
ok &= sp.expand(q_h(Gco, N) + series_trunc(x*sum((-x)**k*gco[k]/(k + 1) for k in range(N + 1)), x, N)) == 0
report('A2 kernel of substitution, telescoping Phi_S, converse recursion, q_h(G) = -x Phi_S(g)', ok)

# ---------- B: the cusp v^2 = u^3 (ex:cusp-full-de-rham) ----------
U, V = sp.symbols('U V')
def red(p):    # normal form modulo v^2 - u^3, basis u^i v^j, j in {0,1}
    p = sp.Poly(sp.expand(p), U, V)
    out = 0
    for (i, j), c in p.terms():
        out += c * U**(i + 3*(j//2)) * V**(j % 2)
    return sp.expand(out)
def basisA(w):
    return [U**i*V**j for j in (0, 1) for i in range(w + 1) if 2*i + 3*j == w]
def coords(p, basis):
    p = sp.Poly(red(p), U, V)
    d = dict(((i, j), c) for (i, j), c in p.terms())
    vec = []
    for m in basis:
        mi = sp.Poly(m, U, V).monoms()[0]
        vec.append(d.pop(mi, 0))
    assert not any(d.values()), d
    return vec
okB = True; trunc_dims = {}
for w in range(0, 31):
    A0 = basisA(w)
    Bdu = basisA(w - 2) if w >= 2 else []
    Bdv = basisA(w - 3) if w >= 3 else []
    rel = basisA(w - 6) if w >= 6 else []   # the relation -3u^2 du + 2v dv has weight 6
    n1 = len(Bdu) + len(Bdv)
    def vec1(a_, b_):
        return coords(a_, Bdu) + coords(b_, Bdv)
    R = sp.Matrix([vec1(-3*U**2*c, 2*V*c) for c in rel]) if rel else sp.zeros(0, n1)
    Dm = sp.Matrix([vec1(sp.diff(m, U), sp.diff(m, V)) for m in A0]) if A0 else sp.zeros(0, n1)
    rkR = R.rank() if rel else 0
    dimOm1 = n1 - rkR
    if rel: okB &= rkR == len(rel)
    rk_d0 = (Dm.col_join(R).rank() - rkR) if A0 else 0
    om2 = [U**0] if w == 5 else ([U] if w == 7 else [])
    def d1(a_, b_):
        val = red(sp.diff(b_, U) - sp.diff(a_, V))
        # reduce modulo (u^2, v): keep the coefficients of 1 and u
        val = sp.Poly(val, U, V)
        c0 = val.coeff_monomial(1) if True else 0
        c1 = val.coeff_monomial(U)
        return [c0] if w == 5 else ([c1] if w == 7 else [])
    if om2:
        D1 = sp.Matrix([d1(m, 0) for m in Bdu] + [d1(0, m) for m in Bdv])
        # d1 must kill the relation vectors
        for c in rel:
            okB &= all(v == 0 for v in d1(-3*U**2*c, 2*V*c))
        rk_d1 = D1.rank()
    else:
        rk_d1 = 0
    dimA = len(A0); dimOm2 = len(om2)
    H0 = dimA - rk_d0
    H1 = dimOm1 - rk_d0 - rk_d1
    H2 = dimOm2 - rk_d1
    okB &= H0 == (1 if w == 0 else 0) and H1 == 0 and H2 == 0
    trunc_dims[w] = dimOm1 - rk_d0
okB &= {w: d for w, d in trunc_dims.items() if d} == {5: 1, 7: 1}
s = sp.Symbol('s')
tau_pull = sp.simplify(3*s**3*sp.diff(s**2, s) - 2*s**2*sp.diff(s**3, s))
okB &= tau_pull == 0
# d tau = 3 dv^du - 2 du^dv = -5 du^dv ; d(u tau) = du^tau + u d tau
okB &= (sp.diff(-2*U, U) - sp.diff(3*V, V)) == -5          # d(a du + b dv) = (b_U - a_V) du^dv with a = 3V, b = -2U
okB &= sp.expand(sp.diff(-2*U*U, U) - sp.diff(3*V*U, V)) == -7*U
report('B  cusp: full de Rham complex exact in positive weights <= 30; truncation H^1 in weights 5 and 7; d tau, d(u tau)', okB,
       f'truncated H^1 dims {dict((w, d) for w, d in trunc_dims.items() if d)}')

# ---------- C: the Legendre family ----------
Fp = X*(X - 1)*(X - lam)
yv = sp.sqrt(Fp)
omega = 1/yv; eta = X/yv            # coefficients of dX
nu = sp.diff(1/yv, lam)
okC = sp.simplify(nu - omega/(2*(X - lam))) == 0
okC &= sp.simplify(sp.diff(1/yv, lam, 2) - 3*omega/(4*(X - lam)**2)) == 0
rr = yv/(X - lam)
okC &= sp.simplify(sp.diff(rr, X) - (eta/2 - lam/2*omega + lam*(1 - lam)*nu)) == 0
okC &= sp.simplify(X*nu - (omega/2 + lam*nu)) == 0
aa = 1/(2*(1 - lam)); bb_ = -1/(2*lam*(1 - lam))
# cohomology relation: 0 = eta/2 - lam/2 omega + lam(1-lam) nabla omega  =>  nabla omega = a omega + b eta
okC &= sp.simplify((lam/2)/(lam*(1 - lam)) - aa) == 0 and sp.simplify((-sp.Rational(1, 2))/(lam*(1 - lam)) - bb_) == 0
# nabla eta = (1/2) omega + lam nabla omega = a omega - a eta
okC &= sp.simplify(sp.Rational(1, 2) + lam*aa - aa) == 0 and sp.simplify(lam*bb_ + aa) == 0
G = sp.Matrix([[aa, aa], [bb_, -aa]])
P = sp.Matrix([[1, aa], [0, bb_]])
Acomp = sp.simplify(P.inv()*(G*P + sp.diff(P, lam)))
Atext = sp.Matrix([[0, 1/(4*lam*(1 - lam))], [1, -(1 - 2*lam)/(lam*(1 - lam))]])
okC &= sp.simplify(Acomp - Atext) == sp.zeros(2, 2)
# Picard-Fuchs identity with exact right side
lhs = lam*(1 - lam)*3/(4*(X - lam)**2) + (1 - 2*lam)/(2*(X - lam)) - sp.Rational(1, 4)
rhs_prim = X*(X - 1)/(2*(X - lam)*yv)
okC &= sp.simplify(sp.diff(rhs_prim, X) - lhs/yv) == 0
okC &= sp.simplify(rhs_prim - yv/(2*(X - lam)**2)) == 0
okC &= sp.expand(sp.diff(Fp, X) - 4*X*(X - 1) - (-X**2 + 2*(1 - lam)*X + lam)) == 0
okC &= sp.simplify(sp.together(lhs*4*(X - lam)**2) - (-X**2 + 2*(1 - lam)*X + lam)) == 0
# contraction of the difference of the two lifts with omega
Fx = sp.diff(Fp, X)
okC &= sp.simplify(sp.diff(yv, lam) + X*(X - 1)/(2*yv)) == 0
Dx = -X*(X - 1)/Fx
okC &= sp.simplify(Dx/yv + X*(X - 1)/(Fx*yv)) == 0
report('C1 Legendre: nu, d_x r, x nu, the first-order matrix, companion matrix, Picard-Fuchs identity, lift contraction', okC)

# at infinity: u = 1/x, z = y/x^2, z^2 = u(1-u)(1-lam u)
zz = sp.Symbol('z')
useries = zz**2
for _ in range(6):
    useries = sp.expand(series_trunc(zz**2/((1 - useries)*(1 - lam*useries)), zz, 12))
okI = sp.expand(series_trunc(useries*(1 - useries)*(1 - lam*useries) - zz**2, zz, 12)) == 0
du = sp.diff(useries, zz)
om_inf = series_trunc(-du/zz, zz, 6)                 # omega = -du/z
eta_inf = series_trunc(-du/(useries*zz), zz, 6)      # eta = -du/(u z)
okI &= sp.expand(om_inf).coeff(zz, 0) == -2 and all(sp.expand(om_inf).coeff(zz, 1) == 0 for _ in [0])
e = sp.expand(eta_inf)
okI &= e.coeff(zz, -2) == -2 and e.coeff(zz, -1) == 0
# d/dlam of 2/z at fixed x equals 1/(z (x - lam)): 2x^2/y
okI &= sp.simplify(sp.diff(2*X**2/yv, lam) - (X**2/yv)/(X - lam)) == 0
report('C2 Legendre at infinity: omega = -2dz + O(z^2), eta = -2 z^-2 dz + regular (no residue), regular derivative of 2/z', okI)

# p-curvature in characteristic three. FracElement equality over GF(3) compares unnormalized
# numerator/denominator pairs (the denominator need not be monic), so equality is tested on differences.
K3, L3 = sp.field('L3', sp.GF(3))
Z = lambda e: (e - 0).numer == 0
EQ = lambda Am, Bm: all(Z(Am[i][j] - Bm[i][j]) for i in range(2) for j in range(2))
qq = L3*(L3 - 1); hh = L3 + 1
A3 = [[K3(0), K3(1)/(4*L3*(1 - L3))], [K3(1), -(1 - 2*L3)/(L3*(1 - L3))]]
okP = Z(A3[0][1] + 1/qq) and Z(A3[1][1] - hh/qq) and Z(qq.diff(L3) + hh) and Z(hh**2 - qq - 1)
def mmul(Am, Bm): return [[sum(Am[i][k]*Bm[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def mdiff(Am): return [[Am[i][j].diff(L3) for j in range(2)] for i in range(2)]
def madd(Am, Bm): return [[Am[i][j] + Bm[i][j] for j in range(2)] for i in range(2)]
M1 = A3; M2 = madd(mdiff(M1), mmul(A3, M1)); M3 = madd(mdiff(M2), mmul(A3, M2))
okP &= EQ(M2, [[-1/qq, hh/qq**2], [hh/qq, -hh**2/qq**2]])
okP &= EQ(M3, [[hh/qq**2, 1/qq**2], [-hh**2/qq**2, -hh/qq**2]])
okP &= EQ(mmul(M3, M3), [[K3(0)]*2]*2) and not Z(M3[0][1])
okP &= Z(M3[0][0]*M3[1][1] - M3[0][1]*M3[1][0])
den = L3**2*(L3 - 1)**2
okP &= EQ(M3, [[(L3 + 1)/den, 1/den], [-(L3 + 1)**2/den, -(L3 + 1)/den]])
# the third power of a derivation is a derivation in characteristic 3, and T_1^3 = 3! T_3
okP &= math.factorial(3) % 3 == 0
report('C3 Legendre p-curvature in characteristic 3: M_2, M_3 as displayed; rank one, square zero', okP)

# ---------- F: the nodal Ext group (ex:node-derived-ext) ----------
xv, vv = sp.symbols('x v')
n = sp.Function('n')(xv, vv)
act = {'x': lambda w: xv*w, 'dx': lambda w: -sp.diff(w, xv), 'y': lambda w: sp.diff(w, vv), 'dy': lambda w: vv*w}
def right(w, word):   # w . (g1 g2 ...) = (((w . g1) . g2) ...)
    for g in word: w = act[g](w)
    return w
okF = True
okF &= sp.simplify(right(n, ['dx', 'x']) - right(n, ['x', 'dx']) - n) == 0     # d_x x - x d_x = 1
okF &= sp.simplify(right(n, ['dy', 'y']) - right(n, ['y', 'dy']) - n) == 0
for g1, g2 in [('x', 'y'), ('x', 'dy'), ('dx', 'y'), ('dx', 'dy')]:
    okF &= sp.simplify(right(n, [g1, g2]) - right(n, [g2, g1])) == 0
okF &= sp.simplify(right(n, ['x', 'y']) - xv*sp.diff(n, vv)) == 0
report('F  nodal right D-module: Weyl relations, commutations, right multiplication by xy = x d_v', okF)

# ---------- H: cusp bases over k[t^p] ----------
okH = True
for p in (2, 3, 5, 7, 11):
    Ssemi = set(range(0, 400)) - {1}
    e = {r: min(m for m in Ssemi if m % p == r) for r in range(p)}
    okH &= e == {r: (p + 1 if r == 1 else r) for r in range(p)}
    okH &= all((m in Ssemi) == (m >= e[m % p]) for m in range(0, 300))
    okH &= (3*p - 2*p) in Ssemi and 3 not in {2 + s for s in Ssemi}   # t^{3p} = t^{2p} t^p, t^3 not in t^2 A
report('H  cusp semigroup: residue-class minima 0, p+1, 2, ..., p-1; t^3 notin (t^2), t^{3p} in (t^{2p})', okH)

# ---------- I: invisible maps ----------
okI2 = True
for p in (2, 3, 5, 7):
    sN = lambda n_: (p**n_ - 1)//(p - 1)
    okI2 &= sN(0) == 0 and all(p**n_ - sN(n_ + 1) == -sN(n_) for n_ in range(12))
    zs, ts = sp.symbols('z t')
    for n_ in range(3):
        lhs_ = sp.Poly((zs**p - ts*zs)**(p**n_), zs, ts, modulus=p)
        rhs_ = sp.Poly(zs**(p**(n_ + 1)) - ts**(p**n_)*zs**(p**n_), zs, ts, modulus=p)
        okI2 &= lhs_ == rhs_
report('I  ghost elements: t^{p^n} b_{n+1} = b_n for s_n = (p^n-1)/(p-1); (z^p - tz)^{p^n} in characteristic p', okI2)

# ---------- L: Fitting decomposition over Z/p^n with Frobenius = linear F (sigma = id) ----------
def mat_mod(M, m): return [[c % m for c in row] for row in M]
def mat_mul(A_, B_, m): return [[sum(A_[i][k]*B_[k][j] for k in range(len(B_))) % m for j in range(len(B_[0]))] for i in range(len(A_))]
okL = True
for trial in range(60):
    while True:   # keep |M| = mod**rnk small: the check enumerates M
        p = rng.choice([2, 3, 5]); nl = rng.randint(1, 3); mod = p**nl; rnk = rng.randint(1, 4)
        if mod**rnk <= 4096: break
    Fm = [[rng.randrange(mod) for _ in range(rnk)] for _ in range(rnk)]
    if trial % 3 == 0:   # make it partly nilpotent
        for i in range(rnk):
            for j in range(rnk):
                if j <= i: Fm[i][j] = (Fm[i][j]*p) % mod
    elems = list(itertools.product(range(mod), repeat=rnk))
    def apply(Mx, v): return tuple(sum(Mx[i][j]*v[j] for j in range(rnk)) % mod for i in range(rnk))
    powm = [[int(i == j) for j in range(rnk)] for i in range(rnk)]
    pows = [powm]
    for _ in range(2*len(elems).bit_length() + 4):
        powm = mat_mul(Fm, powm, mod); pows.append(powm)
    rr = len(elems).bit_length() + 2
    img = {apply(pows[rr], v) for v in elems}
    ker = {v for v in elems if apply(pows[rr], v) == (0,)*rnk}
    img2 = {apply(pows[2*rr], v) for v in elems}
    ker2 = {v for v in elems if apply(pows[2*rr], v) == (0,)*rnk}
    okL &= img == img2 and ker == ker2 and img & ker == {(0,)*rnk} and len(img)*len(ker) == len(elems)
    okL &= {apply(Fm, v) for v in img} == img     # F bijective on the image part
report('L  Fitting decomposition M_n = im F^r (+) ker F^r, F bijective on the image (60 random cases)', okL)

# ---------- O: the logarithm cocycle on the torus ----------
t0, t1, t2 = sp.symbols('t0 t1 t2', positive=True)
eps1, eps2 = sp.symbols('e1 e2')
L = lambda d, base: sum((-1)**(k + 1)*sp.Rational(1, k)*(d/base)**k for k in range(1, 9))
# cocycle: log(t2/t0) = log(t2/t1) + log(t1/t0), as series in the differences to total order 8
t1e = t0 + eps1; t2e = t0 + eps1 + eps2
c = sp.expand(L(eps1 + eps2, t0) - L(eps2, t1e) - L(eps1, t0))
c = series_trunc(series_trunc(c.subs(eps2, eps2*sp.Symbol('s')), sp.Symbol('s'), 9).subs(sp.Symbol('s'), 1), eps1, 9)
cpoly = sp.Poly(sp.expand(c), eps1, eps2)
okO = all(sum(m) >= 9 for m, cf in cpoly.terms() if cf != 0)
report('O  torus logarithm cocycle: log(t2/t0) = log(t2/t1) + log(t1/t0) to total order 8', okO)

print('ALL PASS' if not FAILED else 'FAILED: ' + ', '.join(FAILED))
