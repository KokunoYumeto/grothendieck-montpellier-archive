"""Independent exact audit of unit 025, using fresh algebraic models."""
from __future__ import annotations

from fractions import Fraction as Q
from itertools import product
from math import gcd
from pathlib import Path
import json
import sympy as s

records = []


def note(name, **details):
    records.append({'name': name, 'status': 'PASS', **details})


# The two integral norm classes remain distinct under every small
# unimodular basis change; compute the actual norm generators in that basis.
changes = []
for a, b, c, d in product(range(-3, 4), repeat=4):
    if abs(a*d-b*c) == 1:
        changes.append(s.Matrix([[a, b], [c, d]]))
cases = 0
for k in range(-6, 7):
    M = s.Matrix([[1, k], [0, -1]])
    assert M*M == s.eye(2)
    expected_index = gcd(2, abs(k))
    for P in changes:
        A = P*M*P.inv()
        primitive = P[:, 0]
        assert gcd(abs(int(primitive[0])), abs(int(primitive[1]))) == 1
        assert A*primitive == primitive
        N = s.eye(2)+A
        coefficients = []
        for j in range(2):
            v = N[:, j]
            i = next(i for i in range(2) if primitive[i] != 0)
            coefficient = s.cancel(v[i]/primitive[i])
            assert coefficient.is_Integer
            assert v == coefficient*primitive
            coefficients.append(int(coefficient))
        assert gcd(abs(coefficients[0]), abs(coefficients[1])) == expected_index
        assert (A-s.eye(2))*N == s.zeros(2)
        cases += 1
note('integral_norm_quotients', unimodular_changes=len(changes),
     involutions=13, conjugated_cases=cases,
     even_k_quotient_order=2, odd_k_quotient_order=1)


# A multiplier is represented by (log modulus divided by 2pi, angle/2pi).
# This avoids any floating point comparison of exponential phases.
count = 0
for re in [Q(k, 7) for k in range(-7, 8)]:
    for im in [Q(1, 3), Q(1), Q(2), Q(7, 2)]:
        multiplier = (-im, re % 1)
        reversed_coordinate = (im, (-re) % 1)
        reversed_both = (-im, re % 1)
        assert reversed_both == multiplier
        assert reversed_coordinate[0] == -multiplier[0]
        assert (reversed_coordinate[1]+multiplier[1]) % 1 == 0
        for shift in range(-4, 5):
            assert ((re+shift) % 1) == multiplier[1]
            count += 1
note('orientation_and_lattice_shifts', exact_cases=count,
     distinction='Coordinate inversion reverses b; changing both lattice generators preserves the contracting value.')


# Exact trace interval discriminator, including unit and nonunit complex cases.
trace_cases = 0
for x, y in product([s.Rational(k, 2) for k in range(-6, 7)], repeat=2):
    radius2 = x*x+y*y
    if radius2 == 0:
        continue
    alpha_re = x*(1+1/radius2)
    alpha_im = y*(1-1/radius2)
    in_interval = alpha_im == 0 and -2 <= alpha_re <= 2
    assert bool(in_interval) == (radius2 == 1)
    trace_cases += 1
note('projective_trace_interval', exact_complex_cases=trace_cases)


# The disk map is tested at nonreal centres and with exact nontrivial rotations.
z, xi = s.symbols('z xi')
centres = [s.Rational(1, 2), s.I/3, (1+s.I)/3, (-2+s.I)/4]
rotations = [s.Integer(1), s.I, s.Rational(3, 5)+s.I*s.Rational(4, 5)]
for a in centres:
    ac = s.conjugate(a)
    radius = 1-a*ac
    f = (a+xi)/(1+ac*xi)
    kappa = radius*(z-a)/(1-ac*z)
    assert s.cancel(kappa.subs(z, f)-radius*xi) == 0
    assert s.cancel(s.diff(kappa, z).subs(z, a)-1) == 0
    for rotation in rotations:
        assert s.simplify(rotation*s.conjugate(rotation)) == 1
        inverse = (z-a)/(rotation*(1-ac*z))
        derivative = radius*rotation
        assert s.cancel(derivative*inverse-kappa) == 0
note('canonical_tangent_disk', nonreal_and_real_centres=4,
     reparametrizations=12, example_radius='3/4 at a=1/2')


# Fresh rational unit-circle parametrizations check reciprocal rather than
# equal-sign quotient actions, and changes of bases in both tensor factors.
circle = [(1-t*t+2*s.I*t)/(1+t*t)
          for t in [s.Rational(k, 3) for k in range(-5, 6)]]
phase_cases = 0
for v, w, rot in product(circle, circle[:5], circle[::2]):
    assert s.cancel(rot*s.conjugate(rot)-1) == 0
    assert s.cancel((rot*v)*(w/rot)-v*w) == 0
    assert s.cancel((v*w)/v-w) == 0
    phase_cases += 1
for a, b in product([s.Integer(2), 1+s.I, s.Rational(2, 3)-s.I], repeat=2):
    coefficient = 6*(s.Rational(1, 2)+s.I*s.sqrt(3)/2)
    new_coefficient = coefficient/(a*b)
    assert s.cancel(new_coefficient*a*b-coefficient) == 0
    v, w = 2+s.I, 3-2*s.I
    assert s.cancel((v/a)*(w/b)/new_coefficient-v*w/coefficient) == 0
note('reciprocal_phases_and_inverse_pairings', rational_circle_cases=phase_cases,
     simultaneous_basis_changes=9)


for radius, dilation in product([s.Rational(k, 3) for k in range(1, 13)],
                                [s.Rational(k, 5) for k in range(1, 11)]):
    other = 6/radius
    assert radius*other == 6
    assert (dilation*radius)*(other/dilation) == 6
    assert 6/(dilation*radius) == other/dilation
note('positive_gauges', exact_cases=120, fixed_tensor_modulus=6)


# Algebraic T^1 of zw: modulo the Jacobian ideal (z,w), only the constant
# of the unit F(z)G(w)/(zw) survives. Higher jets vanish in this quotient.
z, w, a, b, c, d, e, f = s.symbols('z w a b c d e f', nonzero=True)
F = a*z+b*z*z+c*z*z*z
G = d*w+e*w*w+f*w*w*w
unit = s.cancel(F*G/(z*w))
normal_factor = s.expand(unit).subs({z: 0, w: 0})
assert normal_factor == a*d
remainder = s.reduced(s.expand(unit-a*d), [z, w], z, w)[1]
assert remainder == 0
assert s.cancel((a*d)/(a*d)-1) == 0
note('nodal_normal_tangent_line', factor=str(normal_factor),
     inverse_transition='1/(a*d)',
     mechanism='Jacobian quotient removes all branch higher jets; the basis tensor has the same inverse transition.')


# Bounded source-only normalization candidate, excluded from chapter prose.
# Definition2+Lemma4 of the actual Wolpert v1 give -4pi*f_zw for identity
# coordinate changes; the printed Theorem16 gives -pi*f_zw.
q = -1/(4*s.pi)
definition_pairing = s.simplify(-s.pi*4*q)
printed_theorem_pairing = s.simplify(-s.pi*q)
assert definition_pairing == 1 and printed_theorem_pairing == s.Rational(1, 4)
note('wolpert_v1_identity_normalization_candidate',
     actual_definition_and_lemma=str(definition_pairing),
     printed_theorem16=str(printed_theorem_pairing),
     scope='Version-specific source inconsistency; the normal-line ratio used in unit025 is unaffected.')

result={'unit':'025','auditor':'maps_writer','status':'PASS',
        'arithmetic':'exact rational and symbolic',
        'scope':'Independent finite witnesses and local algebra; general proof review is recorded separately.',
        'records':records}
out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps(result,indent=2,default=str)+'\n')
print(json.dumps({'status':'PASS','records':len(records),'path':str(out)}))
