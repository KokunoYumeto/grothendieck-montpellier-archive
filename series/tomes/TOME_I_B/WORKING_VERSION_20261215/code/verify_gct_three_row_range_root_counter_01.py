#!/usr/bin/env python3
"""Fresh exact countercheck after the announced R(Q_M Q_2) family, no22 file read."""
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
from itertools import product
from math import comb,gcd
import hashlib,json

B=Path(__file__).resolve().parents[1]
R=B/'records'
O=R/'GCT_THREE_ROW_RANGE_ROOT_COUNTERCHECK_01.json'
assert not O.exists()
started=datetime.now(timezone.utc).isoformat()
zero=(0,0,0)
unit=[(1,0,0),(0,1,0),(0,0,1)]

def clean(p):return {m:c for m,c in p.items() if c}
def add(*terms):
    out=Counter()
    for scalar,p in terms:
        for m,c in p.items():out[m]+=scalar*c
    return clean(out)
def multiply(p,q):
    out=Counter()
    for m,c in p.items():
        for n,d in q.items():out[tuple(sorted(m+n))]+=c*d
    return clean(out)
def Q(alpha):
    out=Counter()
    for beta in product(*(range(x+1) for x in alpha)):
        gamma=tuple(a-b for a,b in zip(alpha,beta))
        coefficient=(-1)**sum(beta)
        for a,b in zip(alpha,beta):coefficient*=comb(a,b)
        out[tuple(sorted((beta,gamma)))]+=coefficient
    return clean(out)
def operator(p,kind,i,j=None):
    out=Counter()
    for mon,c in p.items():
        for position,alpha in enumerate(mon):
            changed=list(alpha)
            if kind=='shift':
                coefficient=1;changed[i]+=1
            elif kind=='translation':
                coefficient=alpha[i]
                if not coefficient:continue
                changed[i]-=1
            elif kind=='raising':
                coefficient=alpha[j]
                if not coefficient:continue
                changed[j]-=1;changed[i]+=1
            else:raise AssertionError(kind)
            target=list(mon);target[position]=tuple(changed)
            out[tuple(sorted(target))]+=c*coefficient
    return clean(out)
def covariant(p,i):
    if not p:return {}
    degrees={len(m) for m in p};assert len(degrees)==1
    h=degrees.pop()
    return add((1,multiply({(zero,):1},operator(p,'shift',i))),
               (-h,multiply({(unit[i],):1},p)))

cases=[]
for s in (3,4,5):
    M=2*s+2
    # Polarize det(u,v,w)*u1^(M-1)*v1, of multidegree(M,2,1).
    # Send u^alpha to Q_M(alpha), v^beta to Q_2(beta), and w_i to R_i.
    q0=Q((M,0,0));q1=Q((M-1,1,0));q2=Q((M-1,0,1))
    b0=Q((2,0,0));b1=Q((1,1,0));b2=Q((1,0,1))
    H=add((1,covariant(add((1,multiply(q1,b2)),(-1,multiply(q2,b1))),0)),
          (-1,covariant(add((1,multiply(q0,b2)),(-1,multiply(q2,b0))),1)),
          (1,covariant(add((1,multiply(q0,b1)),(-1,multiply(q1,b0))),2)))
    assert H
    divisor=0
    for c in H.values():divisor=gcd(divisor,abs(c))
    H={mon:c//divisor for mon,c in H.items()}
    leading=next(iter(sorted(H)))
    if H[leading]<0:H={mon:-c for mon,c in H.items()}
    K=2*s+5;tail=(2*s+3,1,1);d=5
    assert all(len(mon)==d for mon in H)
    assert all(tuple(sum(a[i] for a in mon) for i in range(3))==tail for mon in H)
    assert all(any(sum(a)>s for a in mon) for mon in H)
    operations=[]
    for i in range(3):
        z=operator(H,'translation',i);assert not z
        operations.append({'operator':'D'+str(i+1),'all_nonzero_image_terms':[]})
    for i,j in [(0,1),(1,2),(0,2)]:
        z=operator(H,'raising',i,j);assert not z
        operations.append({'operator':'E'+str(i+1)+str(j+1),'all_nonzero_image_terms':[]})
    cap=max(sum(a) for mon in H for a in mon)
    assert cap==2*s
    lam=(cap*d-K,)+tail
    assert all(lam[i]>=lam[i+1] for i in range(3))
    terms=[{'factors':[list(a) for a in mon],'coefficient':c,
            'maximum_level':max(sum(a) for a in mon)} for mon,c in sorted(H.items())]
    expected={3:46,4:68,5:90}[s];assert len(terms)==expected
    cases.append({'s':s,'M':M,'d':d,'n':cap,'K':K,'lambda':lam,'tail':tail,
                  'terms':terms,'term_count':len(terms),'normalizing_integer_gcd':divisor,
                  'all_translation_and_raising_images':operations,
                  'all_monomials_in_Js':True,'actual_maximum_level':cap,
                  'within_proposed_K_le_3s_plus_1':K<=3*s+1,
                  'first_and_last_terms_nonzero':True})

record={'started_at_utc':started,'recorded_at_utc':datetime.now(timezone.utc).isoformat(),
 'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; TOME_I_B','effort':'not exposed',
 'status':'PASS exact polynomial counterexamples','cases':cases,
 'route':'Highest weight det(u,v,w)*u1^(M-1)*v1 maps equivariantly to the six R_i(Q_M Q_2) terms.',
 'exposure':'Author22 announced the R(Q_(2s+2)*Q_2) family, its three shapes, term counts and caps. Root derived the explicit alternating tensor expression and wrote this program afterward. No proof/code/data file22 was opened. This is a targeted reconstruction, not an unexposed discovery.',
 'consequence':'The proposed uniform injection under lambda4>0 and K<=3s+1 is false, already at s4,n8,d5,lambda27,11,1,1. The candidate second-even theorem at K2s4 is unaffected.',
 'main_question_limit':'These examples have lambda4=1 and do not pass the existing original GCT obstruction filter lambda4>=4. They identify a limit of a conjectured auxiliary bound, not a new strict reduction of the main gate.',
 'code':{'path':str(Path(__file__).resolve()),'sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},
 'central_admission':False,'strict_movement_added':0}
O.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');O.chmod(0o444)
print(json.dumps({'status':'PASS','cases':[{k:x[k] for k in ['s','n','d','lambda','term_count']} for x in cases],
                  'sha256':hashlib.sha256(O.read_bytes()).hexdigest()},indent=2))
