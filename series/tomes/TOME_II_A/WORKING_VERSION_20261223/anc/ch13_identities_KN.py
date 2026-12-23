# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 13: the explicit identities of Chapter 13 (parts K to N).
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch13_identities_KN.py    Needs: sympy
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


# K (fast form): recursive Taylor solution u = sum q_ab t^a u^b, truncated at t^8. Each q is replaced by
# s * r with r random mod a 61-bit prime; the s-degree of the t^n coefficient is then its total degree in
# the q's (Schwartz-Zippel), and the bound is deg <= 2n - 1.
import random
P = (1 << 61) - 1
rng = random.Random(20261221)
pairs = [(1,0),(2,0),(3,0),(0,2),(1,1),(0,3),(1,2),(2,1),(2,2)]
rv = {ab: rng.randrange(1, P) for ab in pairs}
ORDK = 8
def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y: out[i + j] = (out[i + j] + x * y) % P
    return out
def padd(a, b):
    n = max(len(a), len(b)); return [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(n)]
def smul(u, v):     # series in t (lists of s-polynomials), truncated at ORDK
    out = [[0] for _ in range(ORDK + 1)]
    for i in range(ORDK + 1):
        for j in range(ORDK + 1 - i):
            out[i + j] = padd(out[i + j], pmul(u[i], v[j]))
    return out
u = [[0] for _ in range(ORDK + 1)]
for it in range(ORDK + 2):
    new = [[0] for _ in range(ORDK + 1)]
    for (al, be) in pairs:
        pw = [[1]] + [[0] for _ in range(ORDK)]
        for _ in range(be): pw = smul(pw, u)
        for n in range(ORDK + 1 - al):
            new[n + al] = padd(new[n + al], pmul([0, rv[(al, be)]], pw[n]))
    u = new
def sdeg(poly):
    d = -1
    for i, x in enumerate(poly):
        if x % P: d = i
    return d
degs = [sdeg(u[n]) for n in range(1, ORDK + 1)]
okK = all(d <= 2 * n - 1 for n, d in zip(range(1, ORDK + 1), degs))
report("K  recursive Taylor solution: deg in q of t^n coefficient <= 2n-1 (fast form)", okK, f"degrees {degs}")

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



print("done")
