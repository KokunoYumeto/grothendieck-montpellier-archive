"""Independent exact checks for unit 027; not a substitute for analytic proofs.

Written by the independent maps reviewer, without reusing the writer's program.
Only coordinate, normalization, finite-topology and explicit-example claims are
certified here. The full compactness, PDE and extremal arguments are read and
checked in the accompanying audit.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
import sympy as s

records = []

def check(name, condition, evidence):
    assert condition, name
    records.append({"check": name, "status": "PASS", "evidence": evidence})

def zero(expr):
    return s.simplify(s.expand_complex(expr) if expr.has(s.conjugate) else expr) == 0

# Injectivity is supplied by the displayed factorization, not inferred from a
# finite sample. The grid separately checks its exact arithmetic implementation.
points = [(F(a, 5), F(b, 5)) for a in range(-4, 5) for b in range(-4, 5)
          if a*a+b*b < 25]
def mul(z, w):
    return (z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0])
def add(z, w):
    return (z[0]+w[0], z[1]+w[1])
def image(z, e, r):
    q=mul(z,z)
    return (r*(z[0]+e*q[0]),r*(z[1]+e*q[1]))
cases=0
for e in [F(-2,5),F(0),F(1,3)]:
    r=F(3,5)
    assert 2*abs(e)<1 and r*(1+abs(e))<1
    for z,w in combinations(points,2):
        assert image(z,e,r)!=image(w,e,r)
        cases+=1
z,w,e,r=s.symbols('z w e r')
factor= r*(z+e*z*z-w-e*w*w)-r*(z-w)*(1+e*(z+w))
check('quadratic disk shadows',zero(factor),
      {'exact_distinct_image_pairs':cases,'points':len(points),
       'proof_bound':'|1+epsilon(z+w)| >= 1-2|epsilon| > 0',
       'shared_derivative':'r; the quadratic coefficient changes with epsilon'})

t,a2,a3,q=s.symbols('t a2 a3 q', nonzero=True)
ext=s.series((1+a2*t**2+a3*t**4)**s.Rational(-1,2)/t,t,0,4).removeO()
g=t+a2*t*t+a3*t**3
omitted=s.series(q*g/(q-g),t,0,3).removeO()
check('Koebe coefficient transformations',
      s.expand(ext).coeff(t,1)==-a2/2 and s.expand(omitted).coeff(t,2)==a2+1/q,
      {'exterior_odd_coefficient':str(s.expand(ext).coeff(t,1)),
       'omitted_value_second_coefficient':str(s.expand(omitted).coeff(t,2)),
       'consequence':'|1/q| <= |a2|+|a2+1/q| <= 4'})

theta,Y=s.symbols('theta Y', real=True)
L=s.Rational(3,2)
qa,b=s.symbols('qa b', real=True)
Va=-L*qa+s.exp(-Y)*(2*s.cos(theta)+3*s.sin(theta))+s.exp(-2*Y)*(-s.cos(2*theta)+4*s.sin(2*theta))
Vb=s.exp(-Y)*(5*s.cos(theta)-s.sin(theta))+s.exp(-2*Y)*(6*s.cos(2*theta)+2*s.sin(2*theta))
def cylinder_integral(f):
    return s.integrate(s.integrate(s.expand_trig(s.expand(f)),(theta,0,2*s.pi)),(Y,0,s.oo))
D=cylinder_integral(s.diff(Va,theta)*s.diff(Vb,theta)+s.diff(Va,Y)*s.diff(Vb,Y))
ha=-s.diff(Va,Y)/L
hb=b/(2*L**2)-s.diff(Vb,Y)/L
Ecap=cylinder_integral(s.diff(ha,theta)*s.diff(hb,theta)+s.diff(ha,Y)*s.diff(hb,Y))
B=s.integrate(s.expand_trig(s.expand((L*Va*hb).subs(Y,0))),(theta,0,2*s.pi))
check('polarized half-cylinder Green normalization',
      D==11*s.pi and Ecap==s.Rational(92,9)*s.pi and zero(D-B-s.pi*b*qa),
      {'cap_D':str(D),'cap_h_Dirichlet':str(Ecap),'D_minus_seam_pairing':str(s.simplify(D-B)),
       'scope':'Two independent Fourier modes; cap identity and pi coefficient only, not a global glued solution.'})

y=s.symbols('y', real=True)
u=-s.log(s.cos(y))
check('seam second jet',s.diff(u,y).subs(y,0)==0 and s.diff(u,y,2).subs(y,0)==1,
      {'hyperbolic_first_normal_derivative':0,'hyperbolic_second_normal_derivative':1,'flat_second_normal_derivative':0})

v=s.symbols('v', positive=True)
primitive=s.atan(s.sinh(v))
height=s.atan(1/s.sinh(s.pi*v))
check('collar height and small-boundary collapse',
      zero(s.diff(primitive,v)-1/s.cosh(v)) and s.limit(height,v,0,dir='+')==s.pi/2,
      {'primitive':'atan(sinh(v))','sqrt_x_times_radius_loss_limit':'pi/2',
       'geometric_hypothesis':'The boundary geodesics used are pairwise disjoint.'})

x,R,eps,kappa=s.symbols('x R eps kappa', positive=True)
ell=2*s.pi*s.sqrt(x)
modulus=s.log(R/eps)/(2*s.pi)
annular_area=s.expand(ell**2*modulus)
check('area-defect coefficient',zero(annular_area-2*s.pi*x*s.log(R/eps)),
      {'annular_lower_area':'2*pi*x*log(R/epsilon)',
       'core_area':'2*pi*kappa','after_common_division':'H(x)-x.F(x) <= kappa'})
flat_regularized=s.simplify(x*s.log(R/eps)+x*s.log(eps))
check('flat cap counterterm',zero(flat_regularized-x*s.log(R)),
      {'regularized_flat_area_divided_by_2pi':str(flat_regularized)})
lam,logr=s.symbols('lam logr', positive=True)
check('action squared-length normalization',zero((2*lam*logr)/(2*lam)-logr),
      {'input':'dS/dlambda = 2*lambda*log(r)','output':'dS/d(lambda^2) = log(r)'})

topologies=0
for genus in range(5):
    for inactive in range(7):
        for active in range(1,7):
            if 2*genus-2+inactive+active<=0:continue
            doubled_genus=2*genus+active-1
            doubled_chi=2-2*doubled_genus-2*inactive
            assert doubled_chi==2*(2-2*genus-inactive-active)<0
            topologies+=1
check('finite-type double with inactive punctures',True,
      {'stable_types_checked':topologies,'double_genus':'2*g+n-1','double_punctures':'2*m',
       'identity':'chi(double)=2*(2-2*g-m-n)<0',
       'scope':'Keeps inactive punctures in the extremal proof, including the one-active three-marked sphere.'})

w,a=s.symbols('w a',nonzero=True)
branched=(-a/z**2).subs(z,w*w)*(2*w)**2
a0,a1,ai,r0,r1,ri=s.symbols('a0 a1 ai r0 r1 ri',positive=True)
up=4*a0*s.log(s.sqrt(r0))+2*a1*s.log(r1/2)+4*ai*s.log(s.sqrt(ri))
down=2*(a0*s.log(r0)+a1*s.log(r1)+ai*s.log(ri))-2*a1*s.log(2)
check('exceptional double-cover normalization',
      zero(branched+4*a/w**2) and zero(s.expand_log(up-down,force=True)),
      {'branch_residue_multiplier':4,'branch_radius':'R_up^2 = R_down',
       'unbranched_radius':'R_up = R_down/2',
       'weighted_sum':'2*sum(a_i log R_i)-2*a_1 log 2'})

coords=s.Matrix([s.Rational(1,3),s.Rational(-2,5),s.Rational(7,4)])
weights=s.Matrix([2,0,3]); shift=s.Matrix([s.log(2),s.log(3),s.log(5)])
check('tangent-frame covariance',
      zero(weights.dot(coords+shift)-weights.dot(coords)-weights.dot(shift)),
      {'transformation':'F -> F+c; H(a) -> H(a)+a.c; K -> K+c',
       'scope':'Fixed frame translation does not alter DF, the support gap or weighted inequalities.'})

q1=1/(z*z*(z-1))
slit=4*w/(1+w)**2
pull=s.factor(q1.subs(z,slit)*s.diff(slit,w)**2)
check('one-weight slit domain',zero(pull+1/w**2) and s.diff(slit,w).subs(w,0)==4,
      {'pullback':str(pull),'radius':4,'support':'H(a,0,0)=a log 4'})

q2=-1/(z*z*(z-1)**2);half=w/(1+w)
pull=s.factor(q2.subs(z,half)*s.diff(half,w)**2)
sx,sy=s.symbols('sx sy',real=True)
half_re=s.re(half.subs(w,sx+s.I*sy)).expand(complex=True)
identity=s.Rational(1,2)-half_re-(1-sx*sx-sy*sy)/(2*((1+sx)**2+sy**2))
check('two-weight half-planes',zero(pull+1/w**2) and zero(identity),
      {'pullback':str(pull),'radii':[1,1],'support':'H(1,1,0)=0',
       'strict_finite_constraint':'r0*r1<1'})

q3=-(z*z-z+1)/(z*z*(z-1)**2)
tt=s.symbols('tt',real=True)
vertical=s.factor(-q3.subs(z,s.Rational(1,2)+s.I*tt))
circle=(1+s.I*tt)/(1-s.I*tt)
circle_tangent=s.diff(circle,tt)*(1+tt*tt)/2
circle_value=s.factor(q3.subs(z,circle)*circle_tangent**2)
check('orange critical-arc tangent values',
      zero(vertical-(s.Rational(3,4)-tt*tt)/(s.Rational(1,4)+tt*tt)**2)
      and zero(circle_value-(3*tt*tt-1)/(4*tt*tt)),
      {'vertical':str(vertical),'unit_circle_rational_angle':str(circle_value),
       'circle_value_in_angle':'(1-2 cos(theta))/(2(1-cos(theta)))'})

alpha=(1+s.I*s.sqrt(3))/2; beta=s.conjugate(alpha)
m=(z-alpha)/(z-beta)
logder=s.simplify((s.diff(m,z)/m).subs(z,0))
v0=s.I;vd=s.Rational(3,2)*v0*logder
Ud=s.simplify(2*s.I*vd/(v0+s.I)**2)
check('orange sector radius',zero(logder-s.I*s.sqrt(3)) and zero(Ud*s.conjugate(Ud)-s.Rational(27,16)),
      {'sector_exponent':'3/2','m_log_derivative':str(logder),'U_derivative':str(Ud),
       'radius_squared':'16/27','radius':'4/(3*sqrt(3))'})

maps=[z,1-z,1/z,1/(1-z),(z-1)/z,z/(z-1)]
jet_records=[]
for f in maps:
    for mark in [0,1,s.oo]:
        local=f.subs(z,1/t if mark==s.oo else mark+t)
        target=s.limit(local,t,0)
        out=1/local if target in [s.oo,-s.oo,s.zoo] else local-target
        derivative=s.limit(out/t,t,0)
        assert derivative in [s.Integer(-1),s.Integer(1)]
        jet_records.append(str(derivative))
check('three-mark symmetry preserves tangent modulus',len(jet_records)==18,
      {'all_18_local_derivatives':jet_records,'maps':'The six Mobius permutations of 0,1,infinity.'})
check('individual bounds do not determine the domain',2<4 and 2*2>1 and s.Rational(16,27)<1,
      {'pair':[2,2],'separate_upper_bounds':[4,4],'violated_product_bound':1,
       'orange_equal_radius_squared':'16/27 < 1'})

out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps({'unit':'027','reviewer':'maps_writer','status':'PASS',
                          'records':records},indent=2)+'\n')
print(json.dumps({'status':'PASS','records':len(records),'output':str(out)}))
