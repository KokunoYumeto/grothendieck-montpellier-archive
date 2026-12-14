"""Finite check of alternating-grid pushouts.
Enumerate the proposed target category directly, then count lifts of arbitrary
arrows through each corner to test the pushout formula. Work over Q.
"""
from itertools import product
from collections import Counter
import sympy as sp
import json
def grid(n):
    X=list(product(range(2),range(2*n+1)))
    A=[z for z in X if not z[0] or z[1] in (0,2*n)]
    L=[z for z in X if z not in A]
    def le(x,y):
        return x[0]<=y[0] and (x[1]==y[1] or x[1]%2==0 and abs(x[1]-y[1])==1)
    def F(w):return 'z' if w==(0,0) else 'b' if w==(1,0) else 'a'
    core='xzab';D=list(core+'s')
    objects=D+L
    def hom(x,y):
        if x==y:return [(x,y,0)]
        if x in D and y in D:
            if x=='x' and y=='z':return [(x,y,0),(x,y,1)]
            if y=='s' or x in 'xz' and y in 'ab':return [(x,y,0)]
        if x in L and y in L and le(x,y):return [(x,y,0)]
        if x in D and y in L:
            if (y[1]==1 and x!='s') or (y[1]>1 and x in 'xza'):return [(x,y,0)]
        return []
    def mul(f,g):
        assert f[1]==g[0]
        if f[0]==f[1]:return g
        if g[0]==g[1]:return f
        uv=hom(f[0],g[1]);assert len(uv)==1
        return uv[0]
    mor=[f for a,b in product(objects,repeat=2) for f in hom(a,b)]
    triples=0
    for f,g,h in product(mor,repeat=3):
        if f[1]==g[0] and g[1]==h[0]:
            triples+=1;assert mul(mul(f,g),h)==mul(f,mul(g,h))
    # Count components by the kernel of the transpose of the incidence matrix.
    crossing=0
    for d,k in product(D,L):
        wt=[(w,f) for w in A if le(w,k) for f in hom(d,F(w))]
        G=sp.zeros(len(wt),len(wt))
        for i,(w,f) in enumerate(wt):
            for j,(v,g) in enumerate(wt):
                if i!=j and le(w,v) and mul(f,hom(F(w),F(v))[0])==g:
                    G[i,i]+=1;G[j,j]+=1;G[i,j]-=1;G[j,i]-=1
        assert len(wt)-G.rank()==len(hom(d,k))
        crossing+=len(hom(d,k))
    # Nondegenerate simplices, recording objects as (x,) in degree zero.
    arrows=[f for f in mor if f[0]!=f[1]]
    sim=[[(x,) for x in objects],[(f,) for f in arrows]]
    while sim[-1]:
        sim.append([p+(g,) for p in sim[-1] for g in arrows if p[-1][1]==g[0]])
    ranks=[0]
    for i in range(1,len(sim)):
        bd=sp.zeros(len(sim[i-1]),len(sim[i]))
        for j,p in enumerate(sim[i]):
            faces=([(p[0][1],),(p[0][0],)] if i==1 else [p[1:]]+[p[:m-1]+(mul(p[m-1],p[m]),)+p[m+1:] for m in range(1,i)]+[p[:-1]])
            for l,y in enumerate(faces): bd[sim[i-1].index(y),j]+=(-1)**l
        ranks.append(bd.rank())
    betti=[len(s)-ranks[i]-ranks[i+1] for i,s in enumerate(sim[:-1])]
    assert betti[:4]==[1,0,0,1] and not any(betti[4:])
    return dict(n=n,source=[len(X),sum(le(x,y) for x,y in product(X,repeat=2))],target=[len(objects),len(mor)],crossing=crossing,triples=triples,betti=betti,ranks=ranks)
print(json.dumps([grid(i) for i in range(1,4)]))

