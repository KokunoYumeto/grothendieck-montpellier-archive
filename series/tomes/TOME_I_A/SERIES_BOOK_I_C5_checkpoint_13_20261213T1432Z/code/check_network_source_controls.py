#!/usr/bin/env python3
"""Definition-level rational localization controls for the source criterion.

Finite computations in the three-point spectrum of a semilocal polynomial ring;
these computations are controls and do not prove the general theorem.
"""
from pathlib import Path
from itertools import product
import datetime,hashlib,json
R=Path(__file__).resolve().parents[1]
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
P=3
def norm(a):
    a=list(a)
    while len(a)>1 and a[-1]%P==0:a.pop()
    return tuple(x%P for x in a)
Z=(0,);O=(1,)
def sub(a,b):return norm([(a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return norm(c)
def scale(a,c):return norm([x*c for x in a])
def divrem(a,b):
    assert b!=Z
    q=[0]*max(1,len(a)-len(b)+1);r=a
    while r!=Z and len(r)>=len(b):
        d=len(r)-len(b);c=r[-1]*pow(b[-1],-1,P)%P
        q[d]=(q[d]+c)%P;r=sub(r,(0,)*d+scale(b,c))
    return norm(q),r
def gcd(a,b):
    while b!=Z:a,b=b,divrem(a,b)[1]
    return scale(a,pow(a[-1],-1,P))
def canonical(a,b):
    if a==Z:return Z,O
    d=gcd(a,b);a,ra=divrem(a,d);b,rb=divrem(b,d)
    assert ra==rb==Z
    c=pow(b[-1],-1,P)
    return scale(a,c),scale(b,c)
def ev(a,c):return sum(v*pow(c,i,P) for i,v in enumerate(a))%P
def order(a,c):
    if a==Z:return 1000
    v=0;factor=norm([-c,1])
    while ev(a,c)==0:
        a,r=divrem(a,factor);assert r==Z;v+=1
    return v
polys=sorted({norm(a) for a in product(range(P),repeat=3)})
fractions=[(a,b) for a in polys for b in polys if b!=Z]
canonical_forms={r:canonical(*r) for r in fractions}
pair_checks=equal_pairs=0
for i,(a,b) in enumerate(fractions):
    for c,d in fractions[i:]:
        eq=mul(a,d)==mul(c,b)
        assert eq==(canonical_forms[(a,b)]==canonical_forms[(c,d)])
        pair_checks+=1;equal_pairs+=int(eq)
membership_checks=global_representatives=0
for a,b in fractions:
    ca,cb=canonical_forms[(a,b)]
    regular=[order(a,c)>=order(b,c) for c in (0,1)]
    assert regular==[ev(cb,c)!=0 for c in (0,1)]
    membership_checks+=2
    if all(regular):
        assert ev(cb,0)*ev(cb,1)%P!=0
        global_representatives+=1
# Known gluing: the two raw denominators vanish at opposite closed points.
t=(0,1);tm1=(2,1)
assert ev(tm1,0)!=0 and ev(t,1)!=0
assert canonical(tm1,tm1)==canonical(t,t)==(O,O)
# An adverse control: compatible residue values do not give compatible germs.
left=(Z,O);right=(tm1,t)
assert ev(left[0],0)==0 and ev(right[0],1)==0
residue_only_would_accept=True
full_generic_compatibility=mul(left[0],right[1])==mul(right[0],left[1])
assert residue_only_would_accept and not full_generic_compatibility
out={
 'started_at':started,'finished_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
 'target':'E:VOL_III_D_SCHEMES_papers:theorem-network-source',
 'ring':r'\(A=S^{-1}\mathbf F_3[t]\), where \(S=\{f:f(0)f(1)\ne0\}\). Its primes are \((0),(t),(t-1)\).',
 'method':'Coefficient-array addition, multiplication, Euclidean division and cross multiplication written from definitions; no symbolic library used for these operations.',
 'enumeration':{'polynomials':len(polys),'raw_fractions':len(fractions),'distinct_rational_functions':len(set(canonical_forms.values())),'pair_checks':pair_checks,'equal_pairs':equal_pairs,'closed_local_membership_checks':membership_checks,'raw_global_representatives':global_representatives},
 'known_case':r'The representatives \((t-1)/(t-1)\) at \((t)\) and \(t/t\) at \((t-1)\) have the unique common global element \(1\); their chosen denominators do not individually work at both closed points.',
 'adverse_control':{'description':r'The germs \(0\) at \((t)\) and \((t-1)/t\) at \((t-1)\) have zero residues but unequal images in \(\mathbf F_3(t)\). A residue-only test wrongly accepts; full generization compatibility rejects.','residue_only_accepts':residue_only_would_accept,'full_compatibility_accepts':full_generic_compatibility,'required_failure_observed':not full_generic_compatibility},
 'shared_nonreduced_control':'NETWORK_MAIN_CONTROL.json separately tests finite localizations with zero divisors and the embedded-prime failure of minimal-prime-only detection; its previous timestamp and author remain unchanged.',
 'scope_limit':'Bounded rational expressions in one explicit ring. No inference to arbitrary rings, infinite networks, or formal certification; the general result rests on the frozen proof.',
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
path=R/'records/NETWORK_SOURCE_CONTROL.json';assert not path.exists()
path.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');path.chmod(0o444)
print(json.dumps(out,ensure_ascii=False,indent=2))
