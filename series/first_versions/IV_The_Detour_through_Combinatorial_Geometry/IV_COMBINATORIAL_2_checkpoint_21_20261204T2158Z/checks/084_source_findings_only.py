"""Bounded editorial checks, separate from the unit-084 exposition."""
from pathlib import Path
import json
import sympy as s
a,b,c,d,l,m=s.symbols('a b c d l m')
printed=s.expand(l*m*(a*d-d*a))
intended=s.expand(l*m*(a*d-b*c))
assert printed==0
assert intended.subs({a:1,b:0,c:0,d:1,l:1,m:1})==1
R=s.Matrix([[-2,-2,-2],[2,2,2],[0,0,0]])
U=s.Matrix([[0,0,0],[-2,-2,-2],[2,2,2]])
assert R*R==U*U==R*U==U*R==s.zeros(3)
out={'unit':'084','scope':'source-only; no chapter discovery',
     'records':[{'name':'Short_v3_Lemma_3_1_literal_middle_factor','printed':0,'intended_standard_edge':1},
                {'name':'Ji_scratch_version_candidate_rejected','actual_pdf_and_TeX_R_column':[-2,2,0],'all_square_and_mutual_products_zero':True}],
     'all_assertions_passed':True}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'records':2,'all_assertions_passed':True}))
