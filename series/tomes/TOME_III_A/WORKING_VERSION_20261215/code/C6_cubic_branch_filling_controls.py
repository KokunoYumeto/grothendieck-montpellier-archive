"""Exact polynomial checks for the marked cubic branch-filling map.

These check only the algebra behind the displayed geometric marking. They
are not a finite-word proof of a universal GT identity.
"""
from pathlib import Path
import json
import platform
import sympy as sp

w, t, z = sp.symbols('w t z')
minpoly = w*w + w + 1

def red(expr):
    return sp.expand(sp.rem(sp.Poly(sp.expand(expr), w), sp.Poly(minpoly, w)).as_expr())

roots = [red(w**(2*i) + t*w**i) for i in range(3)]
checks = []

def check(name, expr):
    value = red(expr)
    assert value == 0, (name, value)
    checks.append({'name': name, 'remainder': str(value), 'passed': True})

for i, root in enumerate(roots):
    check(f'mobius_affine_identity_{i}', (root+t*t)*(w**i-t)-(1-t**3))
polynomial = red(sp.prod(z-r for r in roots))
check('root_polynomial', polynomial-(z**3-3*t*z-(1+t**3)))
disc = sp.discriminant(z**3-3*t*z-(1+t**3), z)
check('discriminant', disc+27*(1-t**3)**2)
for i in range(3):
    check(f'positive_cubic_endpoint_{i}', roots[i].subs(t,w*t)-w*w*roots[(i-1)%3])
check('collision_difference', roots[1]-roots[2]-(w*w-w)*(1-t))
for i, expected in enumerate([2,-1,-1]):
    check(f'collision_value_{i}', roots[i].subs(t,1)-expected)
check('simple_collision_in_cover_parameter', sp.diff(roots[1]-roots[2],t)+(w*w-w))

result = {
    'scope': 'Algebra of the explicit four-point-to-three-point braid marking only',
    'python': platform.python_version(),
    'sympy': sp.__version__,
    'coefficient_ring': 'Q[w,t,z]/(w^2+w+1)',
    'roots': [str(r) for r in roots],
    'polynomial': str(polynomial),
    'discriminant': str(sp.factor(disc)),
    'checks': checks,
    'passed': sum(c['passed'] for c in checks),
    'total': len(checks),
}
output = Path(__file__).resolve().parents[1] / 'records/work_in_progress/C6_cubic_branch_filling_controls.json'
output.write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
