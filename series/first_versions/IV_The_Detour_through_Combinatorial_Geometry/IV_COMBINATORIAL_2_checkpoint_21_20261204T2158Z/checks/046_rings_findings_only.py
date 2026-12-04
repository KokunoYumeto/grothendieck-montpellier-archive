"""Bounded source-only equation (9) observation; no chapter theorem verdict."""
from pathlib import Path
import json
import sympy as s
w=[s.Matrix([s.cos(s.pi*j/3),s.sin(s.pi*j/3)]) for j in range(6)]
central=s.simplify(s.det(s.Matrix.hstack(w[2]-w[0],w[4]-w[0]))/2)
printed=s.sqrt(27)/2
heron=s.sqrt(2*(3*3+3*3+3*3)-(3*3+3*3+3*3))/4
assert central==3*s.sqrt(3)/4
assert s.simplify(central-printed)==-3*s.sqrt(3)/4
assert s.simplify(central-heron)==0
data={'scope':'Bárány–Dolbilin 1988, printed p. 113, equation (9), zero-defect specialization only',
      'regular_central_area':str(central),'printed_rhs':str(printed),
      'residual':str(s.simplify(central-printed)),
      'preceding_heron_identity_residual':str(s.simplify(central-heron)),
      'assertions':3,'status':'exact assertions completed; findings only'}
Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2))
print(json.dumps(data))
