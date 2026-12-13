"""Targeted diagonal-prefix search for a higher Lefschetz singularity.

A has residual degree five. Q_{A(R+t h)} in exterior degree four is
computed on the entire paired Boolean sector. An interior real pencil root
strictly beyond the scalar boundary would be a genuine S2 failure.
Floating diagnostics only. No project mathematical source is read.
"""
from itertools import combinations
from pathlib import Path
import json, math, time
import numpy as np
from scipy.linalg import eigvals, eigvalsh

ROOT=Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
rng=np.random.default_rng(202612055)

def wedge(A,v,d):
    out={}
    for mask,c in A.items():
        for i in range(d):
            if not (mask>>i)&1:
                m=mask|(1<<i);out[m]=out.get(m,0.)+c*v[i]
    size=max(abs(a) for a in out.values())
    return {m:a/size for m,a in out.items()}

def shift_poly(A,v,d):
    degree=d-next(iter(A)).bit_count()
    out=np.zeros(degree+1)
    for mask,a in A.items():
        out+=a*np.poly(-np.array([v[i] for i in range(d) if not(mask>>i)&1]))
    return out/out[0]

def interior(A,d):
    for attempt in range(20):
        v=rng.normal(size=d)*rng.lognormal(0,.6,size=d)
        v-=v.mean();v/=max(np.linalg.norm(v)/np.sqrt(d),1e-10)
        roots=np.roots(shift_poly(A,v,d))
        if np.max(abs(roots.imag))>2e-5:
            continue
        v+=np.max(roots.real)+10**rng.uniform(-2.5,0)
        v/=np.linalg.norm(v)/np.sqrt(d)
        return v
    raise ArithmeticError('Could not robustly resolve real scalar roots')

def tensor(A,d):
    pairs=[sum(1<<i for i in I) for I in combinations(range(d),2)]
    full=(1<<d)-1;N=len(pairs)
    T=np.zeros((d,N,N))
    for a,I in enumerate(pairs):
        for b in range(a+1,N):
            J=pairs[b]
            if I&J:continue
            complement=full^(I|J)
            for i in range(d):
                if (complement>>i)&1:
                    T[i,a,b]=T[i,b,a]=A.get(complement^(1<<i),0.)
    return T

results=[]
for d,samples in [(8,600),(10,600),(12,400)]:
    start=time.monotonic();worst=-float('inf');winner=None
    completed=0;bad_roots=0;max_imaginary_count=0;failure=None
    for trial in range(samples):
        A={1<<i:1. for i in range(d)};factors=[np.ones(d)]
        for _ in range(d-6):
            v=interior(A,d);factors.append(v.copy());A=wedge(A,v,d)
        T=tensor(A,d);Qh=T.sum(axis=0)
        signature=eigvalsh(Qh)
        if signature[d-1] < -1e-7*max(abs(signature)):
            failure='Unexpected extra negative eigenvalue already at h'
            winner={'factors':[v.tolist() for v in factors],
                    'spectrum_at_h':signature.tolist()}
            completed=trial+1;break
        R=rng.normal(size=d)*rng.lognormal(0,.5,size=d)
        R-=R.mean();R/=np.linalg.norm(R)/np.sqrt(d)
        scalar=np.roots(shift_poly(A,R,d))
        if max(abs(scalar.imag))>2e-5:
            bad_roots+=1;continue
        boundary=max(scalar.real)
        QR=np.einsum('i,ijk->jk',R,T)
        roots=eigvals(-QR,Qh)
        finite=roots[np.isfinite(roots)]
        real=finite[abs(finite.imag)<1e-6*(1+abs(finite.real))].real
        max_imaginary_count=max(max_imaginary_count,len(finite)-len(real))
        excess=max(real)-boundary
        completed=trial+1
        if excess>worst:
            worst=float(excess)
            winner={'factors':[v.tolist() for v in factors], 'R':R.tolist(),
                    'scalar_boundary':float(boundary),
                    'largest_real_pencil_root':float(max(real)),
                    'scalar_polynomial':shift_poly(A,R,d).tolist()}
        if excess>1e-5:
            failure='Candidate interior higher Lefschetz singularity';break
    result={'d':d,'prefix_A_length':d-5,'new_residual_degree':4,
            'Boolean_dimension':math.comb(d,2),'completed':completed,
            'rejected_scalar_root_calculations':bad_roots,
            'maximum_real_root_excess':worst,
            'maximum_nonreal_pencil_roots':max_imaginary_count,
            'candidate_failure':failure,'worst_data':winner,
            'elapsed_seconds':time.monotonic()-start}
    results.append(result);print(json.dumps(result),flush=True)
    (ROOT/'records/ch04_s2_postfreeze_degree4_boolean_pencil_2026-12-05.json').write_text(json.dumps(results,indent=2)+'\n')
