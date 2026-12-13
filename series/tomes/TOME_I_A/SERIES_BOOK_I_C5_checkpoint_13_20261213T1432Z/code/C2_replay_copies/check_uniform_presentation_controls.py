#!/usr/bin/env python3
"""Exact elementary stabilization and two adverse controls from definitions."""
from pathlib import Path
from math import gcd
import datetime, hashlib, json

ROOT = Path('/tmp/series_book_i_c2/work/SERIES_BOOK_I/TOME_I_A/records/C2_INTEGRATION/COMPUTATION_REPLAY/check_uniform_presentation_controls')
def multiply(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))
def stabilizer(c,d):
    return multiply(multiply(((1,c),(0,1)),((1,0),(-d,1))),((0,-1),(1,0)))
def det(a): return a[0][0]*a[1][1]-a[0][1]*a[1][0]

tests=[]
for modulus in range(2,17):
    for quotient in range(2,modulus+1):
        if modulus % quotient: continue
        units=[x for x in range(quotient) if gcd(x,quotient)==1]
        count=0
        for x in units:
            for y in units:
                c=next(z for z in range(modulus) if (x*z-y)%quotient==0)
                d=next(z for z in range(modulus) if (y*z-x)%quotient==0)
                u=stabilizer(c,d)
                assert det(u)==1
                image=(x*u[0][0]%quotient,x*u[0][1]%quotient)
                assert image==(y,0)
                count+=1
        tests.append({'ring_modulus':modulus,'module_modulus':quotient,'tuple_pairs':count})

# Over Z, the only rank-one changes of free basis are multiplication by +/-1.
# The generating residues 1 and 2 of Z/5 are consequently not equivalent in rank one.
assert 2 not in {1%5,(-1)%5}
u=stabilizer(2,3)
assert u==((2,5),(1,3)) and det(u)==1
assert (u[0][0]%5,u[0][1]%5)==(2,0)

# K_1=ker(Z/4 -> Z/2)={0,2}; K_0=ker(Z/2 -> Z/2)={0}.
# Its base change is K_1/2K_1, and 2K_1={0}.
k1={x for x in range(4) if x%2==0}
twok1={(2*x)%4 for x in k1}
assert k1=={0,2} and twok1=={0}
assert len(k1)//len(twok1)==2
assert {x%2 for x in k1}=={0}

result={
 'computed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / integrate_tome_a; inherited program replay',
 'type':'computation or formal certificate',
 'verification_boundary':'Exact integer computation; no formal verification claim.',
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'finite_stabilization_checks':sum(x['tuple_pairs'] for x in tests),
 'finite_cases':tests,'failed_assertions':0,
 'rank_one_control':{
   'false_proposal':r'All equal-length generating tuples are related by an invertible matrix over an arbitrary ring.',
   'witness':r'The tuples \(1\) and \(2\) generating \(\mathbf Z/5\mathbf Z\) are not related by \(\mathrm{GL}_1(\mathbf Z)\).',
   'stabilized_matrix':u,
   'result':r'The integral determinant-one matrix sends \((1,0)\) to \((2,0)\) modulo five.'},
 'relation_base_change_control':{
   'false_proposal':r'Relation-module base change is always injective.',
   'witness':r'For \(\mathbf Z/4\to\mathbf Z/2\) and the common quotient module \(\mathbf Z/2\), the source relation module after base change has two elements and the target relation module is zero.',
   'surjectivity_still_holds':True},
 'known_positive_case':r'For \(A=k[[t]]\), \(A_n=A/(t^{n+1})\), and \(M_n=A_n/(t)\), the single relation \(t\) gives the compatible realization \(A/(t)=k\).',
 'infinite_counterexample_tested_by_finite_enumeration':False
}
out=ROOT/'records/UNIFORM_PRESENTATIONS_CONTROL.json'
assert not out.exists()
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'stabilization_checks':result['finite_stabilization_checks'],
                  'adverse_controls':2,'failures':0,
                  'receipt_sha256':hashlib.sha256(out.read_bytes()).hexdigest()}))
