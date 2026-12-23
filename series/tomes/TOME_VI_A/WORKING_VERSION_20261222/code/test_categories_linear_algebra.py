# Linear algebra for the programs on test categories: invariant factors of integer matrices, rank modulo a prime.
import itertools, random
from fractions import Fraction
def snf_invariants(M):
    # integer matrix (list of rows) -> absolute values of the pivots of a diagonal form; all are 1 if and only if the cokernel is torsion free
    A=[r[:] for r in M]; m=len(A); n=len(A[0]) if m else 0; inv=[]; r0=0; cols=list(range(n))
    rows=[ {j:v for j,v in enumerate(r) if v} for r in A]
    rows=[r for r in rows if r]
    while rows:
        # choose the smallest absolute entry
        best=None
        for i,r in enumerate(rows):
            for j,v in r.items():
                if best is None or abs(v)<best[0]: best=(abs(v),i,j)
                if abs(v)==1: break
            if best[0]==1: break
        v,i,j=best; p=rows[i]
        # clear column j, then row
        dirty=False
        for k,r in enumerate(rows):
            if k!=i and j in r:
                q=r[j]//p[j]
                for c,x in p.items():
                    y=r.get(c,0)-q*x
                    if y: r[c]=y
                    elif c in r: del r[c]
                if j in r: dirty=True
        if dirty: 
            rows=[r for r in rows if r]; continue
        # clear the row by column operations
        rem={}
        for c,x in list(p.items()):
            if c!=j:
                y=x%p[j]
                if y: rem[c]=y
        if rem:
            np={j:p[j]}; np.update(rem); rows[i]=np
            continue
        inv.append(abs(p[j])); rows.pop(i); rows=[r for r in rows if r]
    return inv
def rank_mod(M,p):
    rows=[{j:v%p for j,v in enumerate(r) if v%p} for r in M]; rows=[r for r in rows if r]; rk=0
    piv={}
    for r in rows:
        while r:
            j=min(r)
            if j in piv:
                q=r[j]; b=piv[j]
                for c,x in b.items():
                    y=(r.get(c,0)-q*x)%p
                    if y: r[c]=y
                    elif c in r: del r[c]
            else:
                inv=pow(r[j],-1,p); piv[j]={c:x*inv%p for c,x in r.items()}; rk+=1; break
    return rk
