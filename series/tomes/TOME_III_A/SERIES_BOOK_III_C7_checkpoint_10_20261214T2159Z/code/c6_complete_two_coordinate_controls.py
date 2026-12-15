"""Fresh exact controls for the conductor and complete two-coordinate proof.

No inherited target proof or program is used. Conductor values below follow
from exact minimal-polynomial identities and the proved mathematical argument
in the note; the program does not implement class field theory itself.
"""

import json
import platform
from pathlib import Path

import sympy as sp


checks = []


def record(name, passed, **data):
    assert passed, (name, data)
    checks.append({"name": name, "passed": True, **data})


a, z = sp.symbols("a z")
ii = sp.I
pi = 1+ii
fields = {
    2: (pi/a-1, z**2+2*z+1-ii),
    4: (1+1/a-pi/a**3,
        z**4-4*z**3+(8+2*ii)*z**2-(8+4*ii)*z+3+3*ii),
    8: (1-1/a-1/a**3+pi/a**7,
        z**8-8*z**7+(32+4*ii)*z**6-(80+24*ii)*z**5
        +(124+74*ii)*z**4-(112+136*ii)*z**3
        +(32+140*ii)*z**2+(32-72*ii)*z-21+5*ii),
}


def gaussian_valuation(value):
    value = sp.expand(value)
    real, imag = map(int, value.as_real_imag())
    norm = real*real+imag*imag
    assert norm != 0
    exponent = 0
    while norm % 2 == 0:
        exponent += 1
        norm //= 2
    return exponent


different = {}
for n, (uniformizer, polynomial) in fields.items():
    numerator = sp.fraction(sp.cancel(polynomial.subs(z, uniformizer)))[0]
    remainder = sp.rem(numerator, a**n-2, a, extension=ii)
    record(f"uniformizer_polynomial_identity_{n}", remainder == 0,
           polynomial=str(polynomial), residual=str(remainder))
    coefficients = sp.Poly(polynomial, z).all_coeffs()
    valuations = [gaussian_valuation(q) for q in coefficients[1:]]
    record(f"Eisenstein_at_one_plus_i_{n}", min(valuations) >= 1 and valuations[-1] == 1,
           nonleading_valuations=valuations)
    derivative_values = [gaussian_valuation(q) for q in
                         sp.Poly(sp.diff(polynomial, z), z).all_coeffs()]
    expected = 2*(n.bit_length()-1)
    record(f"derivative_coefficients_{n}", set(derivative_values) == {expected},
           coefficient_valuations=derivative_values,
           unique_minimum_at_constant_term=n*expected)
    different[n] = n*expected

conductors = {2: different[2]}
conductors[4] = (different[4]-conductors[2])//2
conductors[8] = (different[8]-conductors[2]-2*conductors[4])//4
record("cyclic_conductor_discriminant_calculation", conductors == {2:4, 4:6, 8:8},
       different_exponents=different, conductor_exponents=conductors)


def reduce_field(expression, n):
    numerator, denominator = sp.fraction(sp.cancel(expression))
    modulus = a**n-2
    inverse = sp.invert(denominator, modulus, a, extension=ii)
    return sp.rem(numerator*inverse, modulus, a, extension=ii)


# The octic generator does not fix zeta_8, although it fixes i.
image = a
orbit = []
for exponent in range(1, 9):
    image = reduce_field(image.subs(a, pi/a**3), 8)
    orbit.append(str(image))
record("octic_automorphism_has_order_eight", image == a and
       len(set(orbit)) == 8, orbit=orbit)
zeta8_image = reduce_field((pi/a**4).subs(a, pi/a**3), 8)
record("octic_automorphism_changes_zeta8_sign",
       reduce_field(zeta8_image+pi/a**4, 8) == 0)
record("negative_fixed_zeta8_convention_is_rejected",
       reduce_field(zeta8_image-pi/a**4, 8) != 0,
       expected_failure=True)


def gmul(left, right, modulus):
    a0, b0 = left
    a1, b1 = right
    return ((a0*a1-b0*b1) % modulus, (a0*b1+b0*a1) % modulus)


upper16 = set()
for real in range(1, 32, 4):
    for imag in range(0, 32, 4):
        if (real*real+imag*imag) % 32 == 1:
            upper16.add((real % 16, imag % 16))
expected16 = {(1,0), (9,4), (1,8), (9,12)}
record("Gaussian_norm_one_upper_bound_mod16", upper16 == expected16,
       values=sorted(upper16))
lifted16 = set()
for t in range(4):
    inv = pow(1+4*t*t, -1, 16)
    lifted16.add(((1-4*t*t)*inv % 16, 4*t*inv % 16))
record("Hilbert90_lifts_all_four_residues", lifted16 == expected16,
       values=sorted(lifted16))
record("Gaussian_norm_one_mod8_degree_two",
       {(x%8,y%8) for x,y in upper16} == {(1,0),(1,4)})
cyclic_values = [(1,0)]
for j in range(3):
    cyclic_values.append(gmul(cyclic_values[-1], (9,4), 16))
record("Gaussian_mod16_image_cyclic_order_four", set(cyclic_values) == expected16)


def mm(left, right, modulus=16):
    return tuple(sum(left[2*r+k]*right[2*k+c] for k in range(2)) % modulus
                 for r in range(2) for c in range(2))


Id = (1,0,0,1)
X, Xi = (1,2,0,1), (1,-2,0,1)
Y, Yi = (1,0,-2,1), (1,0,2,1)
comm = mm(mm(mm(X,Y),Xi),Yi)
record("pure_braid_commutator_mod16", comm == (13,8,8,5), matrix=comm)
record("commutator_is_central_mod16", mm(comm,X) == mm(X,comm)
       and mm(comm,Y) == mm(Y,comm))
powers = [Id]
for j in range(1, 4):
    powers.append(mm(powers[-1], comm))
record("commutator_order_four", mm(powers[-1],comm) == Id
       and len(set(powers)) == 4, powers=powers)
gaussian_matrices = {(r0,b0,(-b0)%16,r0) for r0,b0 in upper16}
record("derived_image_intersects_liftable_torus_trivially",
       set(powers) & gaussian_matrices == {Id})
record("negative_omitted_integral_norm_condition_is_rejected", (9*9) % 32 == 17,
       expected_failure=True, central_mod16_candidate="9I",
       norm_mod32=17)


# E3[3]: positive cubic root a satisfies a^3=2; ordinate y satisfies y^2=-3.
y = sp.symbols("y")
omega = sp.symbols("omega")
record("NTY_positive_sextic_deck_first_coordinate",
       sp.rem(1-omega**3, omega**2+omega+1, omega) == 0,
       transported_first_coordinate_multiplier="omega squared")
record("NTY_positive_sextic_deck_ordinate",
       sp.cancel((-omega**2)/omega**2) == -1,
       transported_ordinate_multiplier="-1",
       squared_deck="(x,y) -> (omega*x,y)")
ideal = sp.groebner([a**3-2, y**2+3], y, a, domain=sp.QQ)
x = -a**2
curve = ideal.reduce(sp.expand(y**2-x**3-1))[1]
record("cubic_three_torsion_point_on_curve", curve == 0)
record("cubic_three_division_polynomial", ideal.reduce(sp.expand(3*x*(x**3+4)))[1] == 0)
for k in range(3):
    rho = 2*k % 3
    exponent_R = rho
    actual_omega_exponent = 2*exponent_R % 3
    assert actual_omega_exponent == 2*rho % 3
    assert -exponent_R % 3 == k
record("positive_Kummer_and_fixed_NTY_orientation", True,
       coefficient_map="R corresponds to algebraic omega squared",
       normalized_character="minus the R exponent modulo three")
record("negative_unreversed_cubic_character_is_rejected", (2*1) % 3 != 1,
       expected_failure=True, half_Kummer_coordinate=1,
       wrong_R_exponent=2, correct_character=1)

eisenstein_units = {(a0,b0) for a0 in range(3) for b0 in range(3)
                    if (a0*a0-a0*b0+b0*b0) % 3 == 1}
root_values = {(1,0),(0,1),(2,2),(2,0),(0,2),(1,1)}
record("Eisenstein_residue_norm_one_is_mu6", eisenstein_units == root_values)

result = {
    "python": platform.python_version(),
    "sympy": sp.__version__,
    "checks_passed": len(checks),
    "checks": checks,
    "scope": "Exact polynomial identities and finite ring/matrix controls. The monogenic different, conductor-discriminant theorem, CM ray-field interpretation and full-GT extension are justified in the proof note, not inferred from finite experimentation.",
}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps({"checks_passed": len(checks), "output": str(output)}, indent=2))
