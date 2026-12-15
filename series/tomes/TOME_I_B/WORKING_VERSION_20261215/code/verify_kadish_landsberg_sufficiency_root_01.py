#!/usr/bin/env python3
"""Counter-check from binary quartic coordinates, before author code is read."""
from pathlib import Path
from datetime import datetime, timezone
from math import comb
from hashlib import sha256
import json
import sympy as sp

B=Path(__file__).resolve().parents[1]
a=sp.symbols('a0:5')
x,y,u,v,p,q=sp.symbols('x y u v p q')
I=a[0]*a[4]-4*a[1]*a[3]+3*a[2]**2
F=sp.expand(a[0]**2*I)
raising=sp.expand(sum(i*a[i-1]*sp.diff(F,a[i]) for i in range(1,5)))
assert raising==0
terms=[]
for powers,coefficient in sp.Poly(F,*a).terms():
    outer_degree=sum(powers)
    weight=(sum((4-i)*powers[i] for i in range(5)),sum(i*powers[i] for i in range(5)))
    assert outer_degree==4 and weight==(12,4)
    terms.append({'powers':powers,'coefficient':int(coefficient),'degree':outer_degree,'weight':weight})
f=sp.Poly(sp.expand((u*x+v*y)**3*(p*x+q*y)),x,y)
normalized=[sp.expand(f.coeff_monomial(x**(4-i)*y**i)/comb(4,i)) for i in range(5)]
restricted_I=sp.expand(I.subs(dict(zip(a,normalized)),simultaneous=True))
restricted_F=sp.expand(F.subs(dict(zip(a,normalized)),simultaneous=True))
assert restricted_I==0 and restricted_F==0
evaluation=F.subs(dict(zip(a,[1,0,0,0,1])))
assert evaluation==1
n,m,d=4,1,4
threshold=min(d*(n-1),d*n-m)
assert threshold==12
out=B/'records/KADISH_LANDSBERG_TH1_3_SUFFICIENCY_ROOT_CONTROL_01.json'
assert not out.exists()
record={'recorded_at_utc':datetime.now(timezone.utc).isoformat(),
 'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; SERIES_BOOK_I / TOME_I_B',
 'reasoning_effort':'not exposed; not inferred',
 'exposure':'Author status message supplied n=4,m=1,d=4, I and F, and claimed the identity. Root then reread primary PDF pages2/5 and constructed this calculation directly from coefficients and raising derivatives before opening the author counterexample text or code. No independent discovery is claimed. No alleged erratum from search results is used.',
 'n':n,'m':m,'d':d,'lambda':[12,4], 'printed_sufficiency_threshold':threshold,
 'I':str(I),'F':str(F),'monomials':terms,'raising_E01':str(raising),
 'input_quartic':'(u*x+v*y)^3*(p*x+q*y)',
 'normalized_coefficients':[str(z) for z in normalized],
 'restricted_I':str(restricted_I),'restricted_F':str(restricted_F),
 'nonzero_evaluation_at_a0_a4_1_rest_0':str(evaluation),
 'status':'PASS: explicit counterexample to the stated unrestricted second clause of Theorem1.3 in the inspected2012preprint',
 'scope':'The first clause of that theorem is not refuted. The separate sufficient bound lambda1>=dn-m remains valid by the direct support argument. This source was used only for comparison and is not a premise of our independently proved tail or determinant filters.',
 'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
 'central_admission':False,'strict_movement_added':0}
with out.open('x') as stream:
 json.dump(record,stream,ensure_ascii=False,indent=2);stream.write('\n')
out.chmod(0o444)
print(json.dumps({'path':str(out),'sha256':sha256(out.read_bytes()).hexdigest(),'status':record['status']}))
