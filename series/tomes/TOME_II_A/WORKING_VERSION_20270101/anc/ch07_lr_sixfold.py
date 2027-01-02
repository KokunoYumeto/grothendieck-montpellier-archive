# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 7: thm-p4-sixfold: the dimension counts by torus-weight blocks over GF(p), for p=2,3,5,7.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch07_lr_sixfold.py    Needs: none (Python 3)
# Lauritzen-Rao sixfold count: dim of bidegree (m,3p-2) of k[x,z]/(z^p, sum x_i z_i), m=p-2,
# by torus-weight blocks over GF(p); and dim ker D=sum z_i d/du_i on bidegree (m,m) (ordinary polys).
import itertools, sys
from collections import defaultdict
def monos(n,deg,cap=None):
    out=[]
    for e in itertools.product(range(deg+1),repeat=n):
        if sum(e)==deg and (cap is None or max(e)<cap): out.append(e)
    return out
def rank_mod(rows,ncols,p):
    rows=[r[:] for r in rows]; r=0
    for c in range(ncols):
        piv=None
        for i in range(r,len(rows)):
            if rows[i][c]%p: piv=i;break
        if piv is None: continue
        rows[r],rows[piv]=rows[piv],rows[r]
        inv=pow(rows[r][c],p-2,p)
        rows[r]=[(v*inv)%p for v in rows[r]]
        for i in range(len(rows)):
            if i!=r and rows[i][c]%p:
                f=rows[i][c]; rows[i]=[(a-f*b)%p for a,b in zip(rows[i],rows[r])]
        r+=1
    return r
def quotient_dim(p):
    m=p-2
    tgt=[(a,b) for a in monos(4,m) for b in monos(4,3*p-2,cap=p)]
    src=[(a,b) for a in (monos(4,m-1) if m>=1 else []) for b in monos(4,3*p-3,cap=p)]
    wt=lambda a,b: tuple(bb-aa for aa,bb in zip(a,b))
    T=defaultdict(list); S=defaultdict(list)
    for t in tgt: T[wt(*t)].append(t)
    for s in src: S[wt(*s)].append(s)
    tot=0
    for w,ts in T.items():
        idx={t:i for i,t in enumerate(ts)}
        rows=[]
        for (a,b) in S.get(w,[]):
            row=[0]*len(ts)
            for i in range(4):
                a2=list(a);a2[i]+=1;b2=list(b);b2[i]+=1
                if b2[i]<p: row[idx[(tuple(a2),tuple(b2))]]+=1
            rows.append(row)
        tot+=len(ts)-(rank_mod(rows,len(ts),p) if rows else 0)
    return tot
def kerD_dim(p,m):
    src=[(a,b) for a in monos(4,m) for b in monos(4,m)]
    tgt=[(a,b) for a in monos(4,m-1) for b in monos(4,m+1)]
    wt=lambda a,b: tuple(aa+bb for aa,bb in zip(a,b))
    S=defaultdict(list); T=defaultdict(list)
    for s in src: S[wt(*s)].append(s)
    for t in tgt: T[wt(*t)].append(t)
    tot=0
    for w,ss in S.items():
        ts=T.get(w,[]); idx={t:i for i,t in enumerate(ts)}
        # columns = source monomials; matrix rows = target coords; rank of D on this block
        cols=[]
        for (a,b) in ss:
            col=[0]*len(ts)
            for i in range(4):
                if a[i]>0:
                    a2=list(a);a2[i]-=1;b2=list(b);b2[i]+=1
                    col[idx[(tuple(a2),tuple(b2))]]+=a[i]
            cols.append(col)
        rk=rank_mod(cols,len(ts),p) if ts else 0
        tot+=len(ss)-rk
    return tot
for p in (2,3,5,7):
    print("p",p,"quotient",quotient_dim(p),"kerD",kerD_dim(p,p-2),"formula",(p-1)*p*p*(p+1)//12)
print("m=p=2 kerD",kerD_dim(2,2),"Plucker h0(O(2))",21-1)
