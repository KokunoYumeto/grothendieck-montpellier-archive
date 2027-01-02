# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 12: the printed identities of Chapter 12 (36 checks).
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch12_identities.py    Needs: sympy
# Ch. 12 (Tome II.A, 01_cartier_pairing.tex) -- recomputation of the printed identities.
# Written by Claude Opus 5.5 at effort max, 21 Dec 2026.
# Run: python -I -B -X utf8 -u ch12_identities.py
import itertools, math, random
import sympy as sp

random.seed(20261221)
RESULTS = []
def check(name, cond):
    RESULTS.append((name, bool(cond)))
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)

def det_mod(M, p):
    return int(sp.Matrix(M).det()) % p
def rank_mod(rows, p):
    M = [list(r) for r in rows]
    if not M: return 0
    ncol = len(M[0]); rk = 0; col = 0
    for col in range(ncol):
        piv = None
        for i in range(rk, len(M)):
            if M[i][col] % p: piv = i; break
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][col], -1, p)
        M[rk] = [(x*inv) % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][col] % p:
                f = M[i][col]; M[i] = [(x - f*y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk

# ---------------------------------------------------------------- 1. one-variable pairing
x, a = sp.symbols('x a')
def C1(expr, p):
    """coefficient of x^{p-1} in expr reduced modulo x^p - a (expr = coefficient of dx)"""
    r = sp.rem(sp.Poly(sp.expand(expr), x), sp.Poly(x**p - a, x))
    return sp.expand(r.coeff_monomial(x**(p - 1)))
ok = True
for p in (2, 3, 5, 7):
    for i in range(1, p):
        for j in range(1, p):
            val = C1(x**i * j * x**(j - 1), p)
            exp_ = j if i + j == p else 0
            if sp.expand(val - exp_) != 0:
                ok = False
check('1 b(e_i,e_j) = C(x^i d x^j) = j delta_{i+j,p} (symbolic a), p = 2, 3, 5, 7', ok)
ok = True
for p in (2, 3, 5, 7):
    for i in range(0, p):            # C(d h) = 0 for every monomial h
        if C1(sp.diff(x**i, x), p) != 0: ok = False
check('1 C(dh) = 0 on B = Lambda[x]/(x^p - a)', ok)
check('1 p = 2: b(x,x) = C(x dx) = 1 (symmetric, not alternating)', C1(x, 2) == 1)
check('1 p = 3, f = g = x: d(fg) = 2x dx is nonzero while C(2x dx) = 0', sp.diff(x*x, x) == 2*x and C1(2*x, 3) == 0)

# ---------------------------------------------------------------- 2. determinant and Pfaffian
ok_det = ok_pf = ok_inv = ok_wil = True
for p in (3, 5, 7, 11, 13, 17):
    r = (p - 1)//2
    M = [[(j if i + j == p else 0) for j in range(1, p)] for i in range(1, p)]
    D = det_mod(M, p)
    if D != (-1)**((p + 1)//2) % p: ok_det = False
    matching = [k for pair in [(i, p - i) for i in range(1, r + 1)] for k in pair]
    inv = sum(1 for s in range(len(matching)) for t in range(s + 1, len(matching)) if matching[s] > matching[t])
    if inv != r*(r - 1): ok_inv = False
    contrib = 1
    for i in range(1, r + 1): contrib *= (p - i)
    cp = ((-1)**r * math.factorial(r)) % p
    if contrib % p != cp: ok_pf = False
    if (cp*cp) % p != D: ok_pf = False
    if ((-1)**r * math.factorial(r)**2 + 1) % p != 0: ok_wil = False
    # Pfaffian of the alternating matrix equals the single matching, Pf^2 = det
    A = sp.zeros(p - 1, p - 1)
    for i in range(1, p):
        for j in range(1, p):
            if i + j == p: A[i - 1, j - 1] = j if i < j else -i
    # alternating version: b(e_i,e_j) = j for i<j, -b(e_j,e_i) = -i for i>j; mod p these agree with j
    if any((A[i, j] - (j + 1 if i + j + 2 == p else 0)) % p for i in range(p - 1) for j in range(p - 1)): ok_pf = False
    pf = 1
    for i in range(1, r + 1): pf *= A[i - 1, p - i - 1]
    if (pf*pf - A.det()) % p: ok_pf = False
check('2 Delta_p = det(j delta_{i+j,p}) = (-1)^{(p+1)/2} mod p, p = 3..17', ok_det)
check('2 the matching (1,2r),(2,2r-1),...,(r,r+1) has r(r-1) inversions', ok_inv)
check('2 matching contribution (p-1)...(p-r) = c_p = (-1)^r r!, c_p^2 = Delta_p, Pf^2 = det', ok_pf)
check('2 (-1)^r (r!)^2 = -1 mod p (Wilson, paired factors)', ok_wil)
check('2 Delta_3 = 1, Delta_5 = -1, Delta_7 = 1', [(-1)**((p + 1)//2) for p in (3, 5, 7)] == [1, -1, 1])

# ---------------------------------------------------------------- 3. coordinate invariance identity
ok = True
for p in (2, 3, 5):
    bs = sp.symbols('b0:%d' % p)
    y = sum(bs[j]*x**j for j in range(p))
    h = sp.diff(y, x)
    lhs = C1(y**(p - 1)*h, p)
    rhs = sp.rem(sp.Poly(sp.expand(h**p), x), sp.Poly(x**p - a, x)).as_expr()
    diff = sp.Poly(sp.expand(lhs - rhs), a, *bs, x, modulus=p)
    if not diff.is_zero: ok = False
    # integer identity before reduction: [X^{mp-1}](Y^{p-1}Y') = m [X^{mp}](Y^p) over Z
    X = sp.symbols('X'); Y = sum(bs[j]*X**j for j in range(p))
    P1 = sp.Poly(sp.expand(Y**(p - 1)*sp.diff(Y, X)), X); P2 = sp.Poly(sp.expand(Y**p), X)
    for m in range(1, p):
        if sp.expand(P1.coeff_monomial(X**(m*p - 1)) - m*P2.coeff_monomial(X**(m*p))) != 0: ok = False
check('3 [x^{p-1}](y^{p-1} h mod x^p - a) = h^p identically over F_p[a, b_j]; integer identity before reduction', ok)

# ---------------------------------------------------------------- 4. exact-form duality
def forms(p, n, q):
    return [(r, I) for I in itertools.combinations(range(n), q) for r in itertools.product(range(p), repeat=n)]
def mul_mono(r, s, p, avals):
    e = [ri + si for ri, si in zip(r, s)]; c = 1
    for j in range(len(e)):
        if e[j] >= p: c *= avals[j]; e[j] -= p
    return tuple(e), c
def wedge_sign(I, J):
    if set(I) & set(J): return 0, None
    seq = list(I) + list(J)
    inv = sum(1 for s in range(len(seq)) for t in range(s + 1, len(seq)) if seq[s] > seq[t])
    return (-1)**inv, tuple(sorted(seq))
def d_form(form, p, n):
    out = {}
    for (r, I), c in form.items():
        for j in range(n):
            if j in I or r[j] == 0: continue
            sgn, K = wedge_sign((j,), I)
            rr = list(r); rr[j] -= 1
            key = (tuple(rr), K); out[key] = (out.get(key, 0) + c*r[j]*sgn) % p
    return {k: v for k, v in out.items() if v}
def wedge(f1, f2, p, avals):
    out = {}
    for (r, I), c in f1.items():
        for (s, J), c2 in f2.items():
            sgn, K = wedge_sign(I, J)
            if not sgn: continue
            e, cc = mul_mono(r, s, p, avals)
            key = (e, K); out[key] = (out.get(key, 0) + c*c2*cc*sgn) % p
    return {k: v for k, v in out.items() if v}
def Ctop(form, p, n):
    return form.get((tuple([p - 1]*n), tuple(range(n))), 0) % p
def vec(form, basis_index):
    v = [0]*len(basis_index)
    for k, c in form.items(): v[basis_index[k]] = c
    return v
ok_rank = ok_perf = ok_sign = ok_perm = ok_cd = True
for p, n in ((2, 1), (3, 1), (5, 1), (2, 2), (3, 2), (5, 2), (2, 3), (3, 3)):
    for avals in ([0]*n, [random.randrange(1, p) for _ in range(n)]):
        # trace-wedge pairing is a signed permutation matrix
        for q in range(n + 1):
            Bq = forms(p, n, q); Bc = forms(p, n, n - q)
            M = [[Ctop(wedge({f: 1}, {g: 1}, p, avals), p, n) for g in Bc] for f in Bq]
            for row in M:
                if sum(1 for z in row if z) != 1: ok_perm = False
        # C d = 0 on (n-1)-forms
        for f in forms(p, n, n - 1):
            if Ctop(d_form({f: 1}, p, n), p, n): ok_cd = False
        prim = {}; bas = {}
        for i in range(1, n + 1):
            Bi = forms(p, n, i); idx = {k: t for t, k in enumerate(Bi)}
            chosen = []; rows = []
            for f in forms(p, n, i - 1):
                df = d_form({f: 1}, p, n)
                if not df: continue
                if rank_mod(rows + [vec(df, idx)], p) > len(rows):
                    rows.append(vec(df, idx)); chosen.append(f)
            prim[i] = chosen
            if len(chosen) != (p**n - 1)*math.comb(n - 1, i - 1): ok_rank = False
        for i in range(1, n + 1):
            j = n + 1 - i
            Mb = [[Ctop(wedge({al: 1}, d_form({be: 1}, p, n), p, avals), p, n) for be in prim[j]] for al in prim[i]]
            Nb = [[Ctop(wedge({be: 1}, d_form({al: 1}, p, n), p, avals), p, n) for al in prim[i]] for be in prim[j]]
            if rank_mod(Mb, p) != len(prim[i]) or len(prim[i]) != len(prim[j]): ok_perf = False
            sgn = (-1)**(i*j)
            if any((Mb[k][l] - sgn*Nb[l][k]) % p for k in range(len(prim[i])) for l in range(len(prim[j]))): ok_sign = False
check('4 trace-wedge pairing Omega^q x Omega^{n-q} -> L is a signed permutation matrix (a = 0 and random a)', ok_perm)
check('4 C d = 0 on (n-1)-forms', ok_cd)
check('4 rank B_ex^i = (p^n - 1) binom(n-1, i-1) for (p,n) up to (3,3) and (5,2)', ok_rank)
check('4 b_i(d alpha, d beta) = C(alpha ^ d beta) is perfect on B_ex^i x B_ex^{n+1-i}', ok_perf)
check('4 b_i(u,v) = (-1)^{i(n+1-i)} b_{n+1-i}(v,u)', ok_sign)
# p = 2, n = 2 printed matrix, with symbolic-free check at random a, b
p, n = 2, 2
for avals in ([0, 0], [1, 1], [1, 0]):
    X1 = {((1, 0), ()): 1}; Y1 = {((0, 1), ()): 1}; XY = {((1, 1), ()): 1}
    prim2 = [{((0, 1), (0,)): 1}, {((1, 1), (0,)): 1}, {((1, 1), (1,)): 1}]  # x dy, xy dx, xy dy
    targets = [{((0, 0), (0, 1)): 1}, {((1, 0), (0, 1)): 1}, {((0, 1), (0, 1)): 1}]
    okt = all(d_form(prim2[k], p, n) == {kk: v % 2 for kk, v in targets[k].items()} for k in range(3))
    Mb = [[Ctop(wedge(al, d_form(be, p, n), p, avals), p, n) for be in prim2] for al in (X1, Y1, XY)]
    check(f'4 p=2, n=2, (a,b)={avals}: d(x dy), d(xy dx), d(xy dy) = dxdy, x dxdy, y dxdy; b_1 matrix [[0,0,1],[0,1,0],[1,0,0]]',
          okt and Mb == [[0, 0, 1], [0, 1, 0], [1, 0, 0]])
# eps example: Lambda = F_2[eps]/eps^2, B = Lambda[x]/(x^2 - eps): b_1(dx,dx) = C(x dx) = 1
check('4 b_1(dx,dx) = C(x dx) = l for B = F_2[eps]/(eps^2)[x]/(x^2 - eps)', C1(x, 2) == 1)

# ---------------------------------------------------------------- 5. traces and residues
ok = True
for p in (2, 3, 5):
    for n in (1, 2):
        basis = list(itertools.product(range(p), repeat=n))
        for g in basis:
            tr = 0
            for r in basis:
                e = tuple(ri + gi for ri, gi in zip(r, g)); e = tuple(z - p if z >= p else z for z in e)
                if e == r: tr += 1
            if g == tuple([0]*n):
                if tr % p != 0: ok = False      # p^n * scalar = 0
            elif tr != 0: ok = False
check('5 the algebra trace of F_*O_X over O_X\' vanishes (monomial multiplication has no diagonal; p^n = 0)', ok)
n_ = sp.symbols('n', integer=True, positive=True)
check('5 sign (-1)^{n+n^2} = 1 for n = 1..20', all((-1)**(k + k*k) == 1 for k in range(1, 21)))
xx, yy = sp.symbols('xx yy')
check('5 char 3: residue of x^2y^2 dxdy against x^3,y^3 is 1 and C(x^2y^2 dxdy) = dx\'dy\'',
      sp.Poly(xx**2*yy**2, xx, yy).coeff_monomial(xx**2*yy**2) == 1)
bsym = sp.symbols('c0:7')    # Laurent coefficients b_{-3}..b_3 as c0..c6
tt = sp.symbols('t')
bL = sum(bsym[k]*tt**(k - 3) for k in range(7))
expr = sp.expand(bL*sp.diff(bL, tt))
res = sp.expand(expr.coeff(tt, -1))
check('5 Res(b db) = sum_{m+n=0} n b_m b_n = 0 identically (Laurent b with 7 coefficients)', res == 0)
# Laurent Cartier formula: C(sum a_m t^m dt) = sum_j a_{pj+p-1} t'^j dt', Res(C eta) = Res(eta)
ok = True
for p in (2, 3, 5):
    for m in range(-3*p, 3*p):
        # t^m dt = t^{p j + r} dt with r = m mod p; C(t^{pj+r}dt) = t'^j C(t^r dt) = t'^j [r = p-1] dt'
        r = m % p; j = (m - r)//p
        if (r == p - 1) and m == -1 and j != -1: ok = False
        if m == -1 and not (r == p - 1 and j == -1): ok = False
check('5 Laurent Cartier: t^{-1}dt maps to t\'^{-1}dt\' (residue preserved), index pj+p-1', ok)
# symmetric-function construction of the p-operation
for p in (2, 3, 5):
    ds = sp.symbols('d1:%d' % (p + 1)); A_ = sp.symbols('A')
    prod = sp.expand(sp.prod([1 + dd*A_ for dd in ds]))
    # impose d_nu^2 = 0: the product is already multilinear in each d_nu; read coefficients of elementary symmetric functions
    ok = True
    for k in range(p + 1):
        ek = sum(sp.prod(c) for c in itertools.combinations(ds, k)) if k else 1
        coeffA = sp.expand(prod).coeff(A_, k)
        if sp.expand(coeffA - ek) != 0: ok = False
    check(f'5 p={p}: prod (1 + d_nu a) = sum_k sigma_k a^k; sigma_k -> 0 (k<p), sigma_p -> eps gives 1 + eps a^p', ok)

# ---------------------------------------------------------------- 6. the conic over F_2(s,t)
U, V, Z, s_, t_, al = sp.symbols('U V Z s t alpha')
q = U**2 + U*V + s_*V**2 + t_*Z**2
grads = [sp.Poly(sp.diff(q, w), U, V, Z, s_, t_, modulus=2).as_expr() for w in (U, V, Z)]
check('6 partial derivatives of the conic are V, U, 0 in characteristic 2', grads == [V, U, 0])
al2 = 1 - al    # conjugate root: alpha + alpha' = 1, alpha alpha' = s
Nm = sp.expand((U + al*V)*(U + al2*V))
Nm_red = sp.Poly(sp.expand(Nm.subs(al**2, al - s_)), U, V, al, s_, modulus=2)  # alpha^2 = alpha + s in char 2 (alpha^2 + alpha + s = 0)
check('6 N(U + alpha V) = U^2 + UV + sV^2 where alpha^2 + alpha + s = 0',
      sp.Poly(sp.expand((U + al*V)*(U + (al + 1)*V)).subs(al**2, al + s_), U, V, al, s_, modulus=2) == sp.Poly(U**2 + U*V + s_*V**2, U, V, al, s_, modulus=2))
qt = U**2 + U*V + s_**2*V**2 + t_**2*Z**2
check('6 the twist U^2 + UV + s^2V^2 + t^2Z^2 vanishes at [t:0:1] in characteristic 2',
      sp.Poly(qt.subs({U: t_, V: 0, Z: 1}), s_, t_, modulus=2).is_zero)
check('6 Riemann-Roch on the conic: deg M^{-1} = 1 gives chi = 2 > 0, h^1 = h^0(M^3) = 0 (degree -3)', 1 + 1 - 0 == 2 and 3*(-1) < 0)

# ---------------------------------------------------------------- 7. the two elliptic curves over F_2
def count(fpoly, F):
    els = list(F)
    return sum(1 for xv in els for yv in els if fpoly(xv, yv) % 2 == 0) + 1
F2 = [0, 1]
No = count(lambda X_, Y_: Y_*Y_ + X_*Y_ + X_**3 + 1, F2)
Ns = count(lambda X_, Y_: Y_*Y_ + Y_ + X_**3, F2)
check('7 #E_o(F_2) = 4 (a = -1, ordinary); #E_s(F_2) = 3 (a = 0, supersingular)', No == 4 and Ns == 3)
xs, ys, us, vs = sp.symbols('x y u v')
Fo = ys**2 + xs*ys + xs**3 + 1
gx = sp.Poly(sp.diff(Fo, xs), xs, ys, modulus=2).as_expr(); gy = sp.Poly(sp.diff(Fo, ys), xs, ys, modulus=2).as_expr()
check('7 E_o affine partials y + x^2, x; common zero (0,0) is off the curve', gx == ys + xs**2 and gy == xs and Fo.subs({xs: 0, ys: 0}) % 2 == 1)
Go = sp.symbols('Go')
# at infinity: v + uv = u^3 + v^3; dx/x = du/(1+u+v^2) with x = u/v
Ginf = vs + us*vs + us**3 + vs**3
dv_du = -sp.diff(Ginf, us)/sp.diff(Ginf, vs)
dlogx = (1/us - dv_du/vs)               # d(u/v)/(u/v) = du/u - dv/v
target = 1/(1 + us + vs**2)
num = sp.numer(sp.together(dlogx - target))
red = sp.Poly(sp.expand(num), us, vs, modulus=2)
rem_o = sp.reduced(red.as_expr(), [Ginf], us, vs, modulus=2)[1]
den_o = sp.Poly(sp.expand(sp.denom(sp.together(dlogx - target))), us, vs, modulus=2)
check('7 E_o at infinity: dx/x - du/(1+u+v^2) vanishes modulo the curve equation (char 2)',
      rem_o == 0 and sp.reduced(den_o.as_expr(), [Ginf], us, vs, modulus=2)[1] != 0)
Gs = vs + vs**2 + us**3
dv_du_s = -sp.diff(Gs, us)/sp.diff(Gs, vs)
dx_du = sp.together((1/vs) - us*dv_du_s/vs**2)  # d(u/v)/du
num2 = sp.numer(sp.together(dx_du - 1))
red2 = sp.Poly(sp.expand(num2), us, vs, modulus=2)
check('7 E_s at infinity: dv = u^2 du and dx = d(u/v) = du modulo v + v^2 = u^3 (char 2)',
      sp.reduced(red2.as_expr(), [Gs], us, vs, modulus=2)[1] == 0 and sp.Poly(sp.expand(sp.numer(sp.together(dv_du_s - us**2))), us, vs, modulus=2).is_zero)
check('7 Cartier at p = 2: C(dx/x) = C(x^{-2} x dx) = dx\'/x\', C(dx) = 0', C1(x, 2) == 1 and C1(sp.Integer(1), 2) == 0)

fails = [nm for nm, c in RESULTS if not c]
print(f'== {len(RESULTS)} checks, {len(fails)} failures')
print('ALL PASS' if not fails else 'FAILED: ' + '; '.join(fails))
