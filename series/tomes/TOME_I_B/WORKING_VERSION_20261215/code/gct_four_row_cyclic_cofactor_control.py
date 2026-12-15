#!/usr/bin/env python3
"""Exact positive/negative controls for the explicit cyclic cofactor lemma."""
import json
from math import isqrt
import numpy as np
from gct_four_row_jet_rank import rank_certificate


def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def prime_factors(n):
    return [d for d in range(2,n+1) if n%d==0 and prime(d)]


def field_root(n):
    p=next(k*n+1 for k in range(100,10000) if prime(k*n+1))
    for a in range(2,p):
        w=pow(a,(p-1)//n,p)
        if pow(w,n,p)==1 and all(pow(w,n//q,p)!=1 for q in prime_factors(n)):
            return p,w
    raise AssertionError('primitive root not found')


def cyclic_products(n,r,p,w):
    rows=[]
    for i in range(n):
        v=[1]
        for j in range(r):
            a=pow(w,(i+j)%n,p)
            z=[0]*(len(v)+1)
            for k,c in enumerate(v):
                z[k]=(z[k]+c)%p;z[k+1]=(z[k+1]+a*c)%p
            v=z
        rows.append(v)
    return np.array(rows,dtype=np.int64)


def main():
    reports=[]
    for n in list(range(2,18))+[24,28,40,64]:
        p,w=field_root(n)
        ranks=[]
        for r in range(n):
            rank=rank_certificate(cyclic_products(n,r,p,w),p)['rank']
            assert rank==r+1
            ranks.append(rank)
        reports.append({'n':n,'prime':p,'root':w,'cofactor_span_dimension':sum(ranks),'expected':n*(n+1)//2,'result':'PASS'})
    p,w=field_root(5)
    rank=rank_certificate(cyclic_products(5,4,p,1),p)['rank']
    assert rank==1 and rank<5
    print(json.dumps({'proof_status':'The all-size theorem is proved algebraically; these are finite exact controls only.',
                      'positive_cases':reports,
                      'must_fail':{'case':'replace primitive root by 1 at n=5','expected_rank_for_false_claim':5,'observed_rank':rank,'result':'FAIL as required'}},indent=2))

if __name__=='__main__':main()
