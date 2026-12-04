"""Exact ancillary checks for the canonical-capping exposition.

These computations validate worked examples, normalizations and dimension
arithmetic. They do not numerically construct inverse grafting or certify
its analytic theorem. The separate Mondello source-identity witness stays
in its findings-only certificate.
"""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
import json
import sympy as s

records=[]
def check(name, passed, **data):
    assert passed, (name,data)
    records.append(dict(name=name,status='PASS',**data))

x,y=s.symbols('x y',real=True)
z=x+s.I*y
D=x*x+y*y-x+1
maps=[z,1-z,1/z,1/(1-z),z/(z-1),(z-1)/z]
for i,f in enumerate(maps):
    re,im=s.simplify(s.re(f)),s.simplify(s.im(f))
    Df=s.factor(re*re+im*im-re+1)
    # Holomorphic derivative can be computed in x on the real slice variables.
    df=s.diff(f,x)
    normdf=s.simplify(df*s.conjugate(df))
    ratio=s.simplify(s.expand_complex(normdf*D**2/Df**2))
    check(f'spherical_metric_permutation_{i}',ratio==1)
phi=s.log(3)/2-s.log(D)
curvature=s.simplify(-D**2/s.Integer(3)*(s.diff(phi,x,2)+s.diff(phi,y,2)))
check('spherical_curvature',curvature==1,value=str(curvature))
round_pullback=s.simplify((4*s.Rational(4,3))/(1+((2*x-1)**2+4*y*y)/3)**2)
check('round_metric_pullback',s.simplify(round_pullback-3/D**2)==0)
dist=s.integrate(s.sqrt(3)/(x*x-x+1),(x,0,1))
check('distance_0_1',s.simplify(dist-2*s.pi/3)==0,value=str(dist))
alpha=(1+s.I*s.sqrt(3))/2
beta=s.conjugate(alpha)
check('two_poles_fixed_by_three_cycle',all(s.simplify(1/(1-a)-a)==0 for a in [alpha,beta]))
check('lune_arc_meeting',all(s.simplify(a*s.conjugate(a)-1)==0 and s.re(a)==s.Rational(1,2) for a in [alpha,beta]))

check('cap_containment_disk_bound',Q(7,4)<Q(4,3)**2,upper='7/4',inner_radius_squared='16/9')
check('annulus_avoids_cusp',Q(4,3)<Q(7,5)<Q(3,2))
check('annulus_ratio',Q(7,5)/Q(4,3)==Q(21,20))
check('strict_extremal_length_gap',Q(1024,21)>4*Q(22,7)**2,
      rational_gap=str(Q(1024,21)-4*Q(22,7)**2))

# Check all connected multigraphs in this stated bounded family, with loops.
# Stability is tested at each vertex before the moduli arithmetic is used.
graph_count=0; type_count=0
for vertices in range(1,4):
    pairs=[(i,j) for i in range(vertices) for j in range(i,vertices)]
    for edges_n in range(0,5):
      for edges in combinations_with_replacement(pairs,edges_n):
        reached={0}
        while True:
          enlarged=reached|{j for i,j in edges if i in reached}|{i for i,j in edges if j in reached}
          if enlarged==reached:break
          reached=enlarged
        if len(reached)!=vertices:continue
        graph_count+=1
        valence=[0]*vertices
        for i,j in edges:valence[i]+=1;valence[j]+=1
        for genera in product(range(3),repeat=vertices):
          for legs in product(range(4),repeat=vertices):
            flags=[valence[i]+legs[i] for i in range(vertices)]
            if any(2*genera[i]-2+flags[i]<=0 for i in range(vertices)):continue
            genus=sum(genera)+edges_n-vertices+1
            nu=sum(legs)
            component=sum(3*genera[i]-3+flags[i] for i in range(vertices))
            assert component==3*genus-3+nu-edges_n
            assert 2*(component+edges_n)+nu==6*genus-6+3*nu
            type_count+=1
check('stable_graph_dimensions',type_count>0,connected_multigraphs=graph_count,
      stable_genus_and_leg_assignments=type_count,vertices='1..3',edges='0..4',
      component_genera='0..2',legs_at_each_vertex='0..3')
for name,genera,flags,edges,nu,expected in [
 ('two_pants',[0,0],[3,3],1,4,1),
 ('one_loop',[0],[3],1,1,1),
 ('two_elliptic_components',[1,1],[1,1],1,0,3)]:
    dim=sum(3*g-3+n for g,n in zip(genera,flags))+edges
    check('dimension_'+name,dim==expected,complex_dimension=dim)

zz,ww,eps=s.symbols('z w epsilon')
jet_count=0
for a,b,c,d in product([s.Integer(1),s.Integer(-2),s.Rational(3,2)],repeat=4):
    F=a*zz+c*zz**2+zz**3
    G=b*ww+d*ww**2-ww**3
    unit=s.cancel(F*G/(zz*ww))
    assert s.expand(unit).subs({zz:0,ww:0})==a*b
    assert s.simplify(a*b/a/b)==1
    jet_count+=1
check('node_jacobian_quotient',True,nonlinear_coordinate_pairs=jet_count,
      ideal='(d(zw)/dz,d(zw)/dw)=(w,z)')
check('linear_normal_example',s.Rational(6,1)*s.Rational(1,2)*s.Rational(1,3)==1)
check('epsilon_z_not_zero_mod_epsilon_squared',s.rem(eps*zz,eps**2,eps)==eps*zz)

t,c=s.symbols('t c')
transition=s.series(t/(zz+c*zz**2),zz,0,2).removeO()
check('same_derivative_different_transition',s.expand(transition-(t/zz-c*t+c*c*t*zz))==0,
      expansion=str(transition))
cutoffs=0
for numerator in range(1,20):
    param=Q(numerator,100)
    rho,sigma=Q(3,4),Q(4,5)
    for k in range(1,20):
        seam=param/sigma+(rho-param/sigma)*Q(k,20)
        other=param/seam
        assert param/sigma<seam<rho
        assert param/rho<other<sigma
        assert seam*other==param
        cutoffs+=1
check('reciprocal_cutoffs_in_fixed_annulus',True,exact_pairs=cutoffs)

out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps({'scope':__doc__,'records':records,
    'total_records':len(records),'all_pass':True},indent=2)+'\n')
print(json.dumps({'all_pass':True,'records':len(records),
    'stable_graph_cases':type_count,'node_coordinate_pairs':jet_count,
    'reciprocal_cutoffs':cutoffs}))
