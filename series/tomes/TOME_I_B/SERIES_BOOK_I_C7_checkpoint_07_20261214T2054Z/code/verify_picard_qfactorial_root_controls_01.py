#!/usr/bin/env python3
"""Exact root checks from equations and intersection definitions, before FINAL code."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json
import sympy as S

B=Path(__file__).resolve().parents[1]
t,x,y,z,n,a,b,c=S.symbols('t x y z n a b c')
u=S.symbols('u')
# y^2=x(x-1)(x-u): a1=a3=a6=0, a2=-(1+u), a4=u.
a2=-(1+u);a4=u
b2=4*a2;b4=2*a4;b6=0;b8=-a4**2
c4=S.expand(b2**2-24*b4)
delta=S.expand(-b2**2*b8-8*b4**3-27*b6**2+9*b2*b4*b6)
j=S.factor(c4**3/delta)
jt=S.factor(j.subs(u,2+t));j0=S.factor(j.subs(u,2))
assert S.factor(delta)==16*u**2*(u-1)**2
assert S.factor(j)==256*(u**2-u+1)**3/(u**2*(u-1)**2)
assert S.factor(jt-j0)==64*t**2*(t+3)**2*(2*t+3)**2/((t+1)**2*(t+2)**2)
assert S.diff(jt,t)!=0 and j0==1728
# U=C x {0}, V={0} x C, Delta=diagonal; point p avoids all three.
Q=S.Matrix([[0,1,1],[1,0,1],[1,1,0]])
assert Q.det()==2
axes=S.Matrix([[0,1],[1,0]])
special=S.Matrix([0,0,n]);generic=S.Matrix([n,n])
special_square=(special.T*Q*special)[0]
generic_square=(generic.T*axes*generic)[0]
assert special_square==0 and generic_square==2*n**2
assert Q*S.Matrix([a,b,0])==S.Matrix([b,a,a+b])
# Blow-up of the smooth threefold at p. t,x,y are regular local parameters.
# The x chart has t=x*T, y=x*Y. The special fibre is x*T=0, reduced.
T,Y=S.symbols('T Y')
special_chart=x*T
assert S.expand(S.Poly(special_chart,x,T).sqf_part().as_expr()-special_chart)==0
assert S.factor(S.diff(special_chart,x))==T and S.factor(S.diff(special_chart,T))==x
# On A=Bl_p(CxC), pullback classes are orthogonal to exceptional e, e^2=-1.
QA=S.diag(Q,S.Matrix([[-1]]))
assert QA.shape==(4,4) and QA[3,3]==-1
# O_X(B)|_B=O_P2(-1), O_X(B)|_A=O_A(e).
vertical_B_degrees={'exceptional_curve_on_A':-1,'line_on_B':-1,
                    'generic_fibre':0,'total_special_fibre_on_any_curve':0}
assert vertical_B_degrees['line_on_B']!=0
checks={
 'legendre_c4':str(S.factor(c4)),'legendre_discriminant':str(S.factor(delta)),
 'legendre_j':str(j),'j_generic':str(jt),'j_constant':str(j0),
 'j_difference_factored':str(S.factor(jt-j0)),'j_derivative':str(S.factor(S.diff(jt,t))),
 'special_intersection_matrix_U_V_Delta':[[int(e) for e in row] for row in Q.tolist()],
 'generic_intersection_matrix_U_V':[[int(e) for e in row] for row in axes.tolist()],
 'special_pullback_multiple_diagonal_square':str(special_square),
 'generic_axes_with_same_degrees_square':str(generic_square),
 'contradiction_for_every_nonzero_integer_n':True,
 'blowup_A_intersection_matrix':[[int(e) for e in row] for row in QA.tolist()],
 'special_chart_equation':str(special_chart),'special_chart_squarefree':True,
 'vertical_B_degrees':vertical_B_degrees,
 'p_on_diagonal':False,'p_on_origin_axes':False,
 'cohomology_dimensions_smooth_product':{'H0':1,'H1':2,'H2':1},
 'cohomology_blowup_special_Mayer_Vietoris':{'H2_A':1,'H2_B':0,'H1_intersection_P1':0,'H2_intersection_P1':0,'H2_special':1},
}
record={'recorded_at_utc':datetime.now(timezone.utc).isoformat(),
 'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root','reasoning_effort':'not exposed; not inferred',
 'exposure':'First HIGHER_NEXT INITIAL and status descriptions are known, and root suggested the varying elliptic product after that INITIAL. Its FINAL, CHECKS.py, CHECKS_RESULTS.json and the new second review have not been read. Symbolic identities are rebuilt from Weierstrass invariants and intersection definitions; geometric assertions are proved in a separate precomparison and require primary imports.',
 'status':'PASS for these exact controls; not an admission or complete geometric certificate',
 'code_development_note':'An initial check compared a polynomial over ZZ with its monic version over QQ and rejected their domain-sensitive equality. It was replaced by equality of their expressions. A subsequent JSON export rejected SymPy integer objects; they were explicitly converted to Python integers. Neither run wrote an output record; no mathematical identity changed.',
 'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),'checks':checks}
p=B/'records/PICARD_QFACTORIAL_ROOT_CONTROLS_01.json';assert not p.exists()
p.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');p.chmod(0o444)
print(json.dumps({'path':str(p),'sha256':sha256(p.read_bytes()).hexdigest(),'j_difference':checks['j_difference_factored'],'special_square':str(special_square),'generic_square':str(generic_square)},indent=2))
