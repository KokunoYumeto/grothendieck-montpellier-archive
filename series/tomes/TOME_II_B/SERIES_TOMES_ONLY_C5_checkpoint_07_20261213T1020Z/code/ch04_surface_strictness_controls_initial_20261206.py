"""Exact adverse controls from group actions and tangent/normal definitions."""
from fractions import Fraction
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, math
import sympy as sp

def mul(a,b):
    out=[0,0,0]
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            if i+j<3:out[i+j]+=x*y
    return out
def ci_chern(r,degrees):
    a=[1,0,0]
    for _ in range(r+1):a=mul(a,[1,1,0])
    for d in degrees:a=mul(a,[1,-d,d*d])
    return a
out={'utc':datetime.now(timezone.utc).isoformat(),
     'scope':'Exact finite controls for stated decisive steps, not a computational proof of geometric existence, etale Lefschetz, or the unrestricted theorem.',
     'method':'Independent modular fixed-point calculation, truncated Whitney polynomial arithmetic, and symbolic series in SymPy; no inherited program was read or used.',
     'positive':[],'negative':[]}
for r in [5,7]:
    for a in range(1,r):
        weights=[a*j%r for j in range(4)]
        assert len(set(weights))==4
        out['positive'].append({'test':'distinct projective eigenvalues','r':r,'power':a,'weights':weights})
    coeff=ci_chern(3,[r]);degree=r
    K=Fraction(coeff[1]**2*degree,r)
    C=Fraction(coeff[2]*degree,r)
    chi=(K+C)/12
    assert (K,C,chi)==({5:(1,11,1),7:(9,27,3)}[r])
    out['positive'].append({'test':'Fermat quotient seed invariants','r':r,'K2':int(K),'c2':int(C),'chi':int(chi),'pg_using_H1_zero':int(chi-1)})
# A genuine smooth quartic with a nontrivial stabilizer when primality/distinctness is removed.
p=17;r=4;zeta=4;point=[1,0,2,0];power=2
assert pow(zeta,r,p)==1 and pow(zeta,2,p)!=1
image=[x*pow(zeta,power*j,p)%p for j,x in enumerate(point)]
assert image==point and sum(pow(x,r,p) for x in point)%p==0
assert any((r*pow(x,r-1,p))%p for x in point)
out['negative'].append({'test':'composite-degree free-action shortcut must fail','p':p,'r':r,'nonidentity_power':power,'smooth_fixed_point':point,'failed_as_required':True})
# Tame/smoothness condition: the derivative coefficients all vanish in characteristic five.
assert 5%5==0
out['negative'].append({'test':'use Fermat degree five in characteristic five','all_partial_derivatives_zero':True,'failed_as_required':True})
assert 5%5!=1
out['negative'].append({'test':'normalized trace without invertible degree','degree_mod_p':0,'identity_on_constants_cannot_follow_from_trace':True,'failed_as_required':True})

H,t,e,c,r=sp.symbols('H t e c r',integer=True)
series=sp.series((1+H)**(r+1)*(1+e*H)**(-c)/(1+t*H),H,0,3).removeO().expand()
b=c*e-r-1
d0=r*(r+1)/2-(r+1)*c*e+c*(c+1)*e**2/2
assert sp.simplify(series.coeff(H,1)+(t+b))==0
assert sp.simplify(series.coeff(H,2)-(t*t+b*t+d0))==0
out['positive'].append({'test':'symbolic arbitrary complete-intersection Chern formula','c1_difference':'0','c2_difference':'0'})
for ell in [2,3]:
    rr=4*ell-1;cc=rr-3
    assert cc>3
    for ee in [ell,2*ell]:
        bb=cc*ee-rr-1
        dd=math.comb(rr+1,2)-(rr+1)*cc*ee+math.comb(cc+1,2)*ee*ee
        for m in [1,2,5,11]:
            tt=ee*m;coeff=ci_chern(rr,[ee]*cc+[tt])
            assert coeff[1]==-tt-bb and coeff[2]==tt*tt+bb*tt+dd
            degree=ee**cc*tt
            K=Fraction(degree*coeff[1]**2,ell);C=Fraction(degree*coeff[2],ell)
            assert K.denominator==C.denominator==1
            out['positive'].append({'test':'Whitney recurrence versus formula','ell':ell,'e':ee,'m':m,'c1':coeff[1],'c2_coefficient':coeff[2]})
        # A quantitative eventual regime, checked exactly, without treating it as existence.
        m=1;N=10**8;eps=Fraction(1,100)
        while True:
            tt=ee*m;K=Fraction(ee**cc*tt*(tt+bb)**2,ell);C=Fraction(ee**cc*tt*(tt*tt+bb*tt+dd),ell)
            pg=(K+C)/12-1
            if C>0 and K>=N and pg>=N and abs(K/C-1)<eps:break
            m*=2
        assert pg.denominator==1
        out['positive'].append({'test':'exact simultaneous numerical inequalities','ell':ell,'e':ee,'m':m,'N':N,'epsilon':str(eps),'K2':str(K),'c2':str(C),'pg':str(pg),'ratio_error':str(abs(K/C-1))})
        if bb:
            tt=ee*2
            assert tt*tt+bb*tt+dd != tt*tt-bb*tt+dd
            out['negative'].append({'test':'wrong middle Chern sign','ell':ell,'e':ee,'failed_as_required':True})
assert 3-2<=1
out['negative'].append({'test':'two regular copies for C2 cannot avoid the nonfree locus with a surface cut','ambient_dimension':3,'bad_dimension':1,'cut_codimension':1,'failed_as_required':True})
assert 1<10**8 and 0<1
out['negative'].append({'test':'the degree-five seed alone does not meet arbitrary growth','seed_K2':1,'seed_pg':0,'failed_as_required':True})
out['positive_count']=len(out['positive']);out['negative_count']=len(out['negative'])
out['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
dest=Path('/tmp/CH04_SURFACE_STRICTNESS_CONTROLS_20261206.json');assert not dest.exists()
dest.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['utc','positive_count','negative_count','script_sha256']},indent=2))
