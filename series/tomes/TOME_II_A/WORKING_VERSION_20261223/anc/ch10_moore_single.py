# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: for every non-character phase choice on the eight-point support, an x-coefficient that is a single d-monomial with nonzero F_4 scalar, for D_c and for R_c.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_moore_single.py    Needs: sympy
# For every non-character phase choice on the eight-support: does some x-coefficient become ONE d-monomial with nonzero F_4 scalar?
# Checked for the determinant D_c and for the Fermat remainder R_c.
import itertools
from collections import defaultdict
G=[(i,j) for i in range(3) for j in range(3)]; idx={g:n for n,g in enumerate(G)}
def add(a,b): return ((a[0]+b[0])%3,(a[1]+b[1])%3)
def sub(a,b): return ((a[0]-b[0])%3,(a[1]-b[1])%3)
SUB=[[idx[sub(G[a],G[b])] for b in range(9)] for a in range(9)]
ADD=[[idx[add(G[a],G[b])] for b in range(9)] for a in range(9)]
mon=defaultdict(int)
for sig in itertools.permutations(range(9)):
    u=[0]*9; v=[0]*9
    for a in range(9):
        b=sig[a]; u[SUB[a][b]]+=1; v[ADD[a][b]]+=1
    mon[(tuple(u),tuple(v))]^=1
D=[k for k,val in mon.items() if val]
def sumpow(q):
    res={tuple([0]*9):1}
    for _ in range(q):
        new=defaultdict(int)
        for m,cf in res.items():
            for g in range(1,9):
                m2=list(m); m2[g]+=3; new[tuple(m2)]^=cf
        res={m:1 for m,cf in new.items() if cf}
    return list(res)
SP=[sumpow(q) for q in range(4)]
rem=defaultdict(int)
for u,v in D:
    q,r=divmod(v[0],3)
    for m in SP[q]:
        x=list(v); x[0]=r; x=[x[0]]+[x[i]+m[i] for i in range(1,9)]
        rem[(u,tuple(x))]^=1
R=[k for k,val in rem.items() if val]
reps=[(0,1),(1,0),(1,1),(1,2)]; negs=[sub((0,0),v) for v in reps]
chars={tuple((l1*v[0]+l2*v[1])%3 for v in reps) for l1 in range(3) for l2 in range(3)}
for name,P in (("D_c",D),("R_c",R)):
    byx=defaultdict(list)
    for u,x in P:
        if u[0]==0: byx[x].append(u)          # eight-support: c_0 = 0
    worst=None; ok=True
    for rs in itertools.product(range(3),repeat=4):
        if rs in chars: continue
        found=False
        for x,us in byx.items():
            acc=defaultdict(lambda:[0,0,0])
            for u in us:
                ph=sum(rs[i]*u[idx[reps[i]]] for i in range(4))%3
                dm=tuple(u[idx[reps[i]]]+u[idx[negs[i]]] for i in range(4))
                acc[dm][ph]^=1
            nz=[dm for dm,a in acc.items() if not(a[0]==a[1]==a[2])]
            if len(nz)==1: found=True; break
        if not found: ok=False; worst=rs; break
    print(name,": every one of the 72 non-character phase choices has a single-monomial coefficient:",ok, "" if ok else ("first failure "+str(worst)))
