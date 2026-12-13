"""Independent statement-first numerical probes. No project proof/source input.
Symmetric (diagonal quaternionic) sector for Theta=h**s. Numerical evidence only.
"""
from itertools import combinations
import math
import json
from pathlib import Path
import numpy as np
from scipy.linalg import null_space

rng=np.random.default_rng(20261205)

def elementary(v,n):
    out=np.zeros(n+1);out[0]=1
    for x in v:
        for k in range(n,0,-1):out[k]+=x*out[k-1]
    return out

def in_gamma_sample(d,n):
    v=rng.normal(size=d)*rng.lognormal(0,0.8,size=d)
    pol=np.poly(-v)
    pol=np.polyder(pol,d-n)
    roots=np.roots(pol)
    if np.max(np.abs(roots.imag))>1e-5:raise ValueError(roots)
    bd=max(roots.real)
    eps=10**rng.uniform(-5,0.5)
    v=v+bd+eps
    es=elementary(v,n)
    if min(es[1:])<=0:return in_gamma_sample(d,n)
    return v

def setup(d,q):
    bs=list(combinations(range(d),q));ps=list(combinations(range(d),q-1))
    ix={b:a for a,b in enumerate(bs)}
    sets=list(map(set,bs))
    Q=np.array([[(-1)**q if not x.intersection(y) else 0 for y in sets]for x in sets],dtype=float)
    def matrices(v):
        L=np.zeros((len(bs),len(ps)))
        for col,J in enumerate(ps):
            for i in range(d):
                if i not in J:L[ix[tuple(sorted((*J,i)))],col]=v[i]
        Z=null_space(L.T@Q)
        H=Z.T@Q@Z
        return np.linalg.eigvalsh(H),L,Q,Z
    return matrices

results=[]
for d,n,count in [(6,4,300),(8,6,500),(9,6,500),(10,6,300),(10,8,50)]:
    q=n//2
    probe=setup(d,q)
    hvals=probe(np.ones(d))[0]
    worst=1e10;wv=None
    for trial in range(count):
        v=in_gamma_sample(d,n)
        eigs,*_=probe(v)
        if eigs[0]<worst:worst=float(eigs[0]);wv=v.tolist()
        if eigs[0]<-1e-7:
            print('COUNTEREXAMPLE_CANDIDATE',d,n,trial,worst,wv,flush=True)
            break
    item={'d':d,'n':n,'samples':trial+1,'h_control_min':float(hvals[0]),'minimum_seen':worst,'lambda':wv}
    results.append(item);print(json.dumps(item),flush=True)
Path('/workspace/scratch/5bf771930fc0/TOME_II_B/records/ch04_s2_statement_first_boolean_search_2026-12-05.json').write_text(json.dumps(results,indent=2)+'\n')
