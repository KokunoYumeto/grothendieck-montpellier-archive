"""Independent bounded check of the actual Dobbins author-version p. 28."""
import json
from pathlib import Path
import sympy as s
x=s.symbols('x')
a=(s.sqrt(5)-1)/2
p=x*x+x-1
assert s.simplify(p.subs(x,a)) == 0
printed_left=-a*a
printed_right=a
corrected_right=a-1
assert s.simplify(printed_left-printed_right) == -1
assert s.simplify(printed_left-corrected_right) == 0
assert 0 < a < 1
out={'status':'PASS','scope':'Dobbins actual 2015 author-version p. 28, omitted constant term in final arithmetic relation; no assertion of a complete repaired construction','minimal_polynomial':str(p),'alpha':str(a),'printed_relation_residual':str(s.simplify(printed_left-printed_right)),'relation_with_constant_residual':str(s.simplify(printed_left-corrected_right)),'root_interval':'0 < alpha < 1; b1=b2=1'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
