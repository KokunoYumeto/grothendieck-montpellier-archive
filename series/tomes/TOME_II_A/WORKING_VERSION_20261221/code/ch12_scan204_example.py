# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 12: the curve y^2+(x^3+x^2+x)y=1 over F_2: smoothness, point counts over F_2..F_16, P(X) by Newton's identities, P(1), the 2-adic Newton polygon of P(1+Y), the Cartier matrix and its fixed space.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch12_scan204_example.py    Needs: none (Python 3)
"""Cote 93, scan 204, the curve X: y^2 + (x^3+x^2+x) y = 1 over F_2 (Claude Opus 5.5 at effort max, 21 Dec 2026).
Checks every number printed in the example of Chapter 12 (section "Fixed forms over a finite field"):
smoothness, point counts over F_{2^m} (m = 1..4), P(X) from the counts by Newton's identities, P(1),
the Newton polygon of P(1+Y) at 2, and the Cartier operator on the basis dx/h, x dx/h with its fixed space."""
from fractions import Fraction
MOD = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011}            # irreducible polynomials defining F_{2^m}

def mul(a, b, m):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> m: a ^= MOD[m]
    return r

def h(x, m):
    x2 = mul(x, x, m); return mul(x2, x, m) ^ x2 ^ x

def hprime(x, m):                                               # h' = 3x^2 + 2x + 1 = x^2 + 1 in characteristic 2
    return mul(x, x, m) ^ 1

# smoothness: a singular affine point needs h(x) = 0, h'(x) y = 0, y^2 + h y = 1
for m in (1, 2, 3, 4):
    for x in range(2 ** m):
        for y in range(2 ** m):
            if mul(y, y, m) ^ mul(h(x, m), y, m) == 1 and h(x, m) == 0 and mul(hprime(x, m), y, m) == 0:
                raise SystemExit("singular point over F_%d" % 2 ** m)
print("affine part smooth over F_2, ..., F_16; at infinity v^2 + (1+u+u^2) v = u^6 has dF/dv = 1 at u = 0")

def count(m):
    q = 2 ** m
    n = 2                                                        # u = 0: v^2 + v = 0, two rational points at infinity
    for x in range(q):
        n += sum(1 for y in range(q) if mul(y, y, m) ^ mul(h(x, m), y, m) == 1)
    return n

N = {m: count(m) for m in (1, 2, 3, 4)}
print("N_m =", N)
p = {m: 2 ** m + 1 - N[m] for m in N}                            # power sums of the Frobenius eigenvalues
s = {0: 1}
for k in (1, 2, 3, 4):                                           # Newton's identities
    s[k] = Fraction(sum((-1) ** (i - 1) * s[k - i] * p[i] for i in range(1, k + 1)), k)
coeffs = [s[0], -s[1], s[2], -s[3], s[4]]                        # P(X) = X^4 - s1 X^3 + s2 X^2 - s3 X + s4
print("P(X) coefficients (X^4 ... X^0):", [str(c) for c in coeffs])
assert coeffs == [1, 0, 1, 0, 4]
print("P(1) = #J(F_2) =", sum(coeffs))

# P(1+Y): expand
from math import comb
shift = [0] * 5
for i, c in enumerate(coeffs):                                   # c * (1+Y)^(4-i)
    d = 4 - i
    for j in range(d + 1):
        shift[j] += c * comb(d, j)
print("P(1+Y) coefficients Y^0..Y^4:", [str(c) for c in shift])

def v2(n):
    n = int(n); k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k

pts = [(j, v2(c)) for j, c in enumerate(shift) if c != 0]
hull = [pts[0]]                                                  # lower convex hull from left
for pt in pts[1:]:
    while len(hull) >= 2:
        (x1, y1), (x2, y2) = hull[-2], hull[-1]
        if (y2 - y1) * (pt[0] - x1) >= (pt[1] - y1) * (x2 - x1): hull.pop()
        else: break
    hull.append(pt)
slopes = []
for (x1, y1), (x2, y2) in zip(hull, hull[1:]):
    slopes += [Fraction(y1 - y2, x2 - x1)] * (x2 - x1)           # valuations of the roots, -slope
print("2-adic valuations of the roots of P(1+Y), i.e. of alpha - 1:", [str(t) for t in slopes])

hc = [0, 1, 1, 1]                                                # h = x + x^2 + x^3
for i in (0, 1):
    xh = [0] * i + hc
    odd = [xh[j] for j in range(1, len(xh), 2)]                  # x^i h = A^2 + x B^2 with B_m = coefficient of x^(2m+1)
    print("C(x^%d dx/h) =" % i, " + ".join("x^%d dx/h" % m for m, c in enumerate(odd) if c) or "0")
# fixed space of the F_2-linear map C on the basis (dx/h, x dx/h): columns C e0 = e0 + e1, C e1 = e1
M = [[1, 0], [1, 1]]
fixed = [(a, b) for a in (0, 1) for b in (0, 1) if ((M[0][0] * a + M[0][1] * b) % 2, (M[1][0] * a + M[1][1] * b) % 2) == (a, b)]
print("fixed vectors (coefficients of dx/h, x dx/h):", fixed)
