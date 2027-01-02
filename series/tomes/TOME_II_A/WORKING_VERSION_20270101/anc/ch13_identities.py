# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 13: the explicit identities of Chapter 13.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch13_identities.py    Needs: sympy
# For the Taylor recurrence in K, GPT-6.3 Astra (OpenAI), Codex at Ultra,
# uses exact truncated products over the integral polynomial ring (28 December 2026).
# Fresh-code checks of the explicit identities in Ch. 13 (ch13_weak_formal.tex).
# Claude Opus 5.5 at effort max, 21 Dec 2026.
import itertools, math, sys
import sympy as sp

ok_all = True
def report(name, ok, extra=''):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {extra}")

def gbinom(r, j):
    # generalized binomial coefficient C(r, j) for integer r, j >= 0
    num = 1
    for i in range(j):
        num *= (r - i)
    return num // math.factorial(j)

def vp(n, p):
    if n == 0: return 10**9
    n = abs(n); v = 0
    while n % p == 0: n //= p; v += 1
    return v

PRIMES = [2, 3, 5, 7]

# A1: C(-r, q) = -1 mod p for q = p^e >= r >= 1 (affine-line torus proof, l. ~885)
ok = True
for p in PRIMES:
    for r in range(1, 80):
        e = 0
        while p**e < r: e += 1
        for ee in (e, e+1, e+2):
            q = p**ee
            if (gbinom(-r, q) + 1) % p != 0: ok = False
report("A1 C(-r,p^e) = -1 mod p for p^e >= r", ok)

# A2: C(p^v m, p^v) = m mod p for p not dividing m, m of either sign (row description; curve boundary)
ok = True
for p in PRIMES:
    for v in range(0, 4):
        for m in range(-60, 61):
            if m == 0 or m % p == 0: continue
            if (gbinom(p**v * m, p**v) - m) % p != 0: ok = False
report("A2 C(p^v m, p^v) = m mod p (m of either sign)", ok)

# A3: C(-m, p^r) = (-1)^{p^r} C(m+p^r-1, p^r), nonzero mod p, when p^r > m (pole-regularity lemma)
ok = True
for p in PRIMES:
    for m in range(1, 60):
        r = 0
        while p**r <= m: r += 1
        h = p**r
        if gbinom(-m, h) != (-1)**h * math.comb(m + h - 1, h): ok = False
        if math.comb(m + h - 1, h) % p == 0: ok = False
report("A3 C(-m,p^r) = (-1)^{p^r} C(m+p^r-1,p^r), unit, for p^r > m", ok)

# A4: C(-m, h) = -1 mod p for h = p^r >= m >= 1 (algebraic pole-detection argument)
#     C(-m, h) = (-1)^h C(m+h-1, h); the latter is reduced mod p by Lucas's theorem.
def binom_mod_p(n, k, p):
    res = 1
    while n or k:
        a, b = n % p, k % p
        if b > a: return 0
        res = res * math.comb(a, b) % p
        n //= p; k //= p
    return res
ok = True
for p in PRIMES:
    for m in range(1, 200):
        for r in range(0, 12):
            h = p**r
            if h < m: continue
            val = ((-1)**h * binom_mod_p(m + h - 1, h, p)) % p
            if val != (-1) % p: ok = False
            if h <= 400 and (gbinom(-m, h) + 1) % p != 0: ok = False   # exact cross-check for small h
report("A4 C(-m,p^r) = -1 mod p for p^r >= m", ok)

# A5: v_p C(p^j, r) >= j - v_p(r), 1 <= r <= p^j (power-sum lemma)
ok = True
for p in PRIMES:
    for j in range(0, 6):
        for r in range(1, p**j + 1):
            if vp(math.comb(p**j, r), p) < j - vp(r, p): ok = False
report("A5 v_p C(p^j,r) >= j - v_p(r)", ok)

# A6: v_p C(e, j) >= v_p(e) - v_p(j), e >= j >= 1 (rows contribute zero)
ok = True
for p in PRIMES:
    for e in range(1, 400):
        for j in range(1, e + 1):
            c = math.comb(e, j)
            if c and vp(c, p) < vp(e, p) - vp(j, p): ok = False
report("A6 v_p C(e,j) >= v_p(e) - v_p(j)", ok)

# A7: product of distinct T^{[p^i]} in a free divided-power algebra over F_p is nonzero
ok = True
for p in PRIMES:
    for k in range(1, 6):
        for S in itertools.combinations(range(6), k):
            n = sum(p**i for i in S)
            mult = math.factorial(n)
            for i in S: mult //= math.factorial(p**i)
            if mult % p == 0: ok = False
report("A7 multinomial of distinct p-powers is a unit mod p", ok)

# A8: v_p((pn)!) >= n, so b^{pn} = (pn)! gamma_{pn}(b) = 0 over W_n
ok = all(vp(math.factorial(p*n), p) >= n for p in PRIMES for n in range(1, 60))
report("A8 v_p((pn)!) >= n", ok)

# B: power-sum lemma, explicit vanishing order in (Z/p^n)[a,d]/(d^L)
a, d = sp.symbols('a d')
ok = True; notes = []
for p in (2, 3):
    for n in (1, 2, 3):
        for L in (2, 3, 4, 5):
            bound = n + max(vp(r, p) for r in range(1, L))
            jfirst = None
            for j in range(0, bound + 3):
                P = sp.Poly(sp.expand((a + d)**(p**j) - a**(p**j)), d, a)
                nz = [c for (dd, aa), c in P.terms() if dd < L and c % p**n != 0]
                if not nz and jfirst is None: jfirst = j
                if j >= bound and nz: ok = False
            notes.append((p, n, L, jfirst, bound))
report("B  power-sum summands vanish from j = n + max v_p(r), r < L", ok, str(notes[:6]))

# C: the p = 2 primitive series modulo t^9
t = sp.symbols('t')
def U0(m, p, order):
    return sum(t**(m * p**j) for j in range(0, 20) if m * p**j < order)
report("C  p=2 primitives mod t^9", U0(1, 2, 9) == t + t**2 + t**4 + t**8 and U0(3, 2, 9) == t**3 + t**6)

# D: U_n(x^m,(x+t)^m) = f(x+t)-f(x) with f = sum_j x^{m p^j}; at x = 0 gives sum t^{m p^j}
x, u = sp.symbols('x u')
ok = True
for p, m, J in ((2, 1, 4), (3, 2, 3), (5, 1, 3)):
    f = sum(x**(m * p**j) for j in range(J))
    U = sum(sp.expand((x + t)**(m * p**j) - x**(m * p**j)) for j in range(J))
    ok = ok and sp.expand(U - (f.subs(x, x + t) - f)) == 0
    ok = ok and sp.expand(U.subs(x, 0) - sum(t**(m * p**j) for j in range(J))) == 0
report("D  power-sum cocycle is the coboundary of sum x^{m p^j}", ok)

# E: torus jet cocycle (alternative proof of the affine theorem), explicit truncations
M, ORD = 4, 9
am = {mm: sp.Symbol(f'a{mm}'.replace('-', 'm')) for mm in range(-M, M + 1)}
hm = {mm: am[mm] / mm for mm in am if mm != 0}
def trunc(expr, gens, deg):
    P = sp.Poly(sp.expand(expr), *gens)
    return sum(c * sp.prod([g**e for g, e in zip(gens, mon)]) for mon, c in P.terms() if sum(mon) <= deg)
def binser(m, var, n):      # (1+var)^m truncated at degree n
    return sum(gbinom(m, j) * var**j for j in range(n + 1))
def logser(var, n):         # log(1+var) truncated at degree n
    return sum(sp.Rational((-1)**(j - 1), j) * var**j for j in range(1, n + 1))
C = sum(hm[mm] * x**mm * (binser(mm, t, ORD - 1) - 1) for mm in hm) + am[0] * logser(t, ORD - 1)
lhs = trunc((1 + t) * sp.diff(C, t), [t], ORD - 2)
rhs = trunc(sum(am[mm] * x**mm * binser(mm, t, ORD - 2) for mm in am), [t], ORD - 2)
ok1 = sp.expand(lhs - rhs) == 0
ok2 = True
for j in range(1, ORD):
    cj = sp.expand(sp.expand(C).coeff(t, j))   # expand before extracting coefficients
    c0 = cj.coeff(x, 0)
    if sp.simplify(c0 - sp.Rational((-1)**(j - 1), j) * am[0]) != 0: ok2 = False
report("E  torus: (1+t) d_t C = a(x(1+t)); x^0 t^j coefficient = (-1)^{j-1} a_0/j", ok1 and ok2)

# E2: cocycle identity C(x,t+u+tu) = C(x,t) + C(x(1+t),u), total degree <= 5 in t,u
D2 = 5
s_ = t + u + t*u
def binser_s(m, n):
    return sum(gbinom(m, j) * s_**j for j in range(n + 1))
Cs = sum(hm[mm] * x**mm * (binser_s(mm, D2) - 1) for mm in hm) + am[0] * sum(sp.Rational((-1)**(k - 1), k) * s_**k for k in range(1, D2 + 1))
Ct = sum(hm[mm] * x**mm * (binser(mm, t, D2) - 1) for mm in hm) + am[0] * logser(t, D2)
Cxu = sum(hm[mm] * x**mm * binser(mm, t, D2) * (binser(mm, u, D2) - 1) for mm in hm) + am[0] * logser(u, D2)
e2 = trunc(Cs - Ct - Cxu, [t, u], D2)
report("E2 torus cocycle identity (total degree <= 5 in t, u)", sp.expand(e2) == 0)

# F: rational log class: u = c log(1+t/x) + f(x+t) - f(x), f = sum_{r!=0} a_{r-1}/r x^r; d_t u = a(x+t)
c = am[-1]
fr = {r: am[r - 1] / r for r in range(-M + 1, M + 2) if r != 0 and (r - 1) in am}
OF = 7
uu = c * sum(sp.Rational((-1)**(j - 1), j) * t**j / x**j for j in range(1, OF + 1)) \
     + sum(fr[r] * sum(gbinom(r, j) * x**(r - j) * t**j for j in range(1, OF + 1)) for r in fr)
lhsF = trunc(sp.diff(uu, t), [t], OF - 1)
rhsF = trunc(sum(am[k] * sum(gbinom(k, j) * x**(k - j) * t**j for j in range(OF)) for k in am), [t], OF - 1)
report("F  log class: d_t u(x,t) = a(x+t)", sp.expand(lhsF - rhsF) == 0)

# G: weak logarithm regrouping, t^N = p b
pp, N = 3, 3
b = sp.Symbol('b')
lhs = sum((-1)**(n + 1) * t**n / sp.Integer(n) for n in range(1, 25))
rhs = sum(t**r * sum((-1)**(N*q + r + 1) * sp.Integer(pp)**q / sp.Integer(N*q + r) * b**q for q in range(0, 8)) for r in range(1, N + 1))
diff = sp.expand(rhs.subs(b, t**N / pp) - lhs)
ok = all(sp.degree(term, t) >= 25 for term in sp.Add.make_args(diff)) if diff != 0 else True
report("G  regrouped logarithm equals log(1+t) (to t^24)", ok)

# H: radial integral (eq-wf-smooth-radial-integral) for the closed form dg + dx1/x1 + dx2/x2
x1, x2, t1, t2 = sp.symbols('x1 x2 t1 t2')
g = x1**3 * x2**2 + 5 * x1 * x2**4
h1, h2 = sp.diff(g, x1) + 1 / x1, sp.diff(g, x2) + 1 / x2
ORDH = 7
def Dnu(fun, n1, n2):
    return sp.diff(fun, x1, n1, x2, n2) / (math.factorial(n1) * math.factorial(n2))
I = 0
for n1 in range(ORDH):
    for n2 in range(ORDH - n1):
        k = n1 + n2
        I += Dnu(h1, n1, n2) / (k + 1) * t1**(n1 + 1) * t2**n2
        I += Dnu(h2, n1, n2) / (k + 1) * t1**n1 * t2**(n2 + 1)
target = sp.expand(g.subs({x1: x1 + t1, x2: x2 + t2}) - g) \
         + sum(sp.Rational((-1)**(j - 1), j) * (t1**j / x1**j + t2**j / x2**j) for j in range(1, ORDH + 1))
dd = trunc(I - target, [t1, t2], ORDH - 1)
okH = sp.simplify(dd) == 0
# and d I / d t_i = h_i(x + t) up to total degree ORDH-2
def shift(fun):
    # Taylor expansion of fun(x+t) up to total degree ORDH-1
    return sum(Dnu(fun, n1, n2) * t1**n1 * t2**n2 for n1 in range(ORDH) for n2 in range(ORDH - n1))
okH = okH and sp.simplify(trunc(sp.diff(I, t1) - shift(h1), [t1, t2], ORDH - 2)) == 0
okH = okH and sp.simplify(trunc(sp.diff(I, t2) - shift(h2), [t1, t2], ORDH - 2)) == 0
report("H  radial integral = Taylor primitive of a closed form; d_t I = tau_t(h) (to total order 6)", okH)

# I: Euler identity alpha_m = d(i_E alpha_m/(m+1)) for closed homogeneous forms (here alpha = dG, G hom. deg m+1)
y1, y2, y3 = sp.symbols('y1 y2 y3')
ok = True
for G in (y1**2*y2 - 3*y3**3, y1*y2*y3 + y2**3, y1**4 - y1*y2**2*y3):
    m = sp.Poly(G, y1, y2, y3).total_degree() - 1
    alpha = [sp.diff(G, v) for v in (y1, y2, y3)]
    iE = y1*alpha[0] + y2*alpha[1] + y3*alpha[2]
    prim = iE / (m + 1)
    ok = ok and all(sp.expand(sp.diff(prim, v) - alpha[i]) == 0 for i, v in enumerate((y1, y2, y3)))
report("I  Euler primitive of closed homogeneous forms", ok)

# J: curve-boundary primitive: j Delta_j b = Delta_{j-1} b' ; [t^{r-j}] Delta_j b = C(r,j) b_r ;
#    coefficient of t^{-j} in Delta_{j-1} a equals (-1)^{j-1} a_{-1}
ok = True
bs = {r: sp.Symbol(f'b{r}'.replace('-', 'm')) for r in range(-6, 7)}
def Delta(coeffs, j):
    out = {}
    for r, cr in coeffs.items():
        if cr == 0: continue
        out[r - j] = out.get(r - j, 0) + gbinom(r, j) * cr
    return out
bder = {r - 1: r * cr for r, cr in bs.items() if r != 0}
for j in range(1, 7):
    L1 = Delta(bs, j); L1 = {k: sp.expand(j * v) for k, v in L1.items()}
    R1 = Delta(bder, j - 1)
    keys = set(L1) | set(R1)
    ok = ok and all(sp.expand(L1.get(k, 0) - R1.get(k, 0)) == 0 for k in keys)
    for r in bs:
        ok = ok and sp.expand(Delta(bs, j).get(r - j, 0) - gbinom(r, j) * bs[r]) == 0
aa = {r: sp.Symbol(f'c{r}'.replace('-', 'm')) for r in range(-6, 7)}
for j in range(1, 7):
    ok = ok and sp.expand(Delta(aa, j - 1).get(-j, 0) - (-1)**(j - 1) * aa[-1]) == 0
report("J  curve-boundary Hasse identities", ok)

# K: recursion for the coefficients of u = sum q_ab t^a u^b.
# u has no constant term. Since q_01 is absent, the equation in order n
# uses only coefficients below n on the right. Track their full dependence
# on the q's and discard powers of t above order n before expanding.
qs = {(al, be): sp.Symbol(f'q{al}{be}') for (al, be) in [(1,0),(2,0),(3,0),(0,2),(1,1),(0,3),(1,2),(2,1),(2,2)]}
ORDK = 8

domain = sp.ZZ[list(qs.values())]
qpoly = {ab: domain.from_sympy(q) for ab, q in qs.items()}
coef = [domain.zero]
for n in range(1, ORDK + 1):
    val = domain.zero
    # Positive compositions of n-a give the indices in the b copies of u.
    for (a, b), q in qpoly.items():
        if b == 0:
            if a == n:
                val += q
        elif n - a >= b:
            for cuts in itertools.combinations(range(1, n-a), b-1):
                ends = (0,) + cuts + (n-a,)
                product = q
                for l, h in zip(ends, ends[1:]):
                    product *= coef[h-l]
                val += product
    coef.append(val)
degs = [max(sum(powers) for powers in poly) for poly in coef[1:]]
ok = all(deg == 2*n - 1 for n, deg in enumerate(degs, 1))
report("K  exact recursive Taylor coefficients through t^8", ok, f"degrees {degs}")


# L: the elliptic curve y^2 = x^3 - x over F_3
X, Y = sp.symbols('X Y')
disc = sp.discriminant(X**3 - X, X)       # = 4 ; Weierstrass Delta = 16 * disc
ok = (16 * disc == 64)
# Hasse invariant: coefficient of X^{p-1} in (X^3-X)^{(p-1)/2} at p = 3
ok = ok and sp.Poly((X**3 - X)**1, X).coeff_monomial(X**2) % 3 == 0
# point counts over F_3 and F_9 = F_3[i]/(i^2+1)
def count_F3():
    n = 1
    for xv in range(3):
        rhs = (xv**3 - xv) % 3
        n += sum(1 for yv in range(3) if (yv*yv - rhs) % 3 == 0)
    return n
def count_F9():
    els = [(a0, a1) for a0 in range(3) for a1 in range(3)]
    def mul(P, Q): return ((P[0]*Q[0] - P[1]*Q[1]) % 3, (P[0]*Q[1] + P[1]*Q[0]) % 3)
    def sub(P, Q): return ((P[0]-Q[0]) % 3, (P[1]-Q[1]) % 3)
    n = 1
    for xv in els:
        rhs = sub(mul(mul(xv, xv), xv), xv)
        n += sum(1 for yv in els if mul(yv, yv) == rhs)
    return n
n3, n9 = count_F3(), count_F9()
ok = ok and n3 == 4 and n9 == 16
# dx/y = (x/y)^3 dx - (1/y)^3 x dx modulo y^2 = x^3 - x
expr = (X/Y)**3 - X/Y**3 - 1/Y
ok = ok and sp.simplify(expr.subs(Y, sp.sqrt(X**3 - X))) == 0
# Cartier operator on x^n dx in characteristic 3 vanishes unless n = 2 mod 3
ok = ok and all(((n + 1) % 3 != 0) == (n % 3 != 2) for n in range(30))
report("L  elliptic curve: Delta = 64, supersingular at 3 (#E(F_3)=4, #E(F_9)=16), Cartier identity", ok, f"#E(F_3)={n3}, #E(F_9)={n9}")

# M: |k|-independence via Vandermonde (consecutive rows), here k = Q sample
ok = True
for avals in ((2, 3, 5), (sp.Rational(1, 2), 7, -1, 4)):
    for start in (0, 5):
        V = sp.Matrix([[av**(start + i) for av in avals] for i in range(len(avals))])
        ok = ok and V.det() != 0
report("M  scaled Vandermonde matrices are invertible", ok)

# N: (N+2e)-th power of the kernel of D_N -> O(U) is zero in the toy model k[s]/(s^e)[T]/(T^{N+1}(T-s))
ok = True
for NN in range(0, 5):
    for e in range(1, 5):
        Mpow = NN + 2*e
        for aexp in range(0, Mpow + 1):
            bexp = Mpow - aexp
            # reduce s^a T^b: T^b = s^{b-N-1} T^{N+1} for b >= N+1
            if bexp >= NN + 1:
                sa = aexp + bexp - NN - 1
            else:
                sa = aexp
            if sa < e: ok = False
report("N  monic quotient D_N: kernel^(N+2e) = 0 in the toy model", ok)

print("ALL PASS" if ok_all else "SOME CHECK FAILED")
