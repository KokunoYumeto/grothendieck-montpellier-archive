#!/usr/bin/env python3
"""Exact bounded box-maximization controls; not a new gate or rank sweep."""
from pathlib import Path
from math import comb
import json


def cost(d,x,y,z):
    return 1+(x-1)*((min(d,x+y+z)+1)//2)


def npar(m):
    ans=[]
    for b in range(1,m+1):
        r=(b+1)//2;q=(m-1)//b
        ans.append(r*m-r*(r-1)+(r-1)+(q+1)*m-b*q*(q+1)//2
                   +(b-1)*q+int(b%2==0 and m%b==0)-1)
    return min(ans)


def main():
    cases=0
    for b in range(4,6):
        for a in range(b,8):
            for s in range(a,9):
                for c in range(b,a+1):
                    for B in range(a+c+4,s+a+b+2):
                        u=min(s,B-c-4);S=min(B,u+a+b)
                        y=min(a,S-u-4);z=S-u-y
                        assert a<=u<=s and c<=y<=a and 4<=z<=b
                        assert u+y+z==S<=B
                        box=[(x,y1,z1) for x in range(a,s+1)
                             for y1 in range(c,a+1) for z1 in range(4,b+1)
                             if x+y1+z1<=B]
                        assert box
                        for d in (2,6,20):
                            direct=max(cost(d,*mu) for mu in box)
                            formula=1+(u-1)*((min(d,S)+1)//2)
                            assert direct==formula==cost(d,u,y,z)
                            cases+=1
    m,n,d=500,1000,1000;lam=(500012,499964,20,4)
    s,a,b=lam[1:];Qm=10;B=m*d-s;c=max(b,Qm+1)
    u=min(s,B-c-4);S=min(B,u+a+b);Cmax=1+(u-1)*((min(d,S)+1)//2)
    t=lam[0]-d*(n-m);h=(d+1)//2
    branch=4+max(0,2+(m-1)//h-a)+max(0,Qm+1-b)
    half=(s-1)//2
    T2=comb(half+3,3)+comb(s-1-half+3,3)-1
    T3=min((m+1)*comb(2+v,v)+comb(2+a-1-v,a-1-v)-1 for v in range(a))
    T4=min((m+1)*(b+1)-1,comb(m+2,2)+b-1)
    checks={'partition':tuple(sorted(lam,reverse=True))==lam,'weight':sum(lam)==n*d,
            'square':n*n>2*m*m-m+1,'parity':n<npar(m),'degree':d>=6,
            'J3':b>=4,'binary':a>10,'enhanced_branch':t>=branch,
            'direct_body':n<cost(d,s,a,b),'T2':n<T2,'T4':n<T4}
    assert all(checks.values()),checks
    assert (B,c,u,S,Cmax)==(36,11,21,36,361)
    assert Cmax<=m and n>=T3 and T3==710
    result={'status':'PASS; this is a no-movement obstruction',
            'bounded_box_maximizations':cases,
            'must_fail_when_T3_is_omitted':{'m':m,'n':n,'d':d,'lambda':list(lam),
              'B':B,'c':c,'u':u,'S':S,'Cmax':Cmax,'Npar':npar(m),
              'T234':[T2,T3,T4],'t':t,'branch_required':branch,
              'other_prior_checks':checks,'rejected_by_T3':True,
              'ambient_or_permanent_positivity_claimed':False},
            'scope':'Optimization of the tau body criterion only; no statement about optimizing the stronger Pieri criterion'}
    out=Path('SERIES_BOOK_I/TOME_I_B/records/independent/GCT_FOUR_ROW_ISOLATED_RESIDUAL_02/INTERLACING_REDUNDANCY_CONTROLS_01.json')
    out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
