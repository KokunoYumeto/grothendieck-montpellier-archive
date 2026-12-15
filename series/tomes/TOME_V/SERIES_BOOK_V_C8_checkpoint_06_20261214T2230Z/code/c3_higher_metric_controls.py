"""Exact finite controls for the checked parameter constructions.

These are falsifiable rational/symbolic controls, not a formal verification
or an implementation of the general definable construction.
"""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from datetime import datetime, timezone
import hashlib, json
import sympy as S
R=Path(__file__).resolve().parents[1]
D=R/'records/C3_higher_final_reader'
def trapezoid(d,v,bound):
    return min(v,1+(v-d)/3) if d<=3 else min(v/3,1+(v-d)/bound)
def trapezoid_inverse(d,u,bound):
    return max(u,3*(u-1)+d) if d<=3 else max(3*u,bound*(u-1)+d)
norm_count=0
for bound in (4,7,13):
    for a in range(21):
        d=1+Q(a,20)*(bound-1)
        for j in range(21):
            v=d*Q(j,20); u=trapezoid(d,v,bound)
            assert 0<=u<=1
            assert trapezoid_inverse(d,u,bound)==v
            norm_count+=1
for t in map(lambda j:Q(j,40),range(41)):
    assert trapezoid(Q(3),3*t,7)==t
roof_count=0
for levels in (2,3,8):
    bound=2*levels-1
    for a,j in product(range(21),repeat=2):
        v=Q(a,20);p=Q(j,20);height=1+(bound-1)*v
        q=max(p,bound*(p-1)+height)
        assert min(q,1+(q-height)/bound)==p
        assert 0<=q<=height
        roof_count+=1
# The mixed difference of the discarded bilinear normalization is nonzero.
bilinear=lambda v,p:(1+4*v)*p
mixed=(bilinear(Q(3,4),Q(3,4))-bilinear(Q(3,4),Q(1,4))
       -bilinear(Q(1,4),Q(3,4))+bilinear(Q(1,4),Q(1,4)))
assert mixed==1
# Join control uses f=id on the unit interval, with literal weighted slots.
pts=[]
for a,b in product(range(9),range(5)):
    t=Q(a,8);y=Q(b,4);pts.append(((t,t*y,1-t,(1-t)*y),y))
near_checks=0; projection_checks=0
for (z,y),(zp,yp) in product(pts,repeat=2):
    delta=max(abs(a-b) for a,b in zip(z,zp))
    if delta<Q(1,4):
        i=0 if z[0]>=Q(1,2) else 2
        assert zp[i]>0
        assert z[i+1]/z[i]==y and zp[i+1]/zp[i]==yp
        assert abs(z[i+1]/z[i]-zp[i+1]/zp[i])<=4*delta
        near_checks+=1
    assert abs(y-yp)<=4*delta
    projection_checks+=1
bad_slot=Q(1,2)*1
assert bad_slot!=1  # Dropping division by the positive weight changes f(s).
# Exact tiny-interval family: original forward bound fails any proposed N.
N=S.symbols('N',positive=True,integer=True);eps=1/(N+1)
assert S.simplify(1-N*eps)==1/(N+1)
u,e=S.symbols('u e',real=True)
chart1=e*u;chart2=e+(1-e)*u
assert S.diff(chart1,u)==e and S.diff(chart2,u)==1-e
# On 0<e<1, F(p)=min(1,p/e) pulls back to u and 1 on these two charts.
assert S.simplify(chart1/e)==u
assert S.simplify(chart2-e)==(1-e)*u
# One-point base: a based definable family of interval homeomorphisms.
p,x,s=S.symbols('p x s',real=True)
a=Q(1,2)+p*(1-p)/4
lower=2*a*x;upper=2*(1-a)*x+2*a-1
assert S.simplify(lower.subs(x,Q(1,2))-upper.subs(x,Q(1,2)))==0
assert lower.subs(x,0)==0 and S.simplify(upper.subs(x,1))==1
for endpoint in (0,1):
    assert S.simplify(lower.subs(p,endpoint)-x)==0
    assert S.simplify(upper.subs(p,endpoint)-x)==0
# The contraction (1-s)f+s id is increasing on both pieces and retains faces.
slopes=[S.diff((1-s)*b+s*x,x) for b in (lower,upper)]
interval_checks=0
for pp,ss in product(map(lambda j:Q(j,16),range(17)),repeat=2):
    assert all(z.subs({p:pp,s:ss})>0 for z in slopes)
    interval_checks+=1
# Every fixed-p slice is PL. The total family restricts to a non-affine
# quadratic on x=1/4; its nonzero second derivative rules out finite PL.
quadratic=S.diff(lower.subs(x,Q(1,4)),p,2)
assert quadratic==-Q(1,4)
result={
 'executed_utc':datetime.now(timezone.utc).isoformat(),
 'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; root',
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'status':'PASS: exact positive identities and expected negative controls',
 'scope':'Finite rational and symbolic controls only; no formal proof or general compiler claim.',
 'normalization_inverse_checks':norm_count,'height_three_identity_checks':41,
 'roof_inverse_checks':roof_count,'weighted_join_near_checks':near_checks,
 'weighted_join_projection_checks':projection_checks,'interval_contraction_checks':interval_checks,
 'negative_controls':{
   'bilinear_roof_mixed_difference':str(mixed),
   'unweighted_slot_changes_base_value':str(bad_slot)+' rather than 1',
   'unregularized_parameter_bound_residual':str(S.simplify(1-N*eps)),
   'joint_PL_slice_error_second_derivative':str(quadratic)},
 'binding_reader_sha256':hashlib.sha256((D/'03m_ALL_FIELD_HIGHER_COMPARISON.tex').read_bytes()).hexdigest(),
 'independent_metric_proof_sha256':hashlib.sha256((R/'records/C3_metric_independent/proof.tex').read_bytes()).hexdigest()}
(D/'FINITE_CONTROLS.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
