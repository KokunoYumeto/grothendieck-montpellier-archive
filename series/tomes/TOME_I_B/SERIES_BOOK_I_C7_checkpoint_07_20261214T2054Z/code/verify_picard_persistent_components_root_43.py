#!/usr/bin/env python3
"""Exact symbolic checks for the exposed candidate40, independently written by root.

The geometric proof is in the separately frozen precomparison43. These exact
symbolic computations check its local gluing and elliptic strictness witness;
they do not purport to formalize the trait or Picard-space arguments.
"""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import json
import sympy as S

B = Path(__file__).resolve().parents[1]
R = B / 'records'
O = R / 'PICARD_PERSISTENT_COMPONENTS_ROOT_EXACT_CONTROLS_43.json'
assert not O.exists()
stamp = lambda: datetime.now(timezone.utc).isoformat()
digest = lambda p: sha256(p.read_bytes()).hexdigest()
start = stamp()
u, t, z, w, T, n = S.symbols('u t z w T n')

# Derive all Weierstrass invariants from y^2=x^3-(1+u)x^2+u*x.
a1, a2, a3, a4, a6 = 0, -(1 + u), 0, u, 0
b2 = a1**2 + 4*a2
b4 = a1*a3 + 2*a4
b6 = a3**2 + 4*a6
b8 = a1**2*a6 + 4*a2*a6 - a1*a3*a4 + a2*a3**2 - a4**2
c4 = S.expand(b2**2 - 24*b4)
c6 = S.expand(-b2**3 + 36*b2*b4 - 216*b6)
disc = S.factor(-b2**2*b8 - 8*b4**3 - 27*b6**2 + 9*b2*b4*b6)
assert S.expand(c4**3 - c6**2 - 1728*disc) == 0
assert disc == 16*u**2*(u - 1)**2
j = S.cancel(c4**3/disc)
delta_j = S.factor(j.subs(u, 2+t) - j.subs(u, 2))
expected = 64*t**2*(t+3)**2*(2*t+3)**2/((t+1)**2*(t+2)**2)
assert S.cancel(delta_j - expected) == 0
initial_coefficient = S.limit(delta_j/t**2, t, 0)
assert initial_coefficient == 1296
assert S.diff(j.subs(u, 2+t), t) != 0

# Ideal intersection computed by elimination, rather than by assuming product.
gb = S.groebner([w*z, (1-w)*(z-u)], w, z, u, order='lex', domain=S.QQ)
eliminated = [S.factor(p.as_expr()) for p in gb.polys if not p.as_expr().has(w)]
assert eliminated == [z*(z-u)]
evaluation = S.Matrix([[1,0],[1,u]])
z_multiplication = S.Matrix([[0,0],[1,u]])
assert S.expand(z_multiplication.charpoly(T).as_expr() - T*(T-u)) == 0
assert evaluation.det() == u
assert evaluation*z_multiplication == S.diag(0,u)*evaluation

# Intersection constraints of a putative extension of a diagonal multiple.
generic = S.Matrix([[0,1],[1,0]])
special = S.Matrix([[0,1,1],[1,0,1],[1,1,0]])
coeff = S.Matrix([n,n])
axis_degrees = generic*coeff
generic_square = (coeff.T*generic*coeff)[0]
special_square = (S.Matrix([[0,0,n]])*special*S.Matrix([0,0,n]))[0]
assert tuple(axis_degrees) == (n,n)
assert generic_square == 2*n**2 and special_square == 0
assert special.det() == 2

pre = R / 'drafts/PICARD_PERSISTENT_COMPONENTS_ROOT_PRECOMPARISON_43.md'
statement = R / 'independent/PICARD_NEW_DOMAIN_RESEARCH_40/STATEMENTS_ONLY_40.md'
assert digest(pre) == 'bbdb7812cbb8c43d5d42d611462c00303e724368d28204b481674b53daac5443'
assert digest(statement) == 'b437df860278138a03c9cb51473a2e6f981923e2fd2fc6132e8916cbc6ae1ebe'
row = {
    'started_at_utc': start, 'finished_at_utc': stamp(), 'status': 'PASS',
    'credit': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed',
    'scope': 'Root symbolic calculations after statements40 and own preproof43, before reading new proof40 or any reader46 proof. Candidate and old elliptic method already exposed; no discovery independence.',
    'weierstrass': {'a': list(map(str,[a1,a2,a3,a4,a6])),
                    'b': list(map(str,[b2,b4,b6,b8])), 'c4': str(c4), 'c6': str(c6),
                    'discriminant': str(disc), 'invariant_relation_exact': True,
                    'j': str(j), 'j_at_2': str(j.subs(u,2)),
                    'j_difference_factored': str(delta_j),
                    'initial_t2_coefficient': str(initial_coefficient),
                    'j_variable_derivative': str(S.factor(S.diff(j.subs(u,2+t),t)))},
    'gluing': {'ambient_ring': 'QQ[w,z,u], lex w > z > u',
               'intersection_input_generators': [str(w*z),str((1-w)*(z-u))],
               'complete_groebner_basis': [str(p.as_expr()) for p in gb.polys],
               'elimination_ideal_generators': list(map(str,eliminated)),
               'evaluation_matrix': [[str(x) for x in row] for row in evaluation.tolist()],
               'evaluation_determinant': str(evaluation.det()),
               'multiplication_z_matrix': [[str(x) for x in row] for row in z_multiplication.tolist()],
               'multiplication_characteristic_polynomial': str(z_multiplication.charpoly(T).as_expr()),
               'evaluation_intertwines_multiplication_exactly': True,
               'geometric_extension_scope': 'Universal symbolic QQ[u,z] computation. Passage to arbitrary chart B with u regular is proved in the text, not inferred from finitely many numerical examples.'},
    'numerical_obstruction': {'generic_axis_intersection_matrix': generic.tolist(),
                              'special_U_V_diagonal_intersection_matrix': special.tolist(),
                              'special_three_class_determinant': int(special.det()),
                              'generic_coefficients_for_matching_axis_degrees': list(map(str,coeff)),
                              'generic_square': str(generic_square), 'special_square': str(special_square),
                              'contradiction_for_every_nonzero_integer_n': True,
                              'geometric_inputs_not_formalized': ['Geometric nonisogeny from nonconstant j and constant torsion kernels', 'Picard group of product and absence of crossed classes when Hom=0', 'Constancy of Euler intersection coefficients', 'Restriction of a total line bundle to either closed branch']},
    'bound_preproof': {'path':str(pre.resolve()),'sha256':digest(pre)},
    'bound_statement_packet': {'path':str(statement.resolve()),'sha256':digest(statement)},
    'program_sha256': digest(Path(__file__)), 'sympy_version': S.__version__,
    'central_admission': False, 'counter_mutation': False, 'new_public_body_archived': False
}
# Convert SymPy integers in the two short exact matrices to native integers.
for key in ('generic_axis_intersection_matrix','special_U_V_diagonal_intersection_matrix'):
    row['numerical_obstruction'][key] = [[int(x) for x in a] for a in row['numerical_obstruction'][key]]
O.write_text(json.dumps(row,ensure_ascii=False,indent=2)+'\n')
O.chmod(0o444)
Path(__file__).chmod(0o444)
print(json.dumps({'status':'PASS','output':str(O),'sha256':digest(O),'bytes':O.stat().st_size}))
