#!/usr/bin/env python3
"""Exact controls written from the elliptic group law for the C6 field check.

These are algebraic identity and finite-ring controls, not a proof of radical
independence over Q^ab.  The accompanying mathematical note proves that step.
No inherited control program or target proof is imported or executed.
"""

import itertools
import json
import platform
from pathlib import Path

import sympy as sp


checks = []


def zero(name, expression):
    residual = sp.factor(sp.cancel(sp.expand(expression)))
    if residual != 0:
        residual = sp.simplify(residual)
    assert residual == 0, (name, residual)
    checks.append({"name": name, "passed": True, "exact_residual": "0"})


def exact(name, obtained, expected):
    assert obtained == expected, (name, obtained, expected)
    checks.append({"name": name, "passed": True, "value": obtained})


# Universal halving: the three roots are a-r_i^2; no curve coefficients or
# torsion formulas are supplied to this calculation.
a, r1, r2, r3, x = sp.symbols("a r1 r2 r3 x")
roots = [a - r**2 for r in (r1, r2, r3)]
cubic = sp.prod(x - e for e in roots)
s1 = r1 + r2 + r3
s2 = r1*r2 + r1*r3 + r2*r3
p = r1*r2*r3
u, w = a + s2, p - s1*s2
zero("universal_half_lies_on_curve", w**2 - cubic.subs(x, u))
zero("universal_half_tangent_slope", sp.diff(cubic, x).subs(x, u) + 2*w*s1)
tangent = -s1*(x-u) + w
zero("universal_tangent_intersection_factorization",
     tangent**2 - cubic + (x-u)**2*(x-a))
zero("tangent_meets_negative_double", tangent.subs(x, a) - p)
for j, (e, r) in enumerate(zip(roots, (r1, r2, r3)), start=1):
    zero(f"inverse_half_recovers_root_{j}", s1 - w/(e-u) - r)

# Translation by the first nonzero 2-torsion point, from the secant law on
# a general monic cubic.  The x^2 coefficient is -sum(roots).
secant = w/(u-roots[0])
translated_x = secant**2 + sum(roots) - u - roots[0]
translated_y = secant*(roots[0]-translated_x)
flip23 = {r2: -r2, r3: -r3}
zero("two_torsion_translation_x", translated_x-u.subs(flip23, simultaneous=True))
zero("two_torsion_translation_y", translated_y-w.subs(flip23, simultaneous=True))
flipall = {r1: -r1, r2: -r2, r3: -r3}
zero("all_root_signs_give_negation_x", u.subs(flipall, simultaneous=True)-u)
zero("all_root_signs_give_negation_y", w.subs(flipall, simultaneous=True)+w)

# Converse product calculation, using only the tangent and doubling equations
# on y^2=x^3+1.  Clearing denominators is legitimate for an order-eight point.
uu, ww, mm = sp.symbols("u w m")
aa = mm**2 - 2*uu
bb = mm*(uu-aa) - ww
relations = sp.groebner([ww**2-uu**3-1, 2*ww*mm-3*uu**2], mm, ww, uu)
product_numerator = (ww-mm*uu)**3-mm**3 + bb*ww**2
zero("converse_root_product_is_negative_y",
     relations.reduce(sp.expand(product_numerator))[1])

# The explicit four-division point and the exact phase of its three square
# roots.  The phase exp(5*pi*i/12) is zeta_48^10.
s = sp.sqrt(3)
d = (sp.sqrt(6)+sp.sqrt(2))/2
alpha = sp.root(3, 4)
v = sp.sqrt(d)
omega = (-1+sp.I*s)/2
phase2 = sp.cos(5*sp.pi/12) + sp.I*sp.sin(5*sp.pi/12)
aa = s-1
bb = s*alpha/d
mp = alpha/d
zero("d_square", d**2-(2+s))
zero("d_inverse", 1/d-(sp.sqrt(6)-sp.sqrt(2))/2)
zero("positive_radical_squares", alpha**2-s)
zero("v_square", v**2-d)
zero("phase_square_identity", phase2-(1/d+sp.I*d)/2)
zero("P_on_E3", bb**2-aa**3-1)
zero("P_tangent_slope", 2*bb*mp-3*aa**2)
zero("double_P_x", mp**2-2*aa+1)
zero("double_P_y", mp*(aa+1)-bb)
zero("r1_square", alpha**2-(aa+1))
zero("r2_square", s/d*phase2-(aa+omega))
zero("r3_square", s/d*sp.conjugate(phase2)-(aa+omega**2))
zero("half_root_product", -alpha*s/d+bb)
zero("alpha_recovery", bb*d/s-alpha)

# Every real element of Q^ab has only real conjugates.  These exact negative
# images are the three obstructions used in the written independence proof.
for name, image in [
    ("alpha_squared_has_negative_conjugate", -s),
    ("v_squared_has_negative_conjugate", -d),
    ("alpha_v_squared_has_negative_conjugate", -s*d),
]:
    exact(name, image.is_negative, True)

# The origin-preserving rational Mordell isomorphism used in the accepted
# arithmetic comparison.  The point at the origin is checked in the note by
# its local orders, not by substitution in a rational expression with poles.
xx, yy = sp.symbols("X Y")
forward_residual = (yy/xx**2)**2-(-1/xx)**3-1
zero("Mordell_to_E3_equation",
     sp.together(forward_residual).subs(yy**2, xx**4-xx))
inverse_residual = (yy/xx**2)**2-(-1/xx)**4+(-1/xx)
zero("E3_to_Mordell_equation",
     sp.together(inverse_residual).subs(yy**2, xx**3+1))

# Supplementary finite CM check.  The written proof identifies the scalar
# actions directly on a torsion basis, without deriving a field degree from
# this finite enumeration.
def mmul(A, B, n=8):
    return tuple(sum(A[2*i+k]*B[2*k+j] for k in range(2)) % n
                 for i in range(2) for j in range(2))


J = (0, 7, 1, 7)
centralizers = []
for A in itertools.product(range(8), repeat=4):
    if tuple(t % 2 for t in A) != (1, 0, 0, 1):
        continue
    if (A[0]*A[3]-A[1]*A[2]) % 8 != 1:
        continue
    if mmul(A, J) == mmul(J, A):
        centralizers.append(A)
expected = [(t, 0, 0, t) for t in (1, 3, 5, 7)]
exact("mod8_CM_centralizers_congruent_identity_mod2", centralizers, expected)

# From the two already checked point actions: alpha-sign is [-1], v-sign is
# [5].  The four field automorphisms therefore give this table.
action_table = []
v_bit = {}
for flip_alpha, flip_v in itertools.product((0, 1), repeat=2):
    scalar = ((-1)**flip_alpha * 5**flip_v) % 8
    v_bit[scalar] = flip_v
    action_table.append({"scalar_mod8": scalar, "alpha_sign": (-1)**flip_alpha,
                         "v_sign": (-1)**flip_v})
action_table.sort(key=lambda t: t["scalar_mod8"])
exact("scalar_minus_one_fixes_v", v_bit[7], 0)
exact("scalar_five_negates_v", v_bit[5], 1)
for scalar in (1, 3, 5, 7):
    exact(f"quadratic_v_character_at_{scalar}", ((scalar**2-1)//8) % 2,
          v_bit[scalar])
for twist, tau in itertools.product((0, 1), repeat=2):
    scalar = ((-1)**twist * (1+4*tau)) % 8
    exact(f"arithmetic_sign_twist_{twist}_tau_{tau}", v_bit[scalar], tau)

# Deliberately wrong formulas must fail.  These are not assertions about GT.
wrong_w = p+s1*s2
wrong_residual = sp.factor(wrong_w**2-cubic.subs(x, u))
negative_value = wrong_residual.subs({a: 2, r1: 1, r2: 2, r3: 3})
assert negative_value != 0
checks.append({"name": "negative_wrong_plus_sign_in_half_y", "passed": True,
               "expected_failure": True, "nonzero_residual": str(negative_value),
               "input": {"a": 2, "r1": 1, "r2": 2, "r3": 3}})
wrong_character_failures = [t for t in (1, 3, 5, 7)
                            if ((t-1)//2) % 2 != v_bit[t]]
exact("negative_wrong_linear_character_is_rejected", wrong_character_failures,
      [5, 7])

output = {
    "scope": "Exact symbolic identities and finite ring checks, not a proof by sampling",
    "python": platform.python_version(),
    "sympy": sp.__version__,
    "checks_passed": len(checks),
    "action_table": action_table,
    "checks": checks,
    "uncomputed_mathematical_steps": [
        "Radical independence over Q^ab via the real-conjugate argument",
        "Torsion basis exhaustion in characteristic zero",
        "Accepted canonical arithmetic frame comparison",
    ],
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(output, indent=2)+"\n", encoding="utf-8")
print(json.dumps({"checks_passed": len(checks), "output": str(destination)}, indent=2))
