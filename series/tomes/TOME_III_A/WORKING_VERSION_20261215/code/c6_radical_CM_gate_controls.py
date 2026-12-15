"""Exact controls for the separately derived radical--CM coordinate map.

No inherited proof program is executed.  The finite affine examples test
the group law and deliberate wrong formulas; they are not GT examples.
The eighth-division scalar table is an accepted theorem, not re-proved here.
"""

import json
import platform
from pathlib import Path

import sympy as sp


checks = []


def record(name, passed, **details):
    assert passed, (name, details)
    checks.append({"name": name, "passed": True, **details})


c, v, r = sp.symbols("c v r")
ideal = sp.groebner(
    [3 * c**2 - 2, v**4 - 2 - r**4, r**8 - 3],
    c, v, r, domain=sp.QQ,
)


def zero(name, expression):
    numerator, denominator = sp.fraction(sp.cancel(expression))
    remainder = ideal.reduce(sp.expand(numerator))[1]
    record(name, remainder == 0, reduced_numerator=str(remainder),
           cleared_denominator=str(denominator))


# r=3^(1/8), v=(2+sqrt(3))^(1/4), c=sqrt(2/3), all positive.
x = v**2 / r**2
y = c * v * r
zero("explicit_Gaussian_point_on_curve", y**2 - x**3 + x)
zero("Gaussian_three_division_polynomial", 3*x**4 - 6*x**2 - 1)
slope = (3*x**2 - 1)/(2*y)
double_x = slope**2 - 2*x
double_y = slope*(x-double_x)-y
zero("doubling_first_coordinate", double_x-x)
zero("doubling_ordinate_is_negative", double_y+y)
zero("Gaussian_ordinate_fourth_power", y**4-sp.Rational(4, 9)*r**4*(2+r**4))
zero("quartic_recovered_from_first_coordinate", (v**2/x)**2-r**4)


# Finite root-action coordinates: Gal(I/k)'s q=3 coordinate is rho_3/2.
modulus = 24
units = [u for u in range(modulus) if sp.gcd(u, modulus) == 1]


def affine_mul(a, b):
    return (a[0]*b[0] % modulus, (a[1]+a[0]*b[1]) % modulus)


def affine_inverse(a):
    u_inverse = pow(a[0], -1, modulus)
    return u_inverse, (-u_inverse*a[1]) % modulus


def coordinate(a, b):
    defect = affine_mul(a, affine_inverse(b))
    assert defect[0] == 1 and defect[1] % 2 == 0
    return (defect[1]//2) % 12


def sqrt_three_parity(u):
    return 0 if u % 12 in (1, 11) else 1


count = 0
for u in units:
    for z in units:
        for d1 in range(12):
            for d2 in range(12):
                # The two maps have the same cyclotomic and quadratic data.
                s1, s2 = sqrt_three_parity(u), sqrt_three_parity(z)
                a1, b1 = (u, (s1+2*d1) % 24), (u, s1)
                a2, b2 = (z, (s2+2*d2) % 24), (z, s2)
                assert coordinate(a1, b1) == d1
                assert coordinate(a2, b2) == d2
                assert coordinate(affine_mul(a1, a2), affine_mul(b1, b2)) == (d1+u*d2) % 12
                count += 1
record("actual_coordinate_affine_crossed_law", True, finite_cases=count)

for d in range(12):
    # On a positive 24th root the exponent is d modulo 12. Cubing
    # gives the eighth root; taking the sixth power gives the fourth.
    assert (3*d) % 12 == 3*(d % 4)
    assert (6*d) % 12 == 6*(d % 2)
record("eighth_and_quartic_root_projection", True, coordinate_cases=12)

scalar_rows = []
for kappa in (-1, 1):
    for tau in (0, 1):
        scalar = (kappa*(1+4*tau)) % 8
        v_bit = ((scalar*scalar-1)//8) % 2
        assert v_bit == tau
        scalar_rows.append({"kappa": kappa, "tau": tau, "scalar": scalar,
                            "v_bit_from_accepted_table": v_bit})
record("retained_NTY_scalar_sign_cancels_on_v", True, rows=scalar_rows)

root_rows = []
for w in (0, 1):
    for tau in (0, 1):
        y_multiplier = (-1)**w
        v_multiplier = (-1)**tau
        root_multiplier = y_multiplier // v_multiplier
        character = (w+tau) % 2
        coordinate_mod4 = 2*character
        assert sp.I**coordinate_mod4 == root_multiplier
        root_rows.append({"w": w, "tau": tau, "root_multiplier": root_multiplier,
                          "d3_mod4": coordinate_mod4})
record("Gaussian_ordinate_divided_by_cubic_radical", True, rows=root_rows)

record("negative_missing_factor_two_is_rejected", sp.I != -1,
       expected_failure=True, wrong_eighth_root_multiplier="i",
       correct_eighth_root_multiplier="-1", character=1)
record("negative_ordinary_homomorphism_law_is_rejected", (5*1) % 12 != 1,
       expected_failure=True, multiplier=5, second_defect=1,
       crossed_value=5, wrong_untwisted_value=1,
       scope="Finite affine model only; not a claimed GT counterexample")

result = {
    "python": platform.python_version(),
    "sympy": sp.__version__,
    "checks_passed": len(checks),
    "checks": checks,
    "scope": "Exact curve identities, root-coordinate arithmetic and finite crossed-law controls. No CM-field theorem, GT vanishing or infinite saturation is inferred from these tests.",
}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps({"checks_passed": len(checks), "finite_crossed_law_cases": count,
                  "output": str(output)}, indent=2))
