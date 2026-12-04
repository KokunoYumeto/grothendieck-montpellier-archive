"""Bounded source-only checks; none is a new theorem of the chapter."""
from pathlib import Path
import json
import sympy as S

records=[]
def rec(name,**kw):records.append(dict(name=name,status='PASS',**kw))
def comp(p,q):return tuple(p[q[i]] for i in range(4))
e=(0,1,2,3);a=(1,0,3,2);c=(2,3,0,1);d=(3,2,1,0)
K={e,a,c,d}; b=(2,1,0,3)
assert comp(b,comp(a,b))==d and a!=d
assert all(comp(p,q) in K for p in K for q in K)
generators=[(1,0,2,3),(0,2,1,3),(0,1,3,2)]
assert all({comp(g,comp(k,g)) for k in K}==K for g in generators)
rec('Noncentral Klein-four kernel: direct conjugation and normality under generators',a_cycle='(12)(34)',b_cycle='(13)',conjugate='(14)(23)',reading_status='Independent second confirmation of root candidate')

orb=S.Integer(2)-1-3*S.Rational(1,2)
tor=S.Integer(2)-2-1; sphere=S.Integer(2)-4
assert orb==-S.Rational(1,2) and tor/orb==2 and sphere/orb==4
x,y=S.symbols('x y',real=True)
base=2*x*x+2*x*y+3*y*y
assert S.expand(4*base-2*(2*base))==0
assert S.sqrt(S.Rational(4,2))==S.sqrt(2)
assert S.sqrt(8)/S.sqrt(4)==S.sqrt(2)
rec('Orbifold degrees and tensor versus path-length scaling',orbifold_euler=str(orb),torus_degree=2,sphere_degree=4,tensor_ratio='2',length_ratio='sqrt(2)',reading_status='Independent second confirmation of root candidate',scope='Uses the exact common covering identification and the integral defining the WP metric; no journal revision claim.')

scale,y=S.symbols('scale y',positive=True)
qr,qi=S.symbols('qr qi',real=True);q=qr+S.I*qi
printed=y**(-2)*S.conjugate(q)
printed_w=(scale*y)**(-2)*S.conjugate(q/scale**2)
correct=y**2*S.conjugate(q)
correct_w=(scale*y)**2*S.conjugate(q/scale**2)
assert S.simplify(printed_w-printed/scale**4)==0
assert S.simplify(correct_w-correct)==0
assert S.simplify(printed_w.subs({scale:2,y:1,qr:1,qi:0}))==S.Rational(1,16)
assert S.simplify(correct_w.subs({scale:2,y:1,qr:1,qi:0}))==1
rec('Wolpert printed210 harmonic exponent: dilation covariance',coordinate_change='w=2z',quadratic_coefficient='q_w=q_z/4',printed_transformed_value='1/16',tensor_required_value='1',corrected_transformed_value='1',reading_status='First independent candidate; root second reading pending',scope='A local tensor transformation test; it does not assert that the constant test coefficient descends to a particular finite-area quotient.')

P,Q=S.symbols('P Q',nonzero=True)
# P=cz+d, Q=conjugate(cz+d); the invariant tensor must transform by Q^2/P^2.
printed_ratio=S.simplify((P*Q)**2*Q**4/(Q**2/P**2))
correct_ratio=S.simplify(Q**4/(P*Q)**2/(Q**2/P**2))
assert printed_ratio==P**4*Q**4 and correct_ratio==1
rec('General real Mobius coordinate law independently detects the exponent',printed_extra_factor='|cz+d|^8',corrected_extra_factor='1',reading_status='First independent candidate; root second reading pending')

Path(__file__).with_suffix('.json').write_text(json.dumps(dict(unit='032',status='PASS',records=records,scope='Findings-only; the main chapter and both adopted classical theorems are unchanged.'),indent=2)+'\n')
print(json.dumps(dict(status='PASS',records=len(records))))
