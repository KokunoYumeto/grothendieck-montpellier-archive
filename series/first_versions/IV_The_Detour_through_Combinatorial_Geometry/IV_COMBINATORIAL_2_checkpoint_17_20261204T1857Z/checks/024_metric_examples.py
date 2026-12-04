"""Exact independent identities for the canonical-metric examples.

These verify normalizations and finite-dimensional formulae; they are not a
computer proof of uniformization, Haar averaging, or the covering argument.
"""
import sympy as S
import json
from pathlib import Path
checks=[]
def check(name,condition,detail):
    assert bool(condition), name
    checks.append(dict(name=name,status='PASS',detail=detail))
x,y,a,b,c,d,r,s,t=S.symbols('x y a b c d r s t',real=True)
z=x+S.I*y
A=S.Matrix([[a,b+S.I*c],[b-S.I*c,d]])
v=S.Matrix([z,1]);q=(S.conjugate(v).T*A*v)[0].expand();D=a*d-b*b-c*c
check('Hermitian affine density',S.simplify(q-a*(x*x+y*y)-2*b*x-2*c*y-d)==0,str(q))
num=S.expand(q*(S.diff(q,x,2)+S.diff(q,y,2))-S.diff(q,x)**2-S.diff(q,y)**2)
check('Curvature is four pi',S.simplify(num-4*D)==0,'Delta log q=4 det(A)/q^2; K=Delta log q/rho=4 pi')
rr=S.symbols('rr',positive=True)
check('Round sphere area one',S.integrate(2*rr/(1+rr**2)**2,(rr,0,S.oo))==1,'Polar integral over affine chart')
check('Unit hemisphere area half',S.integrate(2*rr/(1+rr**2)**2,(rr,0,1))==S.Rational(1,2),'Boundary has zero area')
check('Unit great-circle length',S.simplify(2*S.pi/S.sqrt(4*S.pi)-S.sqrt(S.pi))==0,'Standard density at radius one')
for scale in [S.Rational(1,3),S.Rational(2),S.Rational(7,2)]:
 Ar=S.diag(1/scale,scale)
 qr=(S.conjugate(v).T*Ar*v)[0].expand()
 check('Diagonal radius '+str(scale),S.simplify(Ar.det()/qr**2-scale**2/(scale**2+x*x+y*y)**2)==0,'Great circle is |z|=r')
B=S.Matrix([[1,-s],[-s,s*s+t*t]])/t
check('Reflection matrix determinant',S.simplify(B.det())==1,'s real, t positive')
vp=S.Matrix([s+S.I*t,1]);vm=S.Matrix([s-S.I*t,1])
check('Conjugate poles orthogonal',S.simplify((S.conjugate(vp).T*B*vm)[0])==0,'Their projective points are antipodal')
check('Conjugation fixes real forms',S.conjugate(B)==B,'Two independent real parameters')
J=S.Matrix([[0,-1],[1,0]])
check('Antipodal lift square',J*S.conjugate(J)==-S.eye(2),'Projective involution is free')
anti=S.conjugate(S.conjugate(J).T*A*J)
sol=S.solve(list(A-anti),[d,b,c],dict=True)
check('Antipodal invariant form',sol==[{d:a,b:0,c:0}],'Determinant one and positivity then force a=1')
for M in [S.Matrix([[1,1],[0,1]]),S.Matrix([[2,S.I],[1,1]]),S.Matrix([[1,2],[S.I,1]])]:
 transformed=S.conjugate(M).T*A*M
 check('Mobius determinant '+str(M.tolist()),S.simplify(transformed.det()-S.conjugate(M.det())*M.det()*A.det())==0,'Congruence agrees with derivative determinant factor')
 w=M*S.conjugate(v)
 lhs=(S.conjugate(w).T*A*w)[0]
 rhs=(S.conjugate(v).T*S.conjugate(transformed)*v)[0]
 check('Antilinear pullback '+str(M.tolist()),S.simplify(lhs-rhs)==0,'Checks complex-conjugation placement')
R=S.Matrix([[1,0,0],[0,0,-1],[0,1,0]])
C=S.diag(1,1,-1);Q=S.diag(-1,1,1)
P=S.Matrix([[0,1,0],[0,0,1],[1,0,0]])
examples=[('identity',[S.eye(3)],3),('reflection',[C],2),('quarter turn',[R],1),('pole fixing extension',[R,C],1),('pole exchange extension',[R,Q],0),('antipodes',[-S.eye(3)],0),('tetrahedral rotations',[P,S.diag(1,-1,-1)],0)]
for name,gens,k in examples:
 stacked=S.Matrix.vstack(*(g-S.eye(3) for g in gens))
 check('Common fixed dimension: '+name,3-stacked.rank()==k,'Invariant metric space H^'+str(k))
check('Cylinder circumference one',S.simplify(2*S.pi*rr/S.sqrt(4*S.pi**2*rr**2))==1,'No dependence on radius')
check('Exponential pullback factor',S.simplify((2*S.pi*rr)**2/(4*S.pi**2*rr**2))==1,'z=exp(2 pi i w) gives |dw|^2')
h=S.symbols('h',positive=True)
check('Annulus double area',S.simplify(2*h/(2*h))==1,'Periods 1 and 2 i h')
check('Annulus quotient area',S.simplify(h/(2*h))==S.Rational(1,2),'No accidental area-one quotient convention')
check('Annulus unit circumference scale',S.simplify(S.sqrt(1/(2*h))*S.sqrt(2*h))==1,'Multiplying metric by 2h restores unit circumference')
u=S.symbols('u',positive=True)
check('Square-root strict improvement',S.simplify((1+u**2)/(2*u)-1-(u-1)**2/(2*u))==0,'u=sqrt(|a|) lies strictly between 0 and 1')
for genus,boundary in [(0,1),(0,2),(0,3),(1,1),(2,3)]:
 G=2*genus+boundary-1
 check('Double genus '+str((genus,boundary)),2-2*G==2*(2-2*genus-boundary),'G='+str(G))
result=dict(checks=checks,total=len(checks),limitations='Exact finite-dimensional examples only; analytic theorems use the cited proofs.')
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(dict(total=len(checks),passed=len(checks))))
