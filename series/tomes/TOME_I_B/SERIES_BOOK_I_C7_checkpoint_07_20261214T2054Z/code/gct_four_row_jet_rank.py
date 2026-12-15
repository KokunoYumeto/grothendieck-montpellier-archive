#!/usr/bin/env python3
"""Exact modular Jacobian witness for the first two transverse determinant jets.

The program proves a characteristic-zero dominance assertion for each reported
matrix size by a nonzero modular Jacobian determinant. No inference across
untested matrix sizes is made. Python integers / NumPy int64 are used with an
explicit overflow bound; no numerical rank threshold is used.
"""
import argparse, hashlib, json, random, time
from pathlib import Path
import numpy as np


def inverse_det(a,p):
    n=len(a)
    a=np.asarray(a,dtype=np.int64).copy()%p
    inv=np.eye(n,dtype=np.int64)
    det=1
    for j in range(n):
        ii=np.flatnonzero(a[j:,j])
        if len(ii)==0: raise ZeroDivisionError('singular evaluation matrix')
        i=j+int(ii[0])
        if i!=j:
            a[[j,i]]=a[[i,j]];inv[[j,i]]=inv[[i,j]];det=-det
        pivot=int(a[j,j]);det=det*pivot%p
        v=pow(pivot,-1,p)
        a[j]=a[j]*v%p;inv[j]=inv[j]*v%p
        factors=a[:,j].copy();factors[j]=0
        a=(a-factors[:,None]*a[j])%p
        inv=(inv-factors[:,None]*inv[j])%p
    return inv,det%p


def rank_certificate(a,p):
    a=a.copy()%p
    nrow,ncol=a.shape
    pivots=[];r=0;det=1
    for c in range(ncol):
        ii=np.flatnonzero(a[r:,c])
        if not len(ii): continue
        i=r+int(ii[0])
        if i!=r: a[[r,i]]=a[[i,r]];det=-det
        v=int(a[r,c]);det=det*v%p
        pivots.append([r,c,i,v])
        if r+1<nrow:
            fac=a[r+1:,c]*pow(v,-1,p)%p
            a[r+1:,c:]=(a[r+1:,c:]-fac[:,None]*a[r,c:])%p
        r+=1
        if r==nrow: break
    return {'rank':r,'rows':nrow,'columns':ncol,'det_mod_p':det%p if nrow==ncol and r==nrow else None,'pivots':pivots}


def points(s):
    return [(i,j) for i in range(s+1) for j in range(s+1-i)]


def witness(n,p,seed):
    assert max(n*n,n)*(p-1)**2 < 2**63
    rng=random.Random(seed)
    aa=[np.array([[rng.randrange(101) for j in range(n)] for i in range(n)],dtype=np.int64) for _ in range(4)]
    a0,a1,a2,b=aa
    first=[];second=[]
    small=set(points(n-2))
    for x,y in points(n-1):
        mat=(a0+x*a1+y*a2)%p
        iv,det=inverse_det(mat,p)
        first.append((det*iv.T%p).reshape(-1))
        if (x,y) in small:
            t=iv@b%p
            tr=int(np.trace(t))%p
            q=(tr*iv-(t@iv)%p)%p
            second.append((det*q.T%p).reshape(-1))
    jac=np.vstack(first+second)
    cert=rank_certificate(jac,p)
    return {'n':n,'p':p,'seed':seed,'matrices':[a.tolist() for a in aa],
            'first_layer_rows':len(first),'second_layer_rows':len(second),
            'jacobian_sha256':hashlib.sha256(jac.astype('<i8').tobytes()).hexdigest(),
            'certificate':cert}


def controls():
    p=1000003
    assert all(p % d for d in range(2,1001))
    inv,d=inverse_det([[2,3],[5,7]],p)
    assert d==p-1
    assert np.array_equal(np.array([[2,3],[5,7]])@inv%p,np.eye(2,dtype=np.int64))
    good=rank_certificate(np.array([[1,2],[3,4]],dtype=np.int64),p)
    assert good['rank']==2 and good['det_mod_p']==p-2
    bad=rank_certificate(np.array([[1,2],[2,4]],dtype=np.int64),p)
    assert bad['rank']==1 and bad['det_mod_p'] is None
    # Direct 2x2 determinant expansion checks the g2 derivative formula.
    m=np.array([[2,3],[5,7]],dtype=np.int64)
    b=np.array([[11,13],[17,19]],dtype=np.int64)
    iv,det=inverse_det(m,p)
    t=iv@b%p
    q=det*((int(np.trace(t))%p)*iv-t@iv%p)%p
    expected=np.array([[19,-17],[-13,11]],dtype=np.int64)%p
    assert np.array_equal(q.T%p,expected)
    return [{'case':'modular inverse and determinant','result':'PASS'},
            {'case':'2x2 nonsingular rank','result':'PASS'},
            {'case':'rank-one matrix alleged full rank','expected':'FAIL','observed':'FAIL'},
            {'case':'second-jet derivative checked against explicit 2x2 formula','result':'PASS'}]


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,nargs='+',default=[2,3,4,5,24]);ap.add_argument('--out',required=True)
    args=ap.parse_args()
    result={'method':'exact modular determinant, no floating point','controls':controls(),'witnesses':[]}
    for n in args.n:
        begin=time.monotonic()
        for trial in range(10):
            seed=202612100000+100*n+trial
            try: w=witness(n,1000003,seed)
            except ZeroDivisionError: continue
            result['witnesses'].append(w)
            print(json.dumps({'n':n,'rank':w['certificate']['rank'],'rows':w['certificate']['rows'],'det_mod_p':w['certificate']['det_mod_p'],'seconds':time.monotonic()-begin}),flush=True)
            break
        else: raise RuntimeError('all evaluation seeds singular')
    Path(args.out).write_text(json.dumps(result,indent=2),encoding='utf-8')

if __name__=='__main__':main()
