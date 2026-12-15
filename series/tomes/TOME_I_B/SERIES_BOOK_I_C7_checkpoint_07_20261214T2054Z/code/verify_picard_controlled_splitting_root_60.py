#!/usr/bin/env python3
"""Exact controls for root58, before reading the contemporary proof53/59."""
from pathlib import Path
from datetime import datetime,timezone
import sympy as S
import json,hashlib
B=Path(__file__).resolve().parents[1];R=B/'records';start=datetime.now(timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
proof=R/'drafts/PICARD_CONTROLLED_SPLITTING_ROOT_PRECOMPARISON_58.md'
assert sha(proof)=='930995a7da211ce673e7f6bf377b1b47fd59c72b5aea591ccefe9a9259f22331'
t,a,b,z,u,ell,h,k,h1,k1,p,q,n=S.symbols('t a b z u ell h k h1 k1 p q n')
checks=[]
def equal(name,left,right):
 residual=S.factor(left-right);assert residual==0,(name,residual)
 checks.append({'name':name,'left':str(left),'right':str(right),'residual':str(residual)})
def matrix(M):return [[str(v) for v in row] for row in M.tolist()]
# A uniform exact change of coordinates, not a truncated power series.
x=u/a**2;y=-u/a**3
unit_equation=u**2-(1+(1+ell)*a**2)*u+ell*a**4
equal('Legendre equation at infinity',a**6*(y**2-x*(x-1)*(x-ell)),-u*unit_equation)
assert unit_equation.subs({a:0,u:1})==0 and S.diff(unit_equation,u).subs({a:0,u:1})==1
alpha,gamma,rho,beta=S.symbols('alpha gamma rho beta')
local=z**2-a**2*b**2-t*(alpha*b**2+gamma*a**2)
equal('special branch factorization',local.subs(t,0),(z-a*b)*(z+a*b))
quad=z**2-t*(a**2+b**2);hessian=S.hessian(quad,(a,b,z))
equal('generic transverse Hessian determinant',hessian.det(),8*t**2)
assert all(S.diff(local,v).subs({a:0,b:0,z:0})==0 for v in (a,b,z,t))
critical=[]
for xc in (0,1,2):
 for xf in (0,1,2+t):
  value=S.expand(1+t*(xc+xf));assert value.subs(t,0)==1
  critical.append({'x_C':str(xc),'x_F':str(xf),'branch_value':str(value),'constant_term':1})
branch_value=S.factor((-1/t)*(-1/t-1)*(-1/t-2-t))
equal('simple branch point has nonzero elliptic ordinate square',branch_value,-(t+1)**3/t**3)
equal('branch equation at chosen point',1+t*(0-1/t),0)
# Generic smoothness away from the origins and normality require the proof58;
# these identities verify precisely the units and quadratic form used there.
mult=S.Matrix([[h,k*beta],[k,h]])
equal('finite free norm determinant',mult.det(),h**2-k**2*beta)
product_h=h*h1+k*k1*beta;product_k=h*k1+k*h1
equal('multiplicativity of the norm',product_h**2-beta*product_k**2,(h**2-beta*k**2)*(h1**2-beta*k1**2))
equal('special norm product',mult.det().subs(beta,a**2*b**2),(h+k*a*b)*(h-k*a*b))
E=S.Matrix([[1,a*b],[1,-a*b]]);Mz=S.Matrix([[0,a**2*b**2],[1,0]])
assert E*Mz==S.diag(a*b,-a*b)*E
equal('branch evaluation determinant',E.det(),-2*a*b)
equal('characteristic polynomial of local generator',Mz.charpoly(z).as_expr(),z**2-a**2*b**2)
# Elliptic invariants independently derived from the Weierstrass coefficients.
a2=-(1+ell);a4=ell;b2=4*a2;b4=2*a4;b6=0;b8=-a4**2
c4=S.expand(b2**2-24*b4);c6=S.expand(-b2**3+36*b2*b4-216*b6)
disc=S.factor(-b2**2*b8-8*b4**3-27*b6**2+9*b2*b4*b6)
equal('Weierstrass discriminant relation',c4**3-c6**2,1728*disc)
equal('Legendre discriminant',disc,16*ell**2*(ell-1)**2)
j=S.cancel(c4**3/disc);jt=S.cancel(j.subs(ell,2+t));jd=S.factor(jt-1728)
equal('nonconstant special-isomorphic elliptic family',jd,64*t**2*(t+3)**2*(2*t+3)**2/((t+1)**2*(t+2)**2))
assert S.limit(jd/t**2,t,0)==1296
G=S.Matrix([[0,1,1],[1,0,1],[1,1,0]]);Gx=2*G
equal('three-class Gram determinant on Y',G.det(),2)
equal('pullback Gram determinant on X',Gx.det(),16)
H=S.Matrix([1,1,0]);Delta=S.Matrix([0,0,1]);equal('D squared on each branch',(H.T*G*H)[0],2)
equal('diagonal degree on the gluing divisor',(Delta.T*G*H)[0],2)
equal('diagonal square',(Delta.T*G*Delta)[0],0)
v=S.Matrix([n,n,0]);equal('generic square with equal axis degrees',(v.T*G*v)[0],2*n**2)
# Riemann--Roch on the elliptic-product surface, then the exact gluing sequence.
chiA=q*q+2*p*q;chiD=2*p+2*q-1;chiX=S.expand(2*chiA-chiD)
fdLH=S.expand(chiX.subs({p:p+1,q:q+1},simultaneous=True)-chiX.subs(p,p+1)-chiX.subs(q,q+1)+chiX)
fdLL=S.expand(chiX.subs(p,p+2)-2*chiX.subs(p,p+1)+chiX)
equal('mixed Euler difference equals M.H',fdLH,4)
equal('second Euler difference equals M squared',fdLL,0)
equal('Euler characteristic of the special structure sheaf',chiX.subs({p:0,q:0}),1)
graph={'component_volumes':[2,2],'edge_ratios':[1,1],'common_divisor_H_degree':2,'restriction_degree_for_mCplus_on_opposite_branch':'2*m','restriction_degree_on_same_branch':'-2*m','contradiction_for_nonzero_m':'4*m = 0','not_an_exact_numerical_rank_claim':True}
out=R/'PICARD_CONTROLLED_SPLITTING_ROOT_EXACT_CONTROLS_60.json';assert not out.exists()
record={'phase':'root58 exact controls before proof53/59 reading','started_at_utc':start,'finished_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; root; effort not exposed','proof':{'path':str(proof),'sha256':sha(proof),'bytes':proof.stat().st_size},'exposure':'Statements53 and its seal, informal announcement, and older40/43/46 proof development known; no53 or59 proof, program or output read. Primary Euler and norm imports were read after the frozen proof58. This is not an independent discovery.','symbolic_equalities':checks,'symbolic_equality_count':len(checks),'local_unit_equation':str(unit_equation),'unit_value':1,'unit_implicit_derivative':1,'local_double_cover_equation':str(local),'generic_quadratic_form':str(quad),'generic_Hessian':matrix(hessian),'all_nine_finite_critical_values':critical,'simple_branch_point_xF':'-1/t','simple_branch_ordinate_square':str(branch_value),'norm_matrix':matrix(mult),'special_evaluation_matrix':matrix(E),'special_generator_matrix':matrix(Mz),'weierstrass':{'c4':str(c4),'c6':str(c6),'discriminant':str(disc),'j_difference':str(jd),'leading_nonconstant_coefficient':1296},'intersection_matrices':{'Y_axes_diagonal':matrix(G),'X_pullback_classes':matrix(Gx)},'Euler_polynomial':str(chiX),'mixed_Euler_difference':str(fdLH),'second_Euler_difference':str(fdLL),'graph_and_non_Q_Cartier_controls':graph,'scope':'These exact identities check the local equations, units, norms, Gram forms and finite differences actually used in proof58. No finite list proves a uniform theorem, numerical-rank equality, abstract decomposition classification or complete Jacobian scheme. Nonregular support is asserted only after reduction in proof58.','central_admission':False,'strict_movement':0,'program_sha256':sha(Path(__file__)),'sympy_version':S.__version__}
out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'status':'PASS','equalities':len(checks),'critical_values':9,'output':str(out),'sha256':sha(out),'finished_at_utc':record['finished_at_utc']}))
