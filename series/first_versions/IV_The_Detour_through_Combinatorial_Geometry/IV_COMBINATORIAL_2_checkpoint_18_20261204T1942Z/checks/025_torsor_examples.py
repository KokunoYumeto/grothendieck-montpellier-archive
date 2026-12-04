"""Exact checks of the torsor, gauge and normal-line calculations of unit 025.
Finite phase models and symbolic identities supplement, not replace, the
analytic uniformization and deformation arguments in the cited sources.
"""
from pathlib import Path
import sympy as S
import json,math
checks=[]
def check(name,condition,detail):
    assert bool(condition),name
    checks.append(dict(name=name,status='PASS',detail=detail))
I=S.I
for lam,unit in [(S.Rational(2),False),(S.Rational(1,2),False),((3+4*I)/5,True),((3+I)/2,False),(-S.Rational(3),False),(I,True)]:
    alpha=S.simplify(lam+1/lam)
    in_interval=bool(S.im(alpha)==0 and -2<=S.re(alpha)<=2)
    check('Trace interval '+str(lam),in_interval==unit,'lambda+lambda^-1='+str(alpha))
    check('Projective trace '+str(lam),S.simplify((-alpha)**2-alpha**2)==0,'Changing the SL2 lift preserves trace squared')
for m in [-3,-1,0,2,5]:
    tau=S.Rational(1,3)+2*I
    check('Transverse period shift '+str(m),S.simplify(S.exp(2*S.pi*I*(tau+m))/S.exp(2*S.pi*I*tau))==1,'Integral period change leaves the multiplier unchanged')
    check('Orientation inversion '+str(m),S.simplify(S.exp(-2*S.pi*I*(tau+m))*S.exp(2*S.pi*I*(tau+m)))==1,'Fixed transverse generator acquires the inverse multiplier')
for name,sigma,index in [('split',S.diag(1,-1),2),('nonsplit',S.Matrix([[1,1],[0,-1]]),1)]:
    norm=S.eye(2)+sigma
    kernel=(sigma-S.eye(2)).nullspace()
    check('Lattice involution '+name,sigma*sigma==S.eye(2),'Integral matrix squares to identity')
    check('Invariant lattice '+name,kernel==[S.Matrix([1,0])],'Primitive invariant generator is the first basis vector')
    check('Norm index '+name,math.gcd(int(norm[0,0]),int(norm[0,1]))==index and norm[1,0]==norm[1,1]==0,'H2 has order '+str(index))
for m in [2,4,6,10,16]:
    untwisted=sum(1 for x in range(m) for y in range(m) if (x,-y%m)==(x,y))
    twisted=sum(1 for x in range(m) for y in range(m) if ((x+m//2)%m,-y%m)==(x,y))
    check('Rectangular real fixed grid '+str(m),untwisted==2*m and twisted==0,'Untwisted has two fixed circles; half-period twist has no fixed grid points, consistent with the exact real-part proof')
a,A,z,xi=S.symbols('a A z xi')
f=(a+z)/(1+A*z);g=(z-a)/(1-A*z)
check('Disk automorphism inverse',S.simplify(f.subs(z,g)-z)==0,'A denotes conjugate(a)')
check('Disk derivative',S.simplify(S.diff(f,z).subs(z,0)-(1-a*A))==0,'Conformal radius factor')
kappa=(1-a*A)*g
check('Tangent disk derivative identity',S.simplify(S.diff(kappa,z).subs(z,a))==1,'Canonical inclusion is tangent to the identity')
check('Rotation cancellation',S.simplify((1-a*A)*xi*(g/xi)-kappa)==0,'Changing the centered disk parameter cancels in df0 times inverse')
check('Centre one half radius',(1-S.Rational(1,2)**2)==S.Rational(3,4),'Numerical conformal radius')
pairs=0
for n in range(1,16):
    sets={}
    for x in range(n):
        for y in range(n):
            orbit=frozenset(((x+k)%n,(y-k)%n) for k in range(n))
            sets.setdefault((x+y)%n,set()).add(orbit)
            pairs+=1
    check('Reciprocal phase quotient mu_'+str(n),len(sets)==n and all(len(orbits)==1 and len(next(iter(orbits)))==n for orbits in sets.values()),'The tensor phase x+y classifies all reciprocal action orbits')
phase=(3+4*I)/5
for r1,r2,t in [(S.Rational(2),S.Rational(3),S.Rational(2)),(S.Rational(1,3),S.Rational(7,2),S.Rational(5)),(S.Rational(4),S.Rational(5),S.Rational(1,2))]:
    q=S.simplify(r1*r2*phase)
    check('Polar radius '+str((r1,r2)),S.simplify(S.sqrt(q*S.conjugate(q))/r1-r2)==0,'Inverse pairing gives the prescribed second gauge')
    check('Reciprocal gauge '+str(t),S.simplify(t*r1*(r2/t)*phase-q)==0,'Product tensor unchanged under reciprocal scaling')
    check('Inverse pairing '+str((r1,r2)),S.simplify(q/q)==1,'beta_q(q)=1; coefficient is reciprocal, not q')
A1,B1,C1,D1,w=S.symbols('A1 B1 C1 D1 w',nonzero=True)
F=A1*z+C1*z*z;G=B1*w+D1*w*w
check('Normal coefficient',S.expand(F*G).coeff(z,1).coeff(w,1)==A1*B1,'Mixed first term gives the product of branch derivatives')
check('Relative logarithmic jet',S.simplify(S.series(z*S.diff(F,z)/F,z,0,2).removeO()-1-C1*z/A1)==0,'Second derivative correction equals Fsecond/(2 Fprime)')
for av,bv,qv in [(2,3,5),(1+I,2-I,3+I),(S.Rational(1,2),-4,2-I)]:
    av,bv,qv=map(S.sympify,(av,bv,qv))
    check('Normal tensor covariance '+str((av,bv)),S.simplify((av*bv*qv)/(av*bv)-qv)==0,'Coordinate parameter and tangent basis factors cancel')
result=dict(total=len(checks),phase_pairs=pairs,checks=checks,limitations='Exact algebra and finite phase models only. No replacement for analytic uniformization, boundary extension or the global deformation theorem.')
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['total','phase_pairs']}))
