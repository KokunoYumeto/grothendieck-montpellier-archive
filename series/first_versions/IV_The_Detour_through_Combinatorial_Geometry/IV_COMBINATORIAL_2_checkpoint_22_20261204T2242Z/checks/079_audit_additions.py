"""Exact identities added during the independent audit of Unit 079."""
from pathlib import Path
import json
import sympy as s

b, x, t = s.symbols('b x t')
R = s.Matrix([[0, -1-b, 1], [1, 1+b, 0], [0, 1, 0]])
e = s.Matrix([1, 0, 0])
f = x*x-b*x+1
identities = [
    ('cyclic_basis_determinant', s.Matrix.hstack(e, R*e, R**2*e).det()-1),
    ('rotation_characteristic_polynomial', s.expand(R.charpoly(x).as_expr()-(x-1)*f)),
    ('fivefold_quadratic_remainder', s.expand(s.rem(sum(x**j for j in range(5)), f, x)-(b*b+b-1)*(b*x-1))),
    ('second_golden_denominator', s.rem((t-2)**2-5*(1-t), t*t+t-1, t)),
]
records = []
for name, residual in identities:
    assert residual == 0, (name, residual)
    records.append({'identity': name, 'residual': str(residual), 'outcome': 'PASS'})
target = Path(__file__).with_suffix('.json')
target.write_text(json.dumps({'records': records, 'record_count': len(records)}, indent=2)+'\n')
print(f'{len(records)} audit-addition identities PASS')
