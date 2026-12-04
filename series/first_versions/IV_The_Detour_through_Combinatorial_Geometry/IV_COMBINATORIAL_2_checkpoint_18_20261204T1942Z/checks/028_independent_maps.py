"""Independent exact calculations for unit 028.

These certify finite and local algebra, not the normal-family, extremal,
harmonic-map or elliptic theorems. Those arguments are checked in the audit.
No implementation from the writer's certificate is imported.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import json
import sympy as s

records=[]
def record(name, condition, evidence):
    assert condition, name
    records.append(dict(check=name,status='PASS',evidence=evidence))
def zero(x): return s.simplify(x)==0

count=0
for n in range(1,5):
    for lengths in product(range(1,6),repeat=n):
        perimeter=sum(lengths)
        p=[F(v,perimeter) for v in lengths]
        q=sum(v*v for v in p)
        a=[v*v/q for v in p]
        assert sum(a)==1
        assert a==[F(v*v,sum(t*t for t in lengths)) for v in lengths]
        assert q==F(sum(v*v for v in lengths),perimeter*perimeter)
        count+=1
record('ordinary and squared length normalizations',count==780,
       {'positive_integer_tuples':count,'example_1_2_3':['1/14','4/14','9/14'],
        'identity':'T/P^2 = sum(p_i^2)/(4*pi^2)'})

L,a,R,eps=s.symbols('L a R eps',positive=True)
weighted=(2*s.pi*s.sqrt(a))**2*s.log(R)/(2*s.pi)
record('reduced-modulus circumference functional',zero(weighted-2*s.pi*a*s.log(R)),
       {'functional':'sum L_i^2 dotM_i = 2*pi*sum a_i log R_i'})

cost_cases=0
for denominator in range(2,12):
    for first in range(1,denominator):
        weights=[F(first,denominator),F(denominator-first,denominator)]
        for costs in product(range(7),repeat=2):
            total=sum(a*b for a,b in zip(weights,costs))
            for i in range(2): assert weights[i]*costs[i]<=total
            cost_cases+=1
record('positive-coefficient cost bound',cost_cases==2695,
       {'exact_nonnegative_pairs':cost_cases,
        'analytic_implication':'a_i(m)>=a_i/2 and sum a_j(m)B_j(m)<=C imply B_i(m)<=2C/a_i'})
m=s.symbols('m',positive=True)
record('vanishing coefficient cannot erase a divergent cost',zero((1/m)*m-1),
       {'example':'a_m=1/m, B_m=m, a_m*B_m=1',
        'proof_use':'Discard nonnegative costs; do not assume zero-index contributions vanish.'})

t=s.symbols('t',positive=True)
limits=[]
for vec in [(t,1,1),(t*t,t,1),(t,t,1),(t,t,t)]:
    total=sum(vec)
    limits.append([str(s.limit(v/total,t,s.oo)) for v in vec])
record('four divergent squared-length directions',
       limits==[['1','0','0'],['1','0','0'],['1/2','1/2','0'],['1/3','1/3','1/3']],
       {'limits':limits,'second_family_boundary_1':'2*pi*sqrt(t) diverges despite relative weight zero'})

z,u,v=s.symbols('z u v')
q1=1/(z*z*(z-1)); f=4*u/(1+u)**2
collision=s.factor(f-4*v/(1+v)**2)
record('slit-map pullback and injectivity factor',
       zero(q1.subs(z,f)*s.diff(f,u)**2+1/u**2)
       and zero(collision-4*(u-v)*(1-u*v)/((1+u)**2*(1+v)**2))
       and s.diff(f,u).subs(u,0)==4,
       {'pullback':'-du^2/u^2','injectivity':'u*v cannot equal 1 in the open bidisk','radius':4})

q2=-1/(z*z*(z-1)**2)
half0=u/(1+u);half1=1+u/(1-u)
pulls=[s.factor(q2.subs(z,g)*s.diff(g,u)**2) for g in [half0,half1]]
xx,yy=s.symbols('xx yy',real=True)
real0=s.simplify(s.re(half0.subs(u,xx+s.I*yy)).expand(complex=True))
real1=s.simplify(s.re(half1.subs(u,xx+s.I*yy)).expand(complex=True))
record('both half-plane maps and derivatives',
       all(zero(p+1/u**2) for p in pulls)
       and s.diff(half0,u).subs(u,0)==s.diff(half1,u).subs(u,0)==1
       and zero(s.Rational(1,2)-real0-(1-xx*xx-yy*yy)/(2*((1+xx)**2+yy*yy)))
       and zero(real1-s.Rational(1,2)-(1-xx*xx-yy*yy)/(2*((1-xx)**2+yy*yy))),
       {'radii':[1,1],'images':'Re z<1/2 and Re z>1/2'})

q3=-(z*z-z+1)/(z*z*(z-1)**2)
pole_tables=[]
for q in [q1,q2,q3]:
    pole_tables.append([str(s.limit(z*z*q,z,0)),str(s.limit((z-1)**2*q,z,1)),
                        str(s.limit((q.subs(z,1/u)/u**4)*u*u,u,0))])
inf_q2=s.cancel(q2.subs(z,1/u)/u**4)
record('sphere differential double-pole data',
       pole_tables==[['-1','0','0'],['-1','-1','0'],['-1','-1','-1']]
       and s.limit(inf_q2,u,0)==-1,
       {'double_poles':pole_tables,'two-weight_infinity':'regular, value -1 in coordinate 1/z'})

alpha=(1+s.I*s.sqrt(3))/2; beta=(1-s.I*s.sqrt(3))/2
M=(z-alpha)/(z-beta)
Mp=s.simplify(s.diff(M,z).subs(z,0))
Rorange=2/(s.Rational(3,2)*s.sqrt(3))
record('orange zeros and sector radius',
       zero(alpha*alpha-alpha+1) and zero(beta*beta-beta+1)
       and zero(Mp*s.conjugate(Mp)-3) and zero(Rorange-4/(3*s.sqrt(3))),
       {'sector_angle':'2*pi/3','sector_power':'3/2','half-plane_radius':2,
        'composite_derivative_modulus':'3*sqrt(3)/2','radius_squared':str(s.simplify(Rorange**2))})

dz,dzb,xi=s.symbols('dz dzb xi')
angular=s.expand(xi*((dz-dzb)/(2*s.I))**2)
record('angular-collapse Hopf coefficient',angular.coeff(dz,2)==-xi/4,
       {'coordinate':'d arg(w)=(dw/w-dbarw/barw)/(2i)',
        '2_0_part':'-xi*(dw/w)^2/4'})

P,q,p=s.symbols('P q p',positive=True)
T=P**2*q/(4*s.pi**2)
phi=-p*p/(4*s.pi**2)
record('perimeter-to-total-square differential conversion',
       zero(4*s.pi**2*phi/q+p*p/q)
       and zero((P**2/T)*phi+ p*p/q),
       {'Q_coefficient':'-p_i^2/q','Hopf':'4 H/T -> Q','Schwarzian':'2 S/T -> -Q'})

sqrtQ,alpha_i,lam=s.symbols('sqrtQ alpha_i lam',nonzero=True)
log_der=-s.I*sqrtQ/alpha_i
record('conditional WKB local coordinate',
       zero(-alpha_i**2*log_der**2-sqrtQ**2)
       and zero((lam/2-(-lam/2))/(s.I*alpha_i*lam)+s.I/alpha_i),
       {'logarithmic_derivative':'-i sqrt(Q)/alpha_i',
        'scope':'Local leading identity only; accessory asymptotics and global matching remain hypotheses.'})

x,y,c=s.symbols('x y c',real=True)
sigma=s.Function('sigma')(x,y)
sigma2=sigma+c
record('constant density normalization leaves tensor unchanged',
       all(zero(s.diff(sigma2,j)-s.diff(sigma,j)) for j in [x,y])
       and all(zero(s.diff(sigma2,j,k)-s.diff(sigma,j,k)) for j,k in product([x,y],repeat=2)),
       {'reason':'Multiplying a length density by a positive constant adds a constant to log(rho_m/rho).',
        'scope':'Differentiation identity, not a compactness proof.'})

b=s.Matrix([1,0,2]);shift=s.Matrix([s.log(2),s.log(3),s.log(5)])
X0=s.Matrix([2,3,4]);X=X0+t*b
record('frame-covariant potential recession',
       zero((shift.dot(X)-shift.dot(X0))/t-shift.dot(b)),
       {'shift_in_slope':str(shift.dot(b)),'identity':'Phi -> Phi+c.x; H(b) -> H(b)+c.b'})

toy=-s.log(1+t)
record('zero average slope does not imply finite potential limit',
       s.limit(toy/t,t,s.oo)==0 and s.limit(toy,t,s.oo)==-s.oo,
       {'example':'-log(1+t)','scope':'Elementary logical example, not identified with a canonical cap potential.'})

tex=Path(__file__).resolve().parents[1]/'chapters/028_large_lengths_and_strebel_disks.tex'
result=dict(auditor='maps_writer',unit='028',status='PASS',
            tex_sha256=hashlib.sha256(tex.read_bytes()).hexdigest(),
            records=records,record_count=len(records))
out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','records':len(records),'cost_pairs':cost_cases,'length_tuples':count}))
