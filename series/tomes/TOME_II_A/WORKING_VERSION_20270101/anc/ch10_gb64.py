# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: helper module: a Buchberger algorithm over F_64 in grevlex order (imported by ch10_collide.py).
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_gb64.py    Needs: none (Python 3)
# Buchberger over F_64 in 4 variables (x,y,u,v), grevlex x>y>u>v. Polynomials: dict mono(tuple)->coeff
import sys; sys.path.insert(0,'.')
from ch10_f64 import EXP, LOG, inv, pw
MT=[[0]*64 for _ in range(64)]
for a in range(1,64):
    for b in range(1,64): MT[a][b]=EXP[LOG[a]+LOG[b]]
INV=[0]+[inv(a) for a in range(1,64)]
def key(m): return (m[0]+m[1]+m[2]+m[3], -m[3], -m[2], -m[1], -m[0])
def lm(f): return max(f, key=key)
def padd(f,g):
    h=dict(f)
    for m,c in g.items():
        d=h.get(m,0)^c
        if d: h[m]=d
        else: h.pop(m,None)
    return h
def pmul(f,g):
    h={}
    for m1,c1 in f.items():
        for m2,c2 in g.items():
            m=(m1[0]+m2[0],m1[1]+m2[1],m1[2]+m2[2],m1[3]+m2[3])
            d=h.get(m,0)^MT[c1][c2]
            if d: h[m]=d
            else: h.pop(m,None)
    return h
def pscale(f,c,mono=(0,0,0,0)):
    if c==0: return {}
    return {(m[0]+mono[0],m[1]+mono[1],m[2]+mono[2],m[3]+mono[3]):MT[cc][c] for m,cc in f.items()}
def monic(f):
    if not f: return f
    c=INV[f[lm(f)]]
    return {m:MT[cc][c] for m,cc in f.items()}
def divides(a,b): return a[0]<=b[0] and a[1]<=b[1] and a[2]<=b[2] and a[3]<=b[3]
def mdiv(b,a): return (b[0]-a[0],b[1]-a[1],b[2]-a[2],b[3]-a[3])
def mlcm(a,b): return (max(a[0],b[0]),max(a[1],b[1]),max(a[2],b[2]),max(a[3],b[3]))
def reduce(f,G,LMs):
    # full reduction of f modulo G (monic polys with leading monomials LMs)
    f=dict(f); r={}
    while f:
        m=max(f,key=key); c=f[m]
        for g,gm in zip(G,LMs):
            if divides(gm,m):
                f=padd(f,pscale(g,c,mdiv(m,gm)))
                break
        else:
            r[m]=c; del f[m]
    return r
def groebner(F):
    G=[]; LMs=[]
    F=[monic(f) for f in F if f]
    pairs=[]
    def add_poly(h):
        hm=lm(h)
        # Gebauer-Moller update (simplified: product criterion + chain criterion)
        nonlocal pairs
        newp=[]
        for i,gm in enumerate(LMs):
            newp.append((mlcm(gm,hm),i))
        # chain criterion among new pairs: drop (i) if exists j with lcm(j) properly divides lcm(i)
        keep=[]
        for (L,i) in newp:
            if any(divides(L2,L) and L2!=L for (L2,j) in newp): continue
            keep.append((L,i))
        # remove duplicates with same lcm keeping one; product criterion
        seen=set(); keep2=[]
        for (L,i) in sorted(keep,key=lambda t:key(t[0])):
            if L in seen: continue
            seen.add(L)
            gm=LMs[i]
            if L==(gm[0]+hm[0],gm[1]+hm[1],gm[2]+hm[2],gm[3]+hm[3]): continue  # coprime
            keep2.append((L,i))
        n=len(G)
        # old pairs: drop (a,b) if hm divides lcm and lcm(a,h)!=L and lcm(b,h)!=L
        pairs=[(L,a,b) for (L,a,b) in pairs if not (divides(hm,L) and mlcm(LMs[a],hm)!=L and mlcm(LMs[b],hm)!=L)]
        G.append(h); LMs.append(hm)
        for (L,i) in keep2: pairs.append((L,i,n))
    for f in F:
        h=monic(reduce(f,G,LMs))
        if not h: continue
        if lm(h)==(0,0,0,0): return [{(0,0,0,0):1}]
        add_poly(h)
    while pairs:
        pairs.sort(key=lambda t:key(t[0]))
        L,a,b=pairs.pop(0)
        fa,fb=G[a],G[b]
        sp=padd(pscale(fa,1,mdiv(L,LMs[a])),pscale(fb,1,mdiv(L,LMs[b])))
        h=reduce(sp,G,LMs)
        if not h: continue
        h=monic(h)
        if lm(h)==(0,0,0,0): return [{(0,0,0,0):1}]
        add_poly(h)
    # interreduce to reduced GB
    # remove redundant
    idx=[i for i in range(len(G)) if not any(j!=i and divides(LMs[j],LMs[i]) and (LMs[j]!=LMs[i] or j<i) for j in range(len(G)))]
    G2=[G[i] for i in idx]; L2=[LMs[i] for i in idx]
    R=[]
    for i,g in enumerate(G2):
        others=[G2[j] for j in range(len(G2)) if j!=i]; ol=[L2[j] for j in range(len(G2)) if j!=i]
        R.append(monic(reduce(g,others,ol)))
    return R
def is_unit(GB): return len(GB)==1 and lm(GB[0])==(0,0,0,0)
def nf(f,GB): return reduce(f,GB,[lm(g) for g in GB])
