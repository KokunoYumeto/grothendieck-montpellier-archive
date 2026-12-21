# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 8: prop-p1-coordinate-generators: the wedge action of S_d on Lambda^n(F_2^d/1), the elements R_I, and the orders of the generated groups (Schreier-Sims).
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch08_char2_generators.py    Needs: sympy
import itertools, sys, time
from sympy.combinatorics import Permutation, PermutationGroup
def glorder(h):
    o=1
    for i in range(h): o*=(2**h-2**i)
    return o
def run(n,d):
    m=d-1; l=m-n
    basis=[A for A in itertools.combinations(range(1,m+1),n)]
    idx={A:i for i,A in enumerate(basis)}; h=len(basis)
    E={i:(1<<(i-1)) for i in range(1,m+1)}; E[0]=(1<<m)-1
    def wedge(vecs):
        out=0
        for B in basis:
            M=[[(v>>(b-1))&1 for b in B] for v in vecs]
            # det mod 2 by elimination
            M=[r[:] for r in M]; det=1
            for c in range(n):
                p=next((r for r in range(c,n) if M[r][c]),None)
                if p is None: det=0;break
                M[c],M[p]=M[p],M[c]
                for r in range(c+1,n):
                    if M[r][c]: M[r]=[x^y for x,y in zip(M[r],M[c])]
            if det: out|=1<<idx[B]
        return out
    def perm_mat(sig):  # columns as bitmasks: image of basis vector i
        return [wedge([E[sig[i]] for i in A]) for A in basis]
    def apply(cols,v):
        out=0;i=0
        while v:
            if v&1: out^=cols[i]
            v>>=1;i+=1
        return out
    gens=[]
    for i in range(m):
        sig=list(range(m+1)); sig[i],sig[i+1]=sig[i+1],sig[i]; gens.append(perm_mat(sig))
    Rs=[]
    for I in itertools.combinations(range(2,m+1),n-1):
        w=0
        for a in range(2,m+1):
            if a not in I: w|=1<<idx[tuple(sorted(I+(a,)))]
        cols=[1<<i for i in range(h)]
        k=idx[tuple(sorted(I+(1,)))]; cols[k]^=w
        Rs.append(cols)
    # check (01) = prod R_I
    sig=list(range(m+1)); sig[0],sig[1]=1,0; P01=perm_mat(sig)
    prod=[1<<i for i in range(h)]
    for R in Rs: prod=[apply(R,c) for c in prod]
    ok01 = prod==P01
    # ell preserved?
    ellpres=all(bin(apply(R,1<<i)).count('1')%2==1 for R in Rs for i in range(h))
    pts=list(range(1,2**h))
    def toperm(cols): return Permutation([apply(cols,v)-1 for v in pts])
    G=PermutationGroup([toperm(c) for c in gens+Rs])
    t=time.time(); o=G.order()
    exp_gl=glorder(h); exp_st=2**(h-1)*glorder(h-1)
    print(f"n={n} d={d} m={m} h={h} l={l} (01)=prodR:{ok01} R_I preserve ell:{ellpres} |G0|={o} GL:{o==exp_gl} Stab:{o==exp_st} ({time.time()-t:.1f}s)",flush=True)
for n,d in [(2,4),(3,5),(4,6),(2,5),(2,6),(3,6)]:
    run(n,d)
