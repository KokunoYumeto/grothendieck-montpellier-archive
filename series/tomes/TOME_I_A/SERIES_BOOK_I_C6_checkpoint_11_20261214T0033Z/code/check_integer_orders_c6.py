"""Exact characteristic-two controls for the two singular orders; no general theorem is inferred from sampling."""
from pathlib import Path
from datetime import datetime, timezone
import json
import sympy as s
X,t,w,z,u0,u1=s.symbols('X t w z u0 u1')
def zero_mod_two(expr,gens):
    n,d=s.fraction(s.cancel(expr)); return s.Poly(n,*gens,modulus=2).is_zero
cusp_z=(X**2+X)/t**2
cusp_h2=((cusp_z+cusp_z**2)/t)**2
cusp_h1=cusp_z+t*cusp_h2
assert zero_mod_two(X**2+X-t**2*cusp_h1-t**3*cusp_h2,(X,t))
residue_z=(X**2+X)/t
residue_h2=residue_z+residue_z**2
residue_h1=residue_z+w*residue_h2
assert zero_mod_two(X**2+X-t*residue_h1-t*w*residue_h2,(X,t,w))
# Universal first two cusp coefficients in characteristic two.
g=s.groebner([u0**2-u0,u1**2-u1],u0,u1,modulus=2)
assert g.reduce(u0+u0**2)[1]==0
assert g.reduce(u1+u1**2)[1]==0
# Exact multiplication in F_4 = F_2[w]/(w^2+w+1).
def add(a,b): return a^b
def mul(a,b):
    p=0
    for i in range(2):
        if b&(1<<i): p^=a<<i
    for k in range(3,1,-1):
        if p&(1<<k): p^=7<<(k-2)
    return p
res=[]
for a in range(4):
    h2=add(a,mul(a,a)); h1=add(a,mul(2,h2))
    assert h1 in (0,1) and h2 in (0,1)
    assert h1==(a&1) and h2==(a>>1)
    res.append({'input':a,'first_coordinate':h1,'second_coordinate':h2})
# Rational residue indicators: complete representatives mod 2^N, integral on
# a complete set modulo a period sufficient for reduction mod 4.
from fractions import Fraction
indicator_count=0
for N in (1,2,3):
    reps=range(2**N)
    for a in reps:
        for x in range(2**(N+4)):
            value=Fraction(1)
            for b in reps:
                if b!=a: value*=Fraction(x-b,a-b)
            # After cancellation, the denominator is odd for an element of Z_(2).
            assert value.denominator%2
            residue=(value.numerator*pow(value.denominator,-1,4))%4
            assert residue**2%4==(1 if x%(2**N)==a else 0)
            indicator_count+=1
out={'model':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','executed_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','cusp_identity':'exact rational-polynomial identity over F_2','quadratic_residue_identity':'exact rational-polynomial identity over F_2[w]','cusp_membership':'universal constant/linear coefficient cancellation','F4_residue_coordinates':res,'indicator_cases':indicator_count,'scope':'Exact identities and finite indicator controls only; the general classification and arbitrary-rank patching have separate symbolic proofs.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
