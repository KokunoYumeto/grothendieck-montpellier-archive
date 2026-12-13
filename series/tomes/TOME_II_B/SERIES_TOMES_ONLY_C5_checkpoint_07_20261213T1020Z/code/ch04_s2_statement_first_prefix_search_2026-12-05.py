"""Independent numerical diagonal-prefix tests of S2. All data generated here.
No external or project-derived mathematical source is read. Floating tests only.
"""
from itertools import combinations
from pathlib import Path
import json,math
import numpy as np
from scipy.linalg import null_space
rng=np.random.default_rng(202612051)

def wedge_diag(A,v):
    B={}
    for I,c in A.items():
        for i,x in enumerate(v):
            if i not in I:
                J=tuple(sorted((*I,i)));B[J]=B.get(J,0)+c*x
    return B

def poly_shift(A,v,d):
    n=d-len(next(iter(A)))
    pol=np.zeros(n+1)
    for I,c in A.items():
        complement=[v[i] for i in range(d) if i not in I]
        pol+=c*np.poly(-np.array(complement))
    return pol

def sample_in_cone(A,d,close=False):
    for tries in range(10):
        v=rng.normal(size=d)*rng.lognormal(0,0.8,size=d)
        pol=poly_shift(A,v,d)
        roots=np.roots(pol)
        if max(abs(roots.imag),default=0)>1e-4:
            continue
        bd=max(roots.real,default=0)
        eps=10**rng.uniform(-4,0.3) if close else rng.uniform(.03,1)
        v+=bd+eps
        v/=np.linalg.norm(v)/np.sqrt(d)
        return v
    raise ValueError('Non-real hyperbolicity roots in generated prefix')

def test(A,v,d,q):
    bs=list(combinations(range(d),q));ps=list(combinations(range(d),q-1))
    ix={b:a for a,b in enumerate(bs)}
    sets=list(map(set,bs));alls=set(range(d))
    Q=np.array([[(-1)**q*A.get(tuple(sorted(alls-x-y)),0) if not x.intersection(y) else 0 for y in sets]for x in sets],dtype=float)
    L=np.zeros((len(bs),len(ps)))
    for col,J in enumerate(ps):
        for i in range(d):
            if i not in J:L[ix[tuple(sorted((*J,i)))],col]=v[i]
    Z=null_space(L.T@Q)
    H=Z.T@Q@Z
    return np.linalg.eigvalsh(H),np.linalg.eigvalsh(Q)

results=[]
for d,s,num in [(7,3,200),(8,4,200),(9,3,300),(10,4,300),(10,2,50)]:
    n=d-s;q=n//2
    worst=1e100;winner=None
    for trial in range(num):
        factors=[np.ones(d)]
        A=wedge_diag({():1.0},factors[0])
        for a in range(1,s):
            theta=sample_in_cone(A,d,close=True)
            factors.append(theta)
            A=wedge_diag(A,theta)
        lam=sample_in_cone(A,d,close=True)
        eigs,Qeigs=test(A,lam,d,q)
        val=eigs[0]/max(abs(Qeigs))
        if val<worst:worst=float(val);winner={'theta':[f.tolist() for f in factors],'lambda':lam.tolist()}
        if val < -1e-7:
            print('COUNTEREXAMPLE_CANDIDATE',d,s,trial,worst,flush=True)
            break
    item={'d':d,'s':s,'n':n,'samples':trial+1,'minimum_normalized':worst,'data':winner}
    results.append(item);print(json.dumps(item),flush=True)
Path('/workspace/scratch/5bf771930fc0/TOME_II_B/records/ch04_s2_statement_first_prefix_search_2026-12-05.json').write_text(json.dumps(results,indent=2)+'\n')
