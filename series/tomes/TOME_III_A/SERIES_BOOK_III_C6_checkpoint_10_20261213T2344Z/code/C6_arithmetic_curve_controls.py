#!/usr/bin/env python3
"""Exact arithmetic and curve-coordinate controls, written in C6 from definitions.

These are rational-function and matrix identities, not finite evidence for
a profinite geometric comparison.  No inherited control program is imported.
Run with Python/SymPy; the JSON result is written to standard output.
"""

import json
import platform

import sympy as sp


checks = []


def check(name, residual):
    if isinstance(residual, sp.MatrixBase):
        value = residual.applyfunc(sp.simplify)
        ok = value == sp.zeros(*value.shape)
    else:
        value = sp.factor(sp.cancel(residual))
        ok = value == 0
    checks.append({"identity": name, "zero_residual": bool(ok)})
    if not ok:
        raise AssertionError((name, value))


X, Y, u, v, t, y, b, w, k = sp.symbols("X Y u v t y b w k")


def in_eisenstein_field(expr):
    numerator, denominator = sp.cancel(expr).as_numer_denom()
    numerator = sp.rem(numerator, w**2 + w + 1, w)
    denominator = sp.rem(denominator, w**2 + w + 1, w)
    if denominator == 0:
        raise ZeroDivisionError("zero in Q(w)")
    return sp.cancel(numerator / denominator)


# Eq. (1.2) with the positive-root Kummer exponent b=8*rho_2.
Ub = sp.Matrix([[1, b], [0, 1]])
Lb = sp.Matrix([[1, 0], [-b, 1]])
L = sp.Matrix([[1, 0], [-1, 1]])
F = Lb * Ub.inv()
check("(L^b U^-b)^-1 L (L^b U^-b) = U^b L U^-b",
      F.inv() * L * F - Ub * L * Ub.inv())

# Eq. (1.1) at lambda=1 gives (a+b, 2b-a) for f_ab.
abelian_map = sp.Matrix([[1, 1], [-1, 2]])
check("abelianization linear system has determinant 3",
      abelian_map.det() - 3)

# E_mor : Y^2=X^4-X -> E_1 : v^2=u^3+1.
phi_u = -1 / X
phi_v = Y / X**2
check("Mordell coordinate map respects the Weierstrass equation",
      (phi_v**2 - phi_u**3 - 1).subs(Y**2, X**4 - X))
inverse_X = -1 / u
inverse_Y = v / u**2
check("Mordell map followed by inverse, X coordinate",
      inverse_X.subs({u: phi_u, v: phi_v}, simultaneous=True) - X)
check("Mordell map followed by inverse, Y coordinate",
      inverse_Y.subs({u: phi_u, v: phi_v}, simultaneous=True) - Y)
check("Mordell inverse followed by map, u coordinate",
      phi_u.subs({X: inverse_X, Y: inverse_Y}, simultaneous=True) - u)
check("Mordell inverse followed by map, v coordinate",
      phi_v.subs({X: inverse_X, Y: inverse_Y}, simultaneous=True) - v)

# C : y^3=t(t-1), k^3=2 -> E_1 by u=k^2 y, v=2t-1.
cubic_ideal = sp.groebner([k**3 - 2, y**3 - t * (t - 1)], k, y, t)
check("cubic cover coordinate map respects the Weierstrass equation",
      cubic_ideal.reduce((2*t - 1)**2 - (k**2*y)**3 - 1)[1])
check("cubic cover inverse, t coordinate", ((2*t - 1) + 1)/2 - t)
check("cubic cover inverse, y coordinate", (k**2*y)/k**2 - y)
check("inverse cubic equation after k^6=4 and v^2=u^3+1",
      (u**3 / 4 - (v**2 - 1)/4).subs(v**2, u**3 + 1))

# The positive sextic deck has zeta_6=1+w=-w^2, w^3=1.
zeta6 = 1 + w
check("positive sextic deck on u becomes w^2*u",
      in_eisenstein_field(phi_u.subs(X, w*X) - w**2*phi_u))
check("positive sextic deck on v becomes -v",
      in_eisenstein_field(
          phi_v.subs({X: w*X, Y: zeta6*Y}, simultaneous=True) + phi_v))
check("squared sextic deck has positive cubic u coordinate",
      in_eisenstein_field(w**4 - w))
check("positive cubic deck is preserved by the cubic map",
      k**2*(w*y) - w*(k**2*y))

# All three Kummer classes: sigma(k)=w^j k, hence sigma(I)=rho_C^(2j) I.
R = sp.Matrix([[0, -1], [1, -1]])
J = -R
for j in range(3):
    check(f"cubic coordinate Kummer defect, exponent {j}",
          (w**j*k)**2*y - w**(2*j)*(k**2*y))
    check(f"(J^2)^(2j)=R^j for Kummer exponent {j}",
          (J**2)**(2*j) - R**j)

a0, a1 = sp.symbols("a0 a1")
check("substitution of R^2 conjugates a0+a1*omega",
      a0*sp.eye(2) + a1*R**2 - ((a0-a1)*sp.eye(2) - a1*R))

# The optional Legendre-fibre algebra in the monograph.
p = 1 + w
delta = 1 + 2*w
shifted_X = X + (1 + p)/3
check("equianharmonic Legendre translation has constant delta/9",
      in_eisenstein_field(
          shifted_X*(shifted_X-1)*(shifted_X-p) - X**3 - delta/9))
check("d=1/delta satisfies d^3=delta/9",
      in_eisenstein_field(1/delta**3 - delta/9))

print(json.dumps({
    "scope": "Exact rational-function and matrix identities only; no profinite inference.",
    "python": platform.python_version(),
    "sympy": sp.__version__,
    "total": len(checks),
    "passed": sum(item["zero_residual"] for item in checks),
    "checks": checks,
}, indent=2))
