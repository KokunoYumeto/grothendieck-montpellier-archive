#!/usr/bin/env python3
"""Exact controls for a connected-monomial determinantal padding bound.

No target/manuscript imports.  The mathematical all-degree conclusion follows
from the block-determinant proof in GCT_FOUR_ROW_ISOLATED_FINAL.md, not from
extrapolating this finite control suite.
"""
from itertools import product
from math import isqrt
import json
from pathlib import Path


def size_formula(m, b):
    assert m >= 1 and 1 <= b <= m
    q = (m - 1) // b
    return b*m-b*(b-1)//2+(q+1)*m-b*q*(q+1)//2+(b-1)*q-1


def monomial_sets(m, b):
    q = (m - 1)//b
    v = {(a, 0, c) for c in range(b) for a in range(m-c)}
    w = {(0, a, b*j) for j in range(q+1) for a in range(m-b*j)}
    w |= {(0, 0, c) for c in range(b*q+1)}
    return sorted(v, key=lambda u: (sum(u), u)), sorted(w, key=lambda u: (sum(u), u))


def best_size(m):
    return min((size_formula(m,b), b) for b in range(1,m+1))


def monomials(m):
    return [(a,b,c) for a in range(m+1) for b in range(m+1-a) for c in range(m+1-a-b)]


def connected(v):
    vv=set(v)
    return (0,0,0) in vv and all(u==(0,0,0) or any(u[j]>0 and tuple(u[k]-(j==k) for k in range(3)) in vv for j in range(3)) for u in vv)


def cover(v,w):
    answer={}
    for i,u in enumerate(v):
        for j,t in enumerate(w):
            s=tuple(a+b for a,b in zip(u,t))
            answer.setdefault(s,(i,j,None))
            for k in range(3):
                e=tuple(s[l]+(k==l) for l in range(3))
                answer.setdefault(e,(i,j,k))
    return answer


def eval_monomial(u, pt, p):
    ans=1
    for a,x in zip(u,pt): ans=ans*pow(x,a,p)%p
    return ans


def relation_matrix(v, pt, p):
    lookup={u:i for i,u in enumerate(v)}
    a=[]
    for i,u in enumerate(v[1:],1):
        row=[0]*len(v)
        row[i]=1
        for j in range(3):
            if u[j]:
                pred=tuple(u[k]-(j==k) for k in range(3))
                if pred in lookup:
                    row[lookup[pred]]=-pt[j]%p
                    break
        else: raise ValueError('not connected')
        a.append(row)
    return a


def determinant(a,p):
    a=[row[:] for row in a]
    det=1
    for j in range(len(a)):
        pivot=next((i for i in range(j,len(a)) if a[i][j]%p),None)
        if pivot is None: return 0
        if pivot!=j:
            a[j],a[pivot]=a[pivot],a[j]
            det=-det
        v=a[j][j]%p
        det=det*v%p
        inv=pow(v,-1,p)
        for i in range(j+1,len(a)):
            fac=a[i][j]*inv%p
            if fac:
                a[i][j]=0
                for k in range(j+1,len(a)):
                    a[i][k]=(a[i][k]-fac*a[j][k])%p
    return det%p


def build_eval(v,w,coeffs,pt,p,mutate=False):
    # Matrix [ L  M_V^T ; M_W  0 ].  Calibrate every coefficient
    # sign by its uniquely forced Laplace-complement determinant.
    nv,nw=len(v),len(w)
    size=nv+nw-1
    mv=relation_matrix(v,pt,p)
    mw=relation_matrix(w,pt,p)
    mat=[[0]*size for _ in range(size)]
    for i in range(nv):
        for j in range(nv-1): mat[i][nw+j]=mv[j][i]
    for i in range(nw-1):
        for j in range(nw): mat[nv+i][j]=mw[i][j]
    # The sign for a product v_i*w_j is common to all i,j because
    # normalized signed kernel vectors have first entry 1. It equals
    # (-1)^((nv-1)*(nw-1)) with the present row/column ordering.
    sg=pow(-1,(nv-1)*(nw-1))
    mapping=cover(v,w)
    for u,c in coeffs.items():
        i,j,k=mapping[u]
        val=c*(1 if k is None else pt[k])
        mat[i][j]=(mat[i][j]+sg*val)%p
    if mutate:
        mat[0][0]=(mat[0][0]+1)%p
    return mat


def main():
    out={'arithmetic':'exact integer and finite-field arithmetic; no floating point','prime':1009,'controls':[],'bounds':[]}
    for m in range(1,41):
        size,b=best_size(m)
        v,w=monomial_sets(m,b)
        assert len(v)+len(w)-1==size
        assert connected(v) and connected(w)
        missing=set(monomials(m))-set(cover(v,w))
        assert not missing
    out['controls'].append({'case':'connectedness, closed formula and monomial coverage for 1<=m<=40','result':'PASS'})
    p=1009
    for m in range(1,8):
        size,b=best_size(m)
        v,w=monomial_sets(m,b)
        coeffs={u: ((17*(i+1)**2+31*i+11)%p) for i,u in enumerate(monomials(m))}
        for pt in [(2,3,5),(7,11,13),(17,19,23)]:
            expected=sum(c*eval_monomial(u,pt,p) for u,c in coeffs.items())%p
            actual=determinant(build_eval(v,w,coeffs,pt,p),p)
            assert actual==expected,(m,b,size,pt,expected,actual)
    out['controls'].append({'case':'block determinant agrees with dense polynomial, 1<=m<=7, three explicit points each','result':'PASS'})
    # A must-fail check: a constant in L_00 changes the determinant by
    # a nonzero constant, because v_0=w_0=1.
    m=4
    size,b=best_size(m)
    v,w=monomial_sets(m,b)
    coeffs={(0,0,0):3,(1,1,2):7}
    pt=(2,3,5)
    expected=sum(c*eval_monomial(u,pt,p) for u,c in coeffs.items())%p
    mutated=determinant(build_eval(v,w,coeffs,pt,p,mutate=True),p)
    assert mutated!=expected
    out['controls'].append({'case':'one-entry-corrupted block representation','expected':'FAIL','observed':'FAIL','correct_value':expected,'corrupted_value':mutated})
    # A second must-fail check catches loss of a necessary monomial.
    truncated=[u for u in v if u!=(m-1,0,0)]
    missing=sorted(set(monomials(m))-set(cover(truncated,w)))
    assert (m,0,0) in missing
    out['controls'].append({'case':'delete x^(m-1) from V at m=4','expected':'FAIL','observed':'FAIL','uncovered_monomials':missing})
    for m in [17,18,19,20,24,32,50,100]:
        size,b=best_size(m)
        lower=isqrt(2*m*m-m+1)+1
        out['bounds'].append({'m':m,'minimum_n_in_question':lower,'b':b,'N':size,'remaining_n_interval':[lower,size-1]})
    print(json.dumps(out,indent=2))

if __name__=='__main__': main()
