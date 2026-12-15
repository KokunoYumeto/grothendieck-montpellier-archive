#!/usr/bin/env python3
"""Exact degree-five Jacobian calculation for the quartic Picard example.

This verifies the finite linear algebra used in the proof. It is not a
certificate for the deformation, contraction, or ordinary-family argument.
"""
from pathlib import Path
import itertools
import json
import sympy as sp

variables = sp.symbols('z0 z1 z2')
F = sum(z**4 for z in variables)
H = sum(variables[i]**2 * variables[j]**2
        for i in range(3) for j in range(i+1, 3))
basis = [powers for powers in itertools.product(range(3), repeat=3)
         if sum(powers) == 5]
assert basis == [(1, 2, 2), (2, 1, 2), (2, 2, 1)]

def quotient_column(poly):
    terms = sp.Poly(sp.expand(poly), *variables).as_dict()
    return [int(terms.get(power, 0)) for power in basis]

matrix = sp.Matrix.hstack(*[sp.Matrix(quotient_column(z*H))
                           for z in variables])
assert matrix == sp.eye(3)
all_degree_five = [p for p in itertools.product(range(6), repeat=3)
                   if sum(p) == 5]
partial_ideal = [p for p in all_degree_five if max(p) >= 3]
assert len(all_degree_five) == 21
assert len(partial_ideal) == 18
F_multiples = sp.Matrix.hstack(*[
    sp.Matrix([int(sp.Poly(z*F, *variables).as_dict().get(p, 0))
               for p in all_degree_five]) for z in variables])
assert F_multiples.rank() == 3

trivial_deformation = sp.Matrix.hstack(*[
    sp.Matrix(quotient_column(z*F)) for z in variables])
one_term = variables[0]**2 * variables[1]**2
deficient_deformation = sp.Matrix.hstack(*[
    sp.Matrix(quotient_column(z*one_term)) for z in variables])
assert trivial_deformation.rank() == 0
assert deficient_deformation.rank() == 1
assert matrix[:2, :].rank() == 2

output = {
    'scope': 'Exact finite Jacobian-quotient linear algebra only.',
    'jacobian_degree': 5,
    'jacobian_generators_exponents': [[3, 0, 0], [0, 3, 0], [0, 0, 3]],
    'quotient_monomial_exponents': basis,
    'columns_z_i_H': matrix.tolist(),
    'rank': int(matrix.rank()),
    'polynomial_degree_five_dimension': len(all_degree_five),
    'partial_ideal_degree_five_dimension': len(partial_ideal),
    'F_times_linear_forms_rank': int(F_multiples.rank()),
    'normal_derivative_image_on_curve_dimension': len(partial_ideal)-int(F_multiples.rank()),
    'controls': {
        'replace_H_by_F_rank': int(trivial_deformation.rank()),
        'retain_only_z0_squared_z1_squared_rank': int(deficient_deformation.rank()),
        'only_two_ambient_linear_directions_rank': int(matrix[:2, :].rank()),
    },
    'passed': True,
}
path = Path(__file__).with_suffix('.json')
path.write_text(json.dumps(output, indent=2, default=int)+'\n')
print(json.dumps(output, default=int))
