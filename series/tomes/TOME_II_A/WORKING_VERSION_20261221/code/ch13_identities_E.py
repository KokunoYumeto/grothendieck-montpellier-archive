# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 13: the explicit identities of Chapter 13 (part E).
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch13_identities_E.py    Needs: sympy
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

x, t = sp.symbols('x t')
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


print("done")
