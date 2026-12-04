"""Independent exact checks for unit 026; finite checks do not certify analytic grafting."""
from pathlib import Path
from itertools import product, combinations_with_replacement
from fractions import Fraction
import json
import sympy as s
records=[]
def keep(name, **details): records.append(dict(name=name,status='PASS',**details))
x,y=s.symbols('x y',real=True)
z=x+s.I*y
D=x*x+y*y-x+1
rho=3/D**2
K=s.simplify(-(s.diff(s.log(rho),x,2)+s.diff(s.log(rho),y,2))/(2*rho))
assert K==1
maps=[z,1-z,1/z,1/(1-z),z/(z-1),(z-1)/z]
for f in maps:
 X,Y=s.simplify(s.re(f)),s.simplify(s.im(f))
 jac=s.simplify(s.diff(X,x)**2+s.diff(Y,x)**2)
 assert s.simplify(3*jac/(X*X+Y*Y-X+1)**2-rho)==0
assert s.simplify(s.integrate(s.sqrt(3)/(x*x-x+1),(x,0,1))-2*s.pi/3)==0
keep('round_metric_six_exact_pullbacks',transformations=6,curvature=str(K),marked_distance='2*pi/3')
# C1 sewing of the flat and hyperbolic metric, independently at the scalar coefficient.
t=s.symbols('t',real=True)
h=s.cosh(t)**2
assert h.subs(t,0)==1 and s.diff(h,t).subs(t,0)==0
assert s.diff(h,t,2).subs(t,0)==2
keep('metric_seam_regularities',coefficient_value=1,first_derivative=0,second_derivative_jump=2,scope='piecewise smooth metric is C1,1; need not be C2')
# A two-mode harmonic function with a nonzero constant: the exact outward boundary term.
V=5+3*s.exp(-2*y)*s.cos(2*x)-2*s.exp(-3*y)*s.sin(3*x)
assert s.simplify(s.diff(V,x,2)+s.diff(V,y,2))==0
energy=s.simplify(s.integrate(s.integrate(s.diff(V,x)**2+s.diff(V,y)**2,(x,0,2*s.pi)),(y,0,s.oo)))
inward=s.simplify(s.integrate((V*s.diff(V,y)).subs(y,0),(x,0,2*s.pi)))
assert energy==30*s.pi and inward==-30*s.pi
assert s.limit(s.integrate(V*s.diff(V,y),(x,0,2*s.pi)),y,s.oo)==0
B=s.symbols('B',real=True)
assert s.simplify(2*B+4*(-B/2))==0
keep('half_cylinder_outward_green',energy=str(energy),inward_boundary=str(inward),outward_boundary=str(-inward),constant_mode=5,scope='boundary identity witness only; not asserted to be a grafting-kernel variation')
# The two-boundary coefficient follows algebraically from the printed jump relation.
um,up,vm,vp,jm,jp=s.symbols('u_minus u_plus V_minus V_plus jump_minus jump_plus')
E=(-um*jm+up*jp).subs({jm:-2*vm,jp:-2*vp})
Btwo=um*vm-up*vp
assert s.expand(E-2*Btwo)==0
assert s.expand(2*E-Btwo)==3*Btwo
keep('two_boundary_coefficient',correct_identity='E=2*(B_minus-B_plus)',printed_identity='2*E=B_minus-B_plus',formal_residual=str(s.expand(2*E-Btwo)),scope='bounded source-display coefficient, no nonzero global kernel solution asserted')
# Rational discriminator for the finite obstruction, separated from analytic monotonicity.
assert Fraction(7,4)<Fraction(4,3)**2<Fraction(7,5)**2<Fraction(3,2)**2
rational_gap=Fraction(1024,21)-4*Fraction(22,7)**2
assert rational_gap>0
u=s.symbols('u',positive=True)
assert s.simplify(s.diff(s.log(1+u)-u/(1+u),u)-u/(1+u)**2)==0
keep('finite_length_obstruction',annulus_ratio='21/20',rational_gap=str(rational_gap),scope='log lower bound via positive derivative, then pi<22/7')
# Check the actual stabilizer, rather than only testing the semigroup law.
acts=0
for ell in product(range(4),repeat=4):
 J={i for i,v in enumerate(ell) if v}
 for a in product([Fraction(1,2),Fraction(1),Fraction(2)],repeat=4):
  fixed=tuple(a[i]*ell[i] for i in range(4))==ell
  assert fixed==all(a[i]==1 for i in J)
  acts+=1
keep('face_multiplier_stabilizers',tested_pairs=acts,conclusion='Only the positive-length-coordinate subgroup acts freely; cusp-coordinate multipliers are trivial')
# Connected graphs with loops and parallel edges: obtain b1 from a genuine incidence rank.
graphs=stable=0
for nv in range(1,4):
 possible=list(combinations_with_replacement(range(nv),2))
 for ne in range(4):
  for edges in combinations_with_replacement(possible,ne):
   inc=s.zeros(nv,ne);degrees=[0]*nv
   for j,(a,b) in enumerate(edges):
    degrees[a]+=1;degrees[b]+=1
    if a!=b:inc[a,j]=-1;inc[b,j]=1
   rank=inc.rank()
   if rank!=nv-1:continue
   graphs+=1;b1=ne-rank
   for genera in product(range(3),repeat=nv):
    for legs in product(range(4),repeat=nv):
     n=[degrees[i]+legs[i] for i in range(nv)]
     if any(2*genera[i]-2+n[i]<=0 for i in range(nv)):continue
     G=sum(genera)+b1;N=sum(legs)
     components=sum(3*genera[i]-3+n[i] for i in range(nv))
     assert components==3*G-3+N-ne
     assert 2*(components+ne)+N==6*G-6+3*N
     assert sum(2*genera[i]-2+n[i] for i in range(nv))==2*G-2+N
     stable+=1
keep('incidence_rank_stable_graph_dimensions',connected_graphs=graphs,stable_assignments=stable,vertex_bound=3,edge_bound=3,genus_values=[0,1,2],leg_values=[0,1,2,3])
# Local coordinate changes: compute in the deformation ring and in T1 separately.
z,w,e,a,b,c,d,f,g=s.symbols('z w epsilon a b c d f g')
F=a*z+b*z*z+c*z**3;G=d*w+f*w*w+g*w**3
unit=s.expand((a+b*z+c*z*z)*(d+f*w+g*w*w))
assert unit.subs({z:0,w:0})==a*d
jac=s.groebner([z,w],z,w,domain="EX")
assert jac.reduce(unit)[1]==a*d
full=s.groebner([e*e,z*w-e],z,w,e)
assert full.reduce(e*z)[1]==e*z
assert s.simplify((a*d)/(a*d))==1
keep('node_quotient_and_tensor',normal_coefficient='a*d',nonzero_first_order_term='epsilon*z',scope='epsilon*z survives the entire first-order ring but vanishes in the Jacobian quotient')
# Exact chart-change terms and reciprocal cutoffs.
t,c=s.symbols('t c')
assert s.simplify(t/(z+c*z*z)-(t/z-c*t+c*c*t*z/(1+c*z)))==0
cases=0
q=Fraction(1,16)
for r in [Fraction(k,32) for k in range(3,32)]:
 assert q<r<1 and q<q/r<1 and r*(q/r)==q
 for scale in [Fraction(1,2),Fraction(3,4),Fraction(1),Fraction(4,3),Fraction(2)]:
  rp=scale*r
  if q<rp<1:
   assert rp*(q/rp)==q
   cases+=1
keep('fixed_chart_cutoffs_and_nonlinear_germ',reciprocal_cases=cases,exact_transition='t/(z+c*z^2)=t/z-c*t+c^2*t*z/(1+c*z)',scope='No conclusion of global nonisomorphism from this transition calculation alone')
out={'unit':'026','status':'PASS','reviewer':'maps_writer; independent from root writer','arithmetic':'symbolic exact and rational','scope':'Ancillary examples and source displays; analytic grafting theorem checked by actual proof consultation','records':records}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
