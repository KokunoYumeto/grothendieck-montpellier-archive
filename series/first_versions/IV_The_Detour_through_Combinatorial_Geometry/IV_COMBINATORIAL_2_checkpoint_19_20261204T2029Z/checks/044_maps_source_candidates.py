"""Bounded second-reader checks of three editorial displays, not new theorems."""
from pathlib import Path
from itertools import product
import json
import sympy as s

vertices={1:(0,0,0),2:(1,0,0),3:(1,1,0),4:(0,1,0),5:(0,0,1),6:(1,0,1),7:(1,1,1),8:(0,1,1)}
value={i:z-2*y for i,(x,y,z) in vertices.items()}
edges=['12','23','34','14','15','26','37','48','56','67','78','58']
crossed=[e for e in edges if min(value[int(c)] for c in e)<0<max(value[int(c)] for c in e)]
assert crossed==['67','58']
facets=['1234','1256','2367','3478','1458','5678']
proper=[f for f in facets if min(value[int(c)] for c in f)<0<max(value[int(c)] for c in f)]
assert proper==['2367','1458','5678']
r1={'candidate':'044-S01','status':'CONFIRMED','witness_plane':'z=2y in the labelled unit cube','strictly_crossed_edges':crossed,'strictly_crossed_facets':proper,'source_scope':'Example2.6 p6 list only; figures retain58'}

x,t,lam,delta=s.symbols('x t lambda delta',positive=True)
den=(delta-lam)*t+delta+lam
first=s.Matrix([2*delta*lam*x/den,((delta+lam)*t+delta-lam)/den])
assert first.subs({lam:1,delta:1})==s.Matrix([x,t])
assert first.subs(t,-1).applyfunc(s.simplify)==s.Matrix([delta*x,-1])
assert first.subs(t,1).applyfunc(s.simplify)==s.Matrix([lam*x,1])
xd,tt=s.symbols('xd tt')
extra=s.Matrix([xd,xd])
assert extra.jacobian([xd,tt]).rank()==1
assert extra.subs({xd:0,tt:0})==extra.subs({xd:0,tt:1})
r2={'candidate':'044-S02','status':'CONFIRMED','specialization':'lambda=delta=1','valid_first_map':'(x,t)->(x,t)','extra_display':'(x_1,...,x_d,t)->(x_1,...,x_d,x_d)','two_distinct_preimages':['(0,...,0,0)','(0,...,0,1)'],'source_scope':'unexplained second display p10 only; first projective map remains valid'}

h,L,T=s.symbols('h L T',positive=True)
r=s.sqrt(1-T**2)
assert s.simplify((r*h+L*T)/h-(s.sqrt(1-T**2)+(L/h)*T))==0
# Direct maximum on a rationally scaled square, independent of the displayed formula.
vals=[s.Rational(3,5)*(2*a-3*b)+s.Rational(4,5)*7 for a,b in product([-1,1],repeat=2)]
assert max(vals)==s.Rational(3,5)*5+s.Rational(4,5)*7
r3={'candidate':'044-S03','status':'CONFIRMED','missing_expression':'r_i h_P(a)+lambda i/n','normalized_expression':'sqrt(1-t^2)+(lambda/h_P(a))t','exact_square_maximum':str(max(vals)),'source_scope':'omitted intermediate maximum p26; p27 supporting-plane proof consistent'}

out={'status':'PASS','records':[r1,r2,r3],'scope':'Editorial discrepancies in the consulted v1 only; no refutation of cited theorems.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
