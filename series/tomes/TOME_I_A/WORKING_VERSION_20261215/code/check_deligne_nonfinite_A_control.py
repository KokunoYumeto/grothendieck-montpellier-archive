#!/usr/bin/env python3
"""Additional genuine normal-form multiplication control; preserve the first receipt."""
from pathlib import Path
from itertools import product
import datetime,hashlib,json
R=Path(__file__).resolve().parents[1]
out=R/'records/DELIGNE_PRO_TOR_NONFINITE_A_CONTROL.json'
assert not out.exists()
start=datetime.datetime.now(datetime.timezone.utc)
def multiply(a,b,p,kill_mixed=True):
    c={}
    for (i,j),v in a.items():
        for (k,l),w in b.items():
            u,z=i+k,j+l
            if kill_mixed and u and z:continue
            c[(u,z)]=(c.get((u,z),0)+v*w)%p
    return {m:v for m,v in c.items() if v}
basis=[(0,0),(1,0),(2,0),(3,0),(0,1),(0,2),(0,3)]
cases=[];total=0
for p in (2,3):
    polynomials=[{b:a for b,a in zip(basis,co) if a} for co in product(range(p),repeat=len(basis))]
    for r in range(1,5):
        kernels=[]
        for f in polynomials:
            calculated=multiply({(r,0):1},f,p)
            only_positive_y=all(i==0 and j>0 for i,j in f)
            assert (not calculated)==only_positive_y
            total+=1
            if not calculated:kernels.append(f)
        # The degree-one chain transition from s=r+1 to r multiplies by x.
        for f in kernels:
            assert not multiply({(1,0):1},f,p)
            total+=1
        cases.append({'p':p,'r':r,'normal_forms':len(polynomials),'kernel_normal_forms':len(kernels),'transition_zero':True})
    # Adverse ring-relation check: the same multiplication with no quotient
    # reduction sends x*y to the nonzero mixed monomial.
    assert multiply({(1,0):1},{(0,1):1},p)=={}
    assert multiply({(1,0):1},{(0,1):1},p,kill_mixed=False)=={(1,1):1}
end=datetime.datetime.now(datetime.timezone.utc)
data={'started_at':start.isoformat(),'finished_at':end.isoformat(),
 'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
 'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'ring':'B=F_p[x,y]/(xy), A=F_p[x], M=B',
 'method':'Sparse polynomial convolution with explicit reduction of mixed monomials by xy=0; no degree truncation in multiplication.',
 'cases':cases,'exact_multiplication_and_transition_checks':total,
 'adverse_mixed_monomial_survives_without_relation':True,
 'correction_to_first_control':'The positive-y sub-block of DELIGNE_PRO_TOR_CONTROL.json assigned its zero product from the defining relation rather than independently multiplying normal forms. Its count is illustrative only and is not included in the verification count here. The earlier200 finite-module cases,7804 factorization/transition identities and other computed controls are unaffected. The earlier program and receipt remain unchanged.',
 'mathematical_scope':'The exact normal-form argument gives ann_B(x^r)=(y) for r>0 and the next transition kills it. B is finite over itself but not finite over A because B/(x)=F_p[y] is infinite-dimensional over F_p. The finite program checks bounded normal forms; the unbounded statements require that normal-form proof.',
 'formal_certificate':False}
out.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'started_at':start.isoformat(),'finished_at':end.isoformat(),'checks':total,'cases':len(cases),'receipt_sha256':hashlib.sha256(out.read_bytes()).hexdigest()},indent=2))
