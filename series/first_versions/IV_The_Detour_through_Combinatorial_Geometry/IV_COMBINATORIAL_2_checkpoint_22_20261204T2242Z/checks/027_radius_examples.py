"""Exact ancillary formulas for unit 027; not a computational proof of its analytic theorems."""
from pathlib import Path
import hashlib, json
import sympy as s

records=[]
def check(name, condition, **detail):
    good=bool(condition)
    records.append({'name':name,'pass':good,**detail})
    if not good:raise AssertionError(name)
def zero(expr):return s.simplify(expr)==0
u,v,z,t,eps,r,a2,w=s.symbols('u v z t eps r a2 w')
I=s.I
f=lambda q:r*(q+eps*q*q)
check('same-shadow difference factorization',zero(f(u)-f(v)-r*(u-v)*(1+eps*(u+v))))
check('same-shadow normalized derivative and shape coefficient',zero(s.diff(f(u),u).subs(u,0)-r) and zero(s.diff(f(u),u,2).subs(u,0)-2*r*eps))
parameters=[s.Rational(a,10)+I*s.Rational(b,10) for a in range(-4,5) for b in range(-4,5) if a*a+b*b<25]
check('distinct analytic perturbation parameters in the strict injectivity disk',len(set(parameters))==len(parameters) and all(s.simplify(q*s.conjugate(q))<s.Rational(1,4) for q in parameters),parameters=len(parameters),fixed_radius='1/3',uniform_image_bound='r(1+|epsilon|)<1/2')
g=u+a2*u*u
omitted=s.series(w*g/(w-g),u,0,3).removeO()
check('omitted-value second coefficient',zero(omitted-u-(a2+1/w)*u*u))
q1=lambda z:1/(z*z*(z-1))
f1=4*u/(1+u)**2
check('one-weight slit-domain pullback',zero(q1(f1)*s.diff(f1,u)**2+1/u**2))
check('one-weight conformal radius',s.diff(f1,u).subs(u,0)==4)
f2=u/(1+u)
q2=lambda z:-1/(z*z*(z-1)**2)
check('two-weight half-plane pullback',zero(q2(f2)*s.diff(f2,u)**2+1/u**2) and s.diff(f2,u).subs(u,0)==1)
t=s.symbols('t',real=True)
uc=(1+I*t)/(1-I*t)
check('two-weight separating boundary',zero(s.re(f2.subs(u,uc))-s.Rational(1,2)))
a=s.symbols('a')
check('ramified pullback quadruples a double-pole coefficient',zero((-a/z**2).subs(z,u*u)*(2*u)**2+4*a/u**2))
q3=lambda z:-(z*z-z+1)/(z*z*(z-1)**2)
alpha=(1+I*s.sqrt(3))/2; beta=s.conjugate(alpha)
check('three-weight simple zeros',zero(alpha*alpha-alpha+1) and zero(beta*beta-beta+1) and alpha!=beta)
residues=[s.limit(z*z*q3(z),z,0),s.limit((z-1)**2*q3(z),z,1),s.limit(t*t*q3(1/t)/t**4,t,0)]
check('three equal double-pole coefficients',residues==[-1,-1,-1],coefficients=[str(q) for q in residues])
zseg=s.Rational(1,2)+I*t
segment=s.simplify(q3(zseg)*I**2)
check('horizontal segment tangent value',zero(segment-(s.Rational(3,4)-t*t)/(s.Rational(1,4)+t*t)**2))
zarc=(1+I*t)/(1-I*t); c=(1-t*t)/(1+t*t)
arc=s.simplify(q3(zarc)*s.diff(zarc,t)**2)
check('horizontal circular arc tangent value',zero(arc-(1-2*c)/(2*(1-c))*(2/(1+t*t))**2))
m=(z-alpha)/(z-beta)
logm=s.simplify(s.diff(m,z).subs(z,0)/m.subs(z,0))
v0=I; dv0=s.Rational(3,2)*v0*logm
Uprime=s.simplify(2*I*dv0/(v0+I)**2)
check('sector map radius',zero(logm-I*s.sqrt(3)) and zero(Uprime*s.conjugate(Uprime)-s.Rational(27,16)),radius_squared='16/27',derivative=str(Uprime))
maps=[z,1-z,1/z,1/(1-z),z/(z-1),(z-1)/z]
changes=[]
for j,M in enumerate(maps):
 for name,Z in [('0',t),('1',1+t),('infinity',1/t)]:
  val=s.cancel(M.subs(z,Z));target=s.limit(val,t,0)
  local=1/val if target in (s.oo,-s.oo,s.zoo) else val-target
  derivative=s.limit(local/t,t,0)
  changes.append({'map':j,'source':name,'target':str(target),'derivative':str(derivative)})
  assert zero(derivative*s.conjugate(derivative)-1)
check('all marked-sphere coordinate derivative moduli',len(changes)==18,coordinate_changes=changes)
lam=s.symbols('lam',positive=True)
check('collar conformal-height primitive',zero(s.diff(s.atan(s.sinh(t)),t)-1/s.cosh(t)))
height=s.atan(1/s.sinh(s.pi*lam))
check('uniform small-length collapse coefficient',s.limit(height,lam,0,dir='+')==s.pi/2,meaning='lambda times the subtractive logarithmic-radius bound tends to pi/2')
x,R,rc,epsilon,kappa=s.symbols('x R rc epsilon kappa',positive=True)
lower=(2*s.pi*s.sqrt(x))**2*(s.log(R/epsilon)/(2*s.pi))
upper=2*s.pi*kappa+2*s.pi*x*s.log(rc/epsilon)
check('annulus-area normalization and divergent-log cancellation',zero(s.expand_log((upper-lower)/(2*s.pi),force=True)-(kappa+x*s.log(rc)-x*s.log(R))))
# Exact flat-cylinder energies. These harmonic examples check boundary signs and
# normalizations only; they are not claimed to solve a whole hyperbolic transmission problem.
q=s.symbols('q',real=True)
orth=[]
for j in range(1,4):
 for k in range(1,4):
  cc=s.integrate(s.cos(j*q)*s.cos(k*q),(q,0,2*s.pi))
  ss=s.integrate(s.sin(j*q)*s.sin(k*q),(q,0,2*s.pi))
  cs=s.integrate(s.cos(j*q)*s.sin(k*q),(q,0,2*s.pi))
  expected=s.pi if j==k else 0
  assert cc==ss==expected and cs==0
  orth.append((j,k))
check('flat-cylinder Fourier orthogonality',len(orth)==9,mode_pairs=9)
Aa=[s.Rational(2),s.Rational(-3,2),s.Rational(5,3)]
Ba=[s.Rational(1,2),s.Rational(4,3),s.Rational(-2)]
Ab=[s.Rational(-1),s.Rational(2,3),s.Rational(7,4)]
Bb=[s.Rational(3,2),s.Rational(-5,3),s.Rational(1,4)]
D=s.pi*sum(k*(Aa[k-1]*Ab[k-1]+Ba[k-1]*Bb[k-1]) for k in range(1,4))
Va=sum(Aa[k-1]*s.cos(k*q)+Ba[k-1]*s.sin(k*q) for k in range(1,4))
Vby=sum(-k*(Ab[k-1]*s.cos(k*q)+Bb[k-1]*s.sin(k*q)) for k in range(1,4))
B=s.integrate(Va*Vby,(q,0,2*s.pi))
check('cross-energy outward normal sign',zero(D+B),dirichlet_pairing=str(D),inward_boundary_pairing=str(B))
fa,b=s.symbols('fa b')
Vmean=-lam*fa; cb=b/(2*lam**2)
check('constant boundary mode produces pi times b DF a',zero(-cb*2*s.pi*lam*Vmean-s.pi*b*fa))
H,F,shift=s.symbols('H F shift')
check('coordinate change leaves area defect fixed',zero((H+x*shift)-x*(F+shift)-(H-x*F)))
check('coordinatewise-feasible radius pair violates coupled bound',2<4 and 2*2>1,example=[2,2],individual_upper_bound=4,joint_product_upper_bound=1)
check('orange radius exact comparison with one-weight bound',s.Rational(16,27)<16 and s.Rational(16,27)>0,orange_radius_squared='16/27')

out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps({'status':'PASS','scope':'Exact ancillary identities and examples; analytic theorems are established in prose and primary proofs, not by finite tests.','script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'records':records},indent=2)+'\n')
print(json.dumps({'status':'PASS','records':len(records),'shadow_parameters':len(parameters),'sphere_coordinate_changes':len(changes),'fourier_mode_pairs':len(orth)}))
