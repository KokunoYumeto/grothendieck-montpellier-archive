"""Independent bounded specialization of Barany--Dolbilin (1988), p. 113 (9)."""
import json
from pathlib import Path
import sympy as s

q = [s.Matrix([s.cos(k*s.pi/3), s.sin(k*s.pi/3)]) for k in range(6)]
edges = [s.simplify((q[(k+1)%6]-q[k]).dot(q[(k+1)%6]-q[k])) for k in range(6)]
assert edges == [1]*6
central = s.simplify(abs(s.det(s.Matrix.hstack(q[2]-q[0], q[4]-q[0])))/2)
printed = s.sqrt(27)/2
heron = s.simplify(s.sqrt(-3**2-3**2-3**2+2*3*3+2*3*3+2*3*3)/4)
assert central == heron == s.sqrt(27)/4
assert s.simplify(printed/central) == 2
ears = 3*s.sqrt(3)/4
assert s.simplify(central+ears) == 3*s.sqrt(3)/2
out = {
    'status':'PASS',
    'scope':'Literal prefactor in printed p. 113 equation (9), at zero defects only; no refutation of Lemma 2 or the stability theorem.',
    'unit_edges_squared':[str(x) for x in edges],
    'central_triangle_area':str(central),
    'printed_zero_defect_lower_bound':str(printed),
    'printed_to_actual_ratio':2,
    'consistent_prefactor':'sqrt(27)/4',
    'hexagon_area':str(s.simplify(central+ears)),
}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
