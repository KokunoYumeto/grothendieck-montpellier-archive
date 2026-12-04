#!/usr/bin/env python3
"""Exact independent checks of the elliptic chapter's displayed calculations."""
from pathlib import Path
from collections import Counter
import sympy as S

P = Path(__file__).resolve().parents[1]
x, y, u, r, s, t = S.symbols("x y u r s t")
a1, a2, a3, a4, a6 = S.symbols("a1 a2 a3 a4 a6")
a = (a1, a2, a3, a4, a6)
ap = (
    (a1 + 2*s)/u,
    (a2 - s*a1 + 3*r - s*s)/u**2,
    (a3 + r*a1 + 2*t)/u**3,
    (a4 - s*a3 + 2*a2*r - (t+r*s)*a1 + 3*r*r - 2*s*t)/u**4,
    (a6 + r*a4 + r*r*a2 + r**3 - t*a3 - t*t - r*t*a1)/u**6,
)

def invariants(a):
    a1, a2, a3, a4, a6 = a
    b2 = a1*a1 + 4*a2
    b4 = a1*a3 + 2*a4
    b6 = a3*a3 + 4*a6
    b8 = a1*a1*a6 + 4*a2*a6 - a1*a3*a4 + a2*a3*a3 - a4*a4
    c4 = b2*b2 - 24*b4
    c6 = -b2**3 + 36*b2*b4 - 216*b6
    delta = -b2*b2*b8 - 8*b4**3 - 27*b6*b6 + 9*b2*b4*b6
    d6 = b2*b4 - 18*b6
    d8 = b2*b2*b4 - 48*b4*b4 + 18*b2*b6
    return b2, b4, b6, b8, c4, c6, delta, d6, d8

v, vp = invariants(a), invariants(ap)
b2, b4, b6, b8, c4, c6, delta, d6, d8 = v
expected = (b2+12*r, b4+r*b2+6*r*r,
            b6+2*r*b4+r*r*b2+4*r**3,
            b8+3*r*b6+3*r*r*b4+r**3*b2+3*r**4,
            c4, c6, delta, d6+c4*r, d8-c6*r)
checks = {f"weight-{wt}-index-{i}": S.expand(u**wt*vp[i]-expected[i]) == 0
          for i, wt in enumerate((2, 4, 6, 8, 4, 6, 12, 6, 8))}
def equation(X, Y, A):
    return Y*Y+A[0]*X*Y+A[2]*Y-X**3-A[1]*X*X-A[3]*X-A[4]
checks["coordinate-substitution"] = S.expand(
    equation(u*u*x+r, u**3*y+s*u*u*x+t, a)-u**6*equation(x, y, ap)) == 0
checks["1728-identity"] = S.expand(c4**3-c6*c6-1728*delta) == 0
checks["d6-identity"] = S.expand(12*d6-c6-b2*c4) == 0
checks["d8-identity"] = S.expand(-12*d8-c4*c4-b2*c6) == 0

# F16 = F2[theta]/(theta^4+theta+1), binary coefficient representation.
def mul(a, b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & 16:
            a ^= 19
    return out
def power(a, n):
    out = 1
    while n:
        if n & 1:
            out = mul(out, a)
        a = mul(a, a)
        n >>= 1
    return out
def compose(g, h):
    """g after h for maps (u^2*x+s^2, u^3*y+s*u^2*x+t)."""
    up, sp, tp = g
    u, s, t = h
    return (mul(up, u), mul(up, s)^sp,
            mul(power(up, 3), t)^tp^mul(mul(power(up, 2), power(s, 2)), sp))
identity = (1, 0, 0)
def order(g):
    h = identity
    for n in range(1, 25):
        h = compose(g, h)
        if h == identity:
            return n
    raise AssertionError(g)
def on_curve(X, Y, linear):
    return power(Y, 2)^Y^power(X, 3)^mul(linear, X) == 0
counts = {}
for linear in (0, 1):
    triples = {
        (u, s, t) for u in range(1, 16) for s in range(16) for t in range(16)
        if power(u, 3) == 1
        and power(s, 4)^s^mul(linear, u^1) == 0
        and power(t, 2)^t^power(s, 6)^mul(linear, power(s, 2)) == 0
    }
    assert len(triples) == 24
    assert all(compose(g, h) in triples for g in triples for h in triples)
    points = [(X, Y) for X in range(16) for Y in range(16)
              if on_curve(X, Y, linear)]
    for u, s, t in triples:
        for X, Y in points:
            Xp = mul(power(u, 2), X)^power(s, 2)
            Yp = mul(power(u, 3), Y)^mul(mul(s, power(u, 2)), X)^t
            assert on_curve(Xp, Yp, linear)
    counts[linear] = (len(points)+1, dict(sorted(Counter(map(order, triples)).items())))
theta = 2
omega = power(theta, 5)
s0 = power(theta, 3)
psi, chi = (omega, s0, s0), (omega, s0, s0^1)
x0 = mul(power(s0, 2), power(omega, 2))
c = power(x0, 3)^x0
trace_c = c^power(c, 2)^power(c, 4)^power(c, 8)
checks["sextic-order-six"] = order(psi) == 6
checks["sextic-order-three"] = order(chi) == 3
checks["sextic-x0"] = x0 == theta
checks["sextic-c"] = c == theta^power(theta, 3)
checks["sextic-trace-obstruction"] = trace_c == 1
checks["translated-quadratic-coefficient"] = x0^mul(power(omega, 2), power(s0, 2)) == 0
checks["translated-linear-coefficient"] = power(x0, 2)^1^mul(omega, s0) == 0

lines = ["Exact elliptic checks, 4 December 2026"]
lines += [f"{k}: {v}" for k, v in checks.items()]
lines += [f"F16 curve y^2+y=x^3+{a}x: points including infinity={n}; orders={orders}"
          for a, (n, orders) in counts.items()]
lines += [f"theta={theta}, omega={omega}, s={s0}, x0={x0}, c={c}, Tr(c)={trace_c}"]
for p, coeff in [(3, (0, 0, 0, 1, 1)), (2, (2, 0, 1, 0, 0))]:
    iv = invariants(coeff)
    j = S.Rational(iv[4]**3, iv[6])
    num, den = map(int, S.fraction(j))
    val = 0
    while num % p == 0:
        val += 1
        num //= p
    while den % p == 0:
        val -= 1
        den //= p
    lines.append(f"Mixed characteristic p={p}: c4={iv[4]}, Delta={iv[6]}, j={j}, v_p(j)={val}")
assert all(checks.values())
out = "\n".join(lines)+"\n"
(P/"audit/ELLIPTIC_POLYNOMIAL_CHECK.txt").write_text(out)
print(out)
