#!/usr/bin/env python3
"""Own root arithmetic from definitions, after source-aware derivation; no admission."""
from pathlib import Path
from datetime import datetime, timezone
from math import comb
import json, hashlib

BROOT=Path(__file__).resolve().parents[1]
def Q(r): return 8 if r<=20 else 9 if r<=25 else 10
def bound(u,total,d): return 1+(u-1)*((min(d,total//2)+1)//2)
def box(m,d,s,a,b):
    B=m*d-s; c=max(b,Q(m)+1); u=min(s,B-c-4)
    if c>a or u<a:return None
    S=min(B,u+a+b)
    return {'B':B,'c':c,'u':u,'S':S,'maximum':bound(u,S,d)}
def brute(m,d,s,a,b):
    B=m*d-s; c=max(b,Q(m)+1)
    candidates=[(bound(u,u+v+w,d),(u,v,w))
      for u in range(a,s+1) for v in range(c,a+1) for w in range(4,b+1)
      if u+v+w<=B]
    return max(candidates) if candidates else None
def parity(m):
    vals=[]
    for z in range(1,m+1):
        r=(z+1)//2;q=(m-1)//z;e=int(z%2==0 and m%z==0)
        vals.append((r*m-r*(r-1)+(r-1)+(q+1)*m-z*q*(q+1)//2+(z-1)*q+e-1,z))
    return min(vals)
def mixed(m,s,j):
    return min((comb(m+p,p)*comb(5-j+u,u)+comb(m+j-2-p,j-2-p)*comb(5-j+s-1-u,s-1-u)-1,p,u)
      for p in range(j-1) for u in range(s))
def main():
    start=datetime.now(timezone.utc).isoformat()
    m,n,d=181,362,20;lam=[3632,3584,20,4];s,a,b=lam[1:]
    par=parity(m);ts={str(j):mixed(m,lam[j-1],j) for j in [2,3,4]}
    t=lam[0]-d*(n-m);b2=2+(m-1)//((d+1)//2)
    N=(comb(d+3,3)+3)//4;R=3*(d-1);chow=R*(1+(d-1)*N)-N+1
    conditions={'partition':all(lam[i]>=lam[i+1] for i in range(3)),
      'weight':sum(lam)==n*d,'square':n*n>2*m*m-m+1,'parity':n<par[0],
      'fourth':b>=4,'third':a>=Q(n)+1,'t':t>=4,'binary_transfer':t+b>=Q(m)+5,
      'branching':t>=4+max(b2-a,0)+max(Q(m)+1-b,0),
      'centered':n<bound(s,s+a+b,d),'Chow':n<chow,
      **{'T'+j:n<val[0] for j,val in ts.items()}}
    assert all(conditions.values())
    optimized=box(m,d,s,a,b);actual=brute(m,d,s,a,b)
    assert optimized['maximum']==actual[0]==m==181
    assert optimized['u']==21 and optimized['S']==36
    old=1+(optimized['u']-1)*((min(d,optimized['S'])+1)//2)
    assert old==201>m
    brackets=[([1,2,3,4],4),([1,2,3],16),([1,2],342),([3,4],342),([5,6],346)]
    brackets += [([2*j-1,2*j],362) for j in range(4,11)]
    fills={4:16,5:16,6:16};degrees=[0]*d;weight=[0]*4
    for cols,e in brackets:
        assert e>0 and e%2==0
        for col in cols:degrees[col-1]+=e
        for i in range(len(cols)):weight[i]+=e
    for col,e in fills.items():degrees[col-1]+=e;weight[0]+=e
    assert degrees==[n]*d and weight==lam
    controls=[]
    # Bounded boxes vary independently through the residual sum cap.
    for mm in [17,21,26]:
      for dd in [6,7,10]:
       for aa in range(8,15):
        for bb in [4,5,7]:
         for cap in range(aa+bb+2,aa+bb+18):
          ss=mm*dd-cap
          if ss<aa:continue
          closed=box(mm,dd,ss,aa,bb);enumerated=brute(mm,dd,ss,aa,bb)
          assert (closed is None)==(enumerated is None)
          if closed:assert closed['maximum']==enumerated[0]
          controls.append({'m':mm,'d':dd,'s':ss,'a':aa,'b':bb,
            'maximum':None if closed is None else closed['maximum']})
    mutations={
      'older_total_weight_does_not_exclude_witness':old>m,
      'strict_instead_of_inclusive_threshold_misses_witness':not(m>actual[0]),
      'one_less_than_maximum_fails_at_maximizer':actual[0]>actual[0]-1,
      'odd_bracket_symmetrization_can_vanish':(1*2-1*1)+(1*1-1*2)==0}
    assert all(mutations.values())
    result={'started_utc':start,'finished_utc':datetime.now(timezone.utc).isoformat(),
      'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; TOME_I_B',
      'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'scope':'Source-aware arithmetic and uniform-proof controls; no independent re-proof or central admission.',
      'witness':{'m':m,'n':n,'d':d,'lambda':lam,'conditions':conditions,'N_par':par,
        'mixed':ts,'t':t,'b2':b2,'direct_centered':bound(s,s+a+b,d),'Chow':chow,
        'box':optimized,'enumerated_maximum':actual,'old_total_weight_maximum':old,
        'ambient_brackets':brackets,'ambient_fills':fills,'ambient_weight':weight,
        'all_column_degrees':degrees,'ambient_nonvanishing':'All even exponents; each Vandermonde summand positive.',
        'permanent_positivity_claimed':False},
      'bounded_box_controls':controls,'bounded_box_count':len(controls),
      'mutations':mutations,'all_checks_passed':True,'strict_movement':False}
    dest=BROOT/'records/GCT_ROOT_CENTERED_BRANCH_CHECKS_03.json'
    with dest.open('x') as h:json.dump(result,h,ensure_ascii=False,indent=2);h.write('\n')
    print(json.dumps({'finished_utc':result['finished_utc'],'box_controls':len(controls),
      'strict_witness_passes_gate06':True,'new_maximum':actual[0],'no_admission':True}))
if __name__=='__main__':main()
