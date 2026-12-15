#!/usr/bin/env python3
"""Connected monomial spaces using affine t for odd residue classes.

Exact finite controls for the separately proved all-m construction.
Existing outputs are never overwritten.
"""
from pathlib import Path
from datetime import datetime, timezone
from math import isqrt
import argparse
import json
from gct_four_row_uniform_cover import connected, cover, monomials, build_eval, determinant, eval_monomial, size_formula as old_size


def parameters(m,b):
    assert 1<=b<=m
    r=(b+1)//2;q=(m-1)//b;epsilon=int(b%2==0 and m%b==0)
    return r,q,epsilon


def size(m,b):
    r,q,e=parameters(m,b)
    return r*m-r*(r-1)+(r-1)+(q+1)*m-b*q*(q+1)//2+(b-1)*q+e-1


def spaces(m,b,omit_correction=False):
    r,q,e=parameters(m,b)
    if omit_correction:e=0
    a={(i,0,2*j) for j in range(r) for i in range(m-2*j)}
    a|={(0,0,c) for c in range(2*r-1)}
    w={(0,i,b*k) for k in range(q+1) for i in range(m-b*k)}
    w|={(0,0,c) for c in range(b*q+e+1)}
    key=lambda u:(sum(u),u)
    return sorted(a,key=key),sorted(w,key=key)


def factor(m,b,alpha):
    """Return (affine factor index or None, monomial in V, monomial in W)."""
    a,d,c=alpha;r,q,e=parameters(m,b)
    c0=c%b
    if c0%2:
        c-=1;lin=2
    elif a+d+c<=m-1:
        lin=None
    elif a:
        a-=1;lin=0
    elif d:
        d-=1;lin=1
    else:
        # Pure t^m. Use both connected spines and one affine t.
        h=m-1;rem=h-b*q
        if rem<=2*r-2:return 2,(0,0,rem),(0,0,b*q)
        assert e==1 and rem==b-1
        return 2,(0,0,b-2),(0,0,b*q+1)
    k,rem=divmod(c,b)
    assert rem%2==0
    return lin,(a,0,rem),(0,d,b*k)


def best(m):
    return min((size(m,b),b) for b in range(1,m+1))


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',required=True);args=ap.parse_args()
    outpath=Path(args.out)
    if outpath.exists():raise SystemExit('Output exists; choose a fresh path.')
    start=datetime.now(timezone.utc).isoformat();factor_checks=0;space_checks=0
    for m in range(1,41):
        for b in range(1,m+1):
            v,w=spaces(m,b);vv,ww=set(v),set(w)
            assert connected(v) and connected(w)
            assert len(v)+len(w)-1==size(m,b)
            r,q,e=parameters(m,b)
            delta=((r-1)*(m-r) if b%2 else r*(m-r-1)+1-e)
            assert old_size(m,b)-size(m,b)==delta>=0
            for alpha in monomials(m):
                lin,a,c=factor(m,b,alpha)
                assert a in vv and c in ww
                actual=tuple(a[i]+c[i]+int(lin==i) for i in range(3))
                assert actual==alpha,(m,b,alpha,lin,a,c)
                factor_checks+=1
            space_checks+=1
    # Independent exhaustive product coverage for selected optimal spaces.
    for m in range(1,25):
        S,b=best(m);v,w=spaces(m,b)
        assert not set(monomials(m))-set(cover(v,w))
    p=1009;detchecks=[]
    for m in [1,2,3,4,5,7,17,24]:
        S,b=best(m);v,w=spaces(m,b)
        coeffs={u:(17*(i+1)**2+31*i+11)%p for i,u in enumerate(monomials(m))}
        for pt in [(2,3,5),(7,11,13)]:
            expected=sum(c*eval_monomial(u,pt,p) for u,c in coeffs.items())%p
            actual=determinant(build_eval(v,w,coeffs,pt,p),p)
            assert actual==expected
            detchecks.append(dict(m=m,b=b,size=S,point=pt,expected=expected,actual=actual))
    # Must fail: without the endpoint correction, pure t^m is uncovered.
    m,b=20,4;v,w=spaces(m,b,omit_correction=True)
    missing=sorted(set(monomials(m))-set(cover(v,w)))
    assert (0,0,m) in missing
    # Must fail: deleting t from the first spine destroys connectedness.
    m,b=17,4;v,w=spaces(m,b)
    truncated=[u for u in v if u!=(0,0,1)]
    assert not connected(truncated)
    # Must fail: changing a coefficient entry changes the determinant.
    coeffs={(0,0,0):3,(1,1,2):7};pt=(2,3,5)
    expected=sum(c*eval_monomial(u,pt,p) for u,c in coeffs.items())%p
    corrupted=determinant(build_eval(v,w,coeffs,pt,p,mutate=True),p)
    assert corrupted!=expected
    table=[]
    for m in [17,18,19,20,24,25,32,35,50,100,200,500,1000]:
        S,b=best(m);old=min(old_size(m,j) for j in range(1,m+1))
        assert S<old
        table.append(dict(m=m,minimum_n=isqrt(2*m*m-m+1)+1,old_N=old,new_N=S,b=b,improvement=old-S))
    output=dict(started_at_utc=start,finished_at_utc=datetime.now(timezone.utc).isoformat(),
        status='Exact controls accompany all-m monomial proof; not finite extrapolation',
        parameter_pairs_checked=space_checks,monomial_factorizations_checked=factor_checks,
        independent_product_covers='Optimal sets for 1<=m<=24; all passed',
        determinant_checks=detchecks,
        must_fail_controls=[dict(case='omit endpoint correction at m20 b4',uncovered=missing),
          dict(case='delete t from first spine at m17 b4',connected=False),
          dict(case='corrupt one block entry at m17 b4',expected=expected,observed=corrupted)],bounds=table)
    outpath.write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({'factorizations':factor_checks,'parameter_pairs':space_checks,'bounds':table,'controls':'PASS'},indent=2))


if __name__=='__main__':main()
