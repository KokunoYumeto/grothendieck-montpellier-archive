#!/usr/bin/env python3
"""Exact controls of root's quartic candidate, not a geometric proof.

Credit: GPT-6 Astra (OpenAI), ChatGPT Pro mode; root; TOME_I_B.
Written from root candidate01, after exposure to degree-eight methods. No reader
code is imported. Integer polynomial invariance and F16 quotient jets are distinct.
"""
from pathlib import Path
from datetime import datetime, timezone
from itertools import combinations
import hashlib,json,random

def fmul(x,y):
    z=0
    while y:
        if y&1:z^=x
        y>>=1;x<<=1
        if x&16:x^=19
    return z
def fpow(x,n):
    z=1
    while n:
        if n&1:z=fmul(z,x)
        x=fmul(x,x);n//=2
    return z
def plus(a,b,field):return a^b if field else a+b
def times(a,b,field):return fmul(a,b) if field else a*b
def padd(a,b,field=False):
    o=dict(a)
    for m,c in b.items():o[m]=plus(o.get(m,0),c,field)
    return {m:c for m,c in o.items() if c}
def pmul(a,b,field=False):
    o={}
    for m,c in a.items():
        for n,d in b.items():
            k=tuple(sorted(m+n));o[k]=plus(o.get(k,0),times(c,d,field),field)
    return {m:c for m,c in o.items() if c}
def perm(i,g):
    n,j=divmod(i,12);r,h=divmod(j,4);a,b=divmod(h,2)
    if g=='A':return n*12+r*4+(a^1)*2+b,1
    return n*12+r*4+a*2+(b^1),(-1 if n*a else 1)
def action(p,g,field=False):
    o={}
    for mon,c in p.items():
        pairs=[perm(i,g) for i in mon];m=tuple(sorted(i for i,s in pairs))
        if not field:
            for i,s in pairs:c*=s
        o[m]=plus(o.get(m,0),c,field)
    return {m:c for m,c in o.items() if c}
def orbit(p,field=False):return [p,action(p,'A',field),action(p,'B',field),action(action(p,'B',field),'A',field)]
def norm(p,field=False):
    o={():1}
    for q in orbit(p,field):o=pmul(o,q,field)
    return o
def trace(p,field=False):
    o={}
    for q in orbit(p,field):o=padd(o,q,field)
    return o
def central_zero(p):return all(sum(i>=12 for i in m)%2==0 for m in p)
def inv_check(p):
    assert p==action(p,'A')==action(p,'B') and central_zero(p)
    assert all(len(m)==4 for m in p)

def jet(p,coordinates):
    # Coordinates: eleven normalized block0, eleven normalized block1, a=t^2.
    result=[0]*24
    for mon,c in p.items():
        e=[0]*23
        n1=sum(i>=12 for i in mon);assert n1%2==0
        e[22]=n1//2
        for i in mon:
            if 1<=i<12:e[i-1]+=1
            elif 13<=i<24:e[i-2]+=1
        value=c
        for x,k in zip(coordinates,e):value=fmul(value,fpow(x,k))
        result[0]^=value
        for j,k in enumerate(e):
            if k%2:
                value=c
                for t,(x,h) in enumerate(zip(coordinates,e)):value=fmul(value,fpow(x,h-(t==j)))
                result[j+1]^=value
    return result
def rank(rows):
    basis={}
    for row in rows:
        v=list(row)
        for p,b in sorted(basis.items()):
            if v[p]:
                c=v[p];v=[x^fmul(c,y) for x,y in zip(v,b)]
        piv=next((j for j,x in enumerate(v) if x),None)
        if piv is not None:
            c=fpow(v[piv],14);basis[piv]=[fmul(c,x) for x in v]
    return len(basis)
def digest(p):return hashlib.sha256(json.dumps(sorted((list(m),c) for m,c in p.items())).encode()).hexdigest()

def main():
    start=datetime.now(timezone.utc).isoformat();rng=random.Random(20261210)
    integer=[]
    for n in (0,1):
        for j in range(12):
            chosen=rng.sample(range(n*12,n*12+12),4)
            l={(i,):rng.choice([-2,-1,1,2]) for i in chosen}
            p=norm(l);inv_check(p)
            integer.append({'kind':'block_norm','block':n,'terms':len(p),'sha256':digest(p)})
    for j in range(12):
        a={(i,):rng.choice([-2,-1,1,2]) for i in rng.sample(range(12),3)}
        b={(i,):rng.choice([-2,-1,1,2]) for i in rng.sample(range(12,24),3)}
        p=trace(pmul(pmul(a,a),pmul(b,b)));inv_check(p)
        integer.append({'kind':'mixed_trace','terms':len(p),'sha256':digest(p)})
    # At this point each block has a regular orbit and nonzero augmentation.
    x0=[1,2,4,8,3,5,7,9,10,11,12,13]
    x1=[1,3,5,9,2,4,6,8,7,10,11,14]
    aug=lambda x:[x[4*r]^x[4*r+1]^x[4*r+2]^x[4*r+3] for r in range(3)]
    assert any(aug(x0)) and any(aug(x1))
    coords=x0[1:]+x1[1:]+[1]
    norms=[];norm_jets=[]
    for n in (0,1):
        for j in range(64):
            l={(i,):rng.randrange(1,16) for i in rng.sample(range(n*12,n*12+12),4)}
            p=norm(l,True);assert central_zero(p)
            norms.append(p);norm_jets.append(jet(p,coords))
    mixed=[];mixed_jets=[]
    for i in range(12):
        for j in range(12,24):
            p=trace({(i,i,j,j):1},True)
            mixed.append(p);mixed_jets.append(jet(p,coords))
    assert all(v[-1]==0 for v in norm_jets)
    assert rank(norm_jets)==23
    assert rank(norm_jets+mixed_jets)==24
    assert any(v[-1] for v in mixed_jets)
    # The image on the projective covering has no derivative of a=t^2.
    # Deleting that direction from actual quotient monomial jets loses one rank.
    upstairs=[v[:-1]+[0] for v in norm_jets+mixed_jets]
    assert rank(upstairs)==23
    v=next(v for v in mixed_jets if v[-1])
    assert all(z==0 for z in v[1:23])
    # A fixed subspace in either block has vector dimension 6+12=18.
    fixed=[]
    for n in (0,1):
        for h in (1,2,3):
            rows=[]
            for i in range(12):
                j=(i//4)*4+((i%4)^h)
                v=[0]*12;v[i]^=1;v[j]^=1;rows.append(v)
            dim=12-rank(rows);assert dim==6
            fixed.append({'block':n,'h':h,'block_fixed_dimension':dim,'projective_preimage_dimension':dim+12-1})
    assert 24-6-1==17
    # The group-algebra augmentation criterion, exact on every F2 row.
    for bits in range(16):
        v=[(bits>>j)&1 for j in range(4)]
        rows=[[v[j^h] for j in range(4)] for h in range(4)]
        assert (rank(rows)==4)==bool(sum(v)%2)
    wrong=pmul({(12,):1},pmul({(14,):1},{(13,):1}))
    assert not central_zero(wrong)
    out={'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; root; TOME_I_B',
        'started_at_utc':start,'completed_at_utc':datetime.now(timezone.utc).isoformat(),
        'status':'PASS','integer_polynomials':integer,'point':{'x0':x0,'x1':x1,'a':1,'augmentations':[aug(x0),aug(x1)]},
        'norm_jet_rank':rank(norm_jets),'full_jet_rank':rank(norm_jets+mixed_jets),
        'mutation_omit_mixed_rank':rank(norm_jets),'mutation_erase_central_quotient_direction_rank':rank(upstairs),
        'mixed_direction_example':v if len(v)==24 else next(w for w in mixed_jets if w[-1]),
        'three_factor_mutation_fails_central_invariance':True,
        'norm_jets':norm_jets,'mixed_jets':mixed_jets,'fixed_spaces':fixed,
        'all_F2_group_algebra_rows_checked':16,'external_code_imports':[],
        'scope':'36 integral polynomial checks and one F16 quotient-jet point; uniform incidence and descent are proved separately.',
        'independent_reproof_credit':False,'central_mathematical_adjudication':False,'strict_movement':False}
    p=Path(__file__).resolve().parents[1]/'records/TAU_ROOT_DEGREE_FOUR_CHECKS_01.json'
    with p.open('x') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
    print(json.dumps({k:out[k] for k in ['completed_at_utc','status','norm_jet_rank','full_jet_rank','mutation_omit_mixed_rank','mutation_erase_central_quotient_direction_rank']}))
if __name__=='__main__':main()
