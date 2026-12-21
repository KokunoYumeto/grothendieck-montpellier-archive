# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: the global witness certificates over F_64 for the three witness sections (contact03, line, nonline): det S, Q(s), rank M(s)=8, the differentials at P, Q, R, the jet rows and the packet relations.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_collide.py contact03 ; python3 ch10_collide.py line ; python3 ch10_collide.py nonline    Needs: none (Python 3)
import sys, time, json, itertools
sys.path.insert(0,'.')
from ch10_f64 import *
from ch10_gb64 import *
F4=[0,1,OMEGA,mul(OMEGA,OMEGA)]
E3=[None]+[(a,c) for a in F4 for c in F4 if on((a,c))]
def hom(P):   # [Z,X,Y]
    return (0,0,1) if P is None else (1,P[0],P[1])
def nullspace(rows,n):
    M=[r[:] for r in rows]; piv=[]; r=0
    for c in range(n):
        p=None
        for i in range(r,len(M)):
            if M[i][c]: p=i; break
        if p is None: continue
        M[r],M[p]=M[p],M[r]; iv=inv(M[r][c]); M[r]=[mul(iv,x) for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]:
                f=M[i][c]; M[i]=[M[i][k]^mul(f,M[r][k]) for k in range(n)]
        piv.append(c); r+=1
    free=[c for c in range(n) if c not in piv]
    basis=[]
    for fc in free:
        v=[0]*n; v[fc]=1
        for i,pc in enumerate(piv): v[pc]=M[i][fc]
        basis.append(v)
    return basis
def tmatrix(g):
    rows=[]
    for P in E3:
        a=hom(P); b=hom(add(P,g))
        # T a ~ b : minors b_k (Ta)_l - b_l (Ta)_k = 0 ; unknown T[r][c] index 3r+c
        for k,l in [(0,1),(0,2),(1,2)]:
            row=[0]*9
            for c in range(3):
                row[3*l+c]^=mul(b[k],a[c]); row[3*k+c]^=mul(b[l],a[c])
            rows.append(row)
    ns=nullspace(rows,9)
    assert len(ns)==1, len(ns)
    v=ns[0]; f=next(x for x in v if x); v=[div(x,f) for x in v]
    return [v[0:3],v[3:6],v[6:9]]
ALL=[None]+[(a,c) for a in range(64) for c in range(64) if on((a,c))]
TM={}
for g in E3:
    T=tmatrix(g)
    ok=True
    for P in ALL:
        a=hom(P); b=hom(add(P,g)); Ta=[mul(T[r][0],a[0])^mul(T[r][1],a[1])^mul(T[r][2],a[2]) for r in range(3)]
        if any(mul(b[k],Ta[l])^mul(b[l],Ta[k]) for k,l in [(0,1),(0,2),(1,2)]) or not any(Ta): ok=False
    assert ok
    TM[g]=T
print("translation matrices: 9 found, each agrees with translation at all 81 points of E(F_64)", flush=True)
def bm(P): return add(P,iota(P))
K=[(neg(bm(T)),T) for T in E3]
NZ=[g for g in K if g!=(None,None)]
G=((58,59),(0,0)); H=((mul(OMEGA,OMEGA),mul(OMEGA,OMEGA)),(1,OMEGA))
def gadd(P,g): return (add(P[0],g[0]),add(P[1],g[1]))
def gneg(g): return (neg(g[0]),neg(g[1]))
one={(0,0,0,0):1}
VX={(1,0,0,0):1}; VY={(0,1,0,0):1}; VU={(0,0,1,0):1}; VV={(0,0,0,1):1}
def const(c): return {(0,0,0,0):c} if c else {}
def chartvec(j,first):
    a,b=(VX,VY) if first else (VU,VV)
    return [one,a,b] if j==0 else [b,a,one]
def linmap(T,vec):
    out=[]
    for r in range(3):
        acc={}
        for c in range(3):
            if T[r][c]: acc=padd(acc,pscale(vec[c],T[r][c]))
        out.append(acc)
    return out
def fsec(s,ci,cj,g):
    B=linmap(TM[g[0]],chartvec(ci,True)); D=linmap(TM[g[1]],chartvec(cj,False))
    acc={}
    for r in range(3):
        for c in range(3):
            if s[3*r+c]: acc=padd(acc,pscale(pmul(B[r],D[c]),s[3*r+c]))
    return acc
def dvar(f,k):
    out={}
    for m,c in f.items():
        if m[k]%2==1:
            mm=list(m); mm[k]-=1; out[tuple(mm)]=out.get(tuple(mm),0)^c
    return {m:c for m,c in out.items() if c}
def d1(f): return padd(dvar(f,0), pmul({(2,0,0,0):1},dvar(f,1)))
def d2(f): return padd(dvar(f,2), pmul({(0,0,2,0):1},dvar(f,3)))
E1={(0,2,0,0):1,(0,1,0,0):1,(3,0,0,0):1}; E2={(0,0,0,2):1,(0,0,0,1):1,(0,0,3,0):1}
def evalp(f,pt):
    r=0
    for m,c in f.items():
        t=c
        for k in range(4): t=mul(t,pw(pt[k],m[k]))
        r^=t
    return r
def chartpt(P,ci,cj):
    (x,y),(u,v)=P
    a=(x,y) if ci==0 else (div(x,y),inv(y))
    b=(u,v) if cj==0 else (div(u,v),inv(v))
    return (a[0],a[1],b[0],b[1])
def nf_pow32(f,GB):
    # NF(f^32) via repeated squaring of normal forms
    r=nf(f,GB)
    for _ in range(5): r=nf(pmul(r,r),GB)
    return r
def run(name,s,pts,startidx=None):
    t0=time.time(); res={"source":0,"pairs_unit":0,"triples_unit":0,"pair_nonunit_ok":0,"triple_nonunit_ok":0,"problems":[]}
    I0=(None,None)
    P=pts.get("P"); Q=pts.get("Q"); R=pts.get("R")
    named=[p for p in (P,Q,R) if p]
    for ci in (0,1):
        for cj in (0,1):
            f=fsec(s,ci,cj,I0)
            # source
            GB=groebner([E1,E2,f,d1(f),d2(f)])
            if is_unit(GB): res["source"]+=1
            else: res["problems"].append(("source",ci,cj))
            # pairs
            for g in NZ:
                fg=fsec(s,ci,cj,g)
                tang=padd(pmul(d1(f),d2(fg)),pmul(d2(f),d1(fg)))
                gens=[E1,E2,f,fg,tang]
                GB=groebner(gens)
                if is_unit(GB): res["pairs_unit"]+=1; continue
                supp=[T for T in named if gadd(T,g) in named and gadd(T,g)!=T]
                exp_pt=None
                if g==G: exp_pt=P
                elif g==gneg(G): exp_pt=Q
                if exp_pt is None:
                    res["problems"].append(("pair nonunit unexpected",ci,cj,g)); continue
                cp=chartpt(exp_pt,ci,cj)
                ok=all(evalp(h,cp)==0 for h in gens)
                for k,var in enumerate([VX,VY,VU,VV]):
                    r=padd(nf_pow32(var,GB),const(pw(cp[k],32)))
                    if r: ok=False
                if ok: res["pair_nonunit_ok"]+=1
                else: res["problems"].append(("pair support",ci,cj,g))
            # triples
            for g,h in itertools.combinations(NZ,2):
                fg=fsec(s,ci,cj,g); fh=fsec(s,ci,cj,h)
                gens=[E1,E2,f,fg,fh]
                GB=groebner(gens)
                A=[T for T in named if gadd(T,g) in named and gadd(T,h) in named]
                if is_unit(GB):
                    res["triples_unit"]+=1
                    if A: res["problems"].append(("triple unit but A nonempty",ci,cj))
                    continue
                if not A:
                    res["problems"].append(("triple nonunit unexpected",ci,cj,g,h)); continue
                cps=[chartpt(T,ci,cj) for T in A]
                ok=all(evalp(hh,cp)==0 for hh in gens for cp in cps)
                # separating linear form l = x + a y + a^2 u + a^3 v
                for alpha in range(64):
                    coef=[1,alpha,pw(alpha,2),pw(alpha,3)]
                    vals=[0]*len(cps)
                    for i,cp in enumerate(cps):
                        vv=0
                        for k in range(4): vv^=mul(coef[k],cp[k])
                        vals[i]=vv
                    if len(set(vals))==len(vals): break
                L32=nf(padd(padd(pscale(nf_pow32(VX,GB),1),pscale(nf_pow32(VY,GB),pw(alpha,32))),padd(pscale(nf_pow32(VU,GB),pw(alpha,64)),pscale(nf_pow32(VV,GB),pw(alpha,96)))),GB)
                prod=one
                for a in vals: prod=nf(pmul(prod,padd(L32,const(pw(a,32)))),GB)
                if prod: ok=False
                # interpolation p_w(l) with p_w(vals_i)=coord_i ; check (w - p_w(l))^32 in I  => NF(w^32) = p_w^{(32)}(L32)
                for k,var in enumerate([VX,VY,VU,VV]):
                    # Lagrange: p(t)=sum_i c_i prod_{j!=i}(t-a_j)/(a_i-a_j)
                    m=len(vals); coeffs=[0]*m
                    for i in range(m):
                        num=[1]; den=1
                        for j in range(m):
                            if j==i: continue
                            num=[ (num[t-1] if t>0 else 0) ^ (mul(num[t],vals[j]) if t<len(num) else 0) for t in range(len(num)+1)]
                            den=mul(den,vals[i]^vals[j])
                        sc=div(cps[i][k],den)
                        for t in range(len(num)): coeffs[t]^=mul(sc,num[t])
                    # evaluate p^{(32)} at L32: sum coeffs[t]^32 * L32^t
                    acc={}; Lp=one
                    for t in range(m):
                        if coeffs[t]: acc=padd(acc,pscale(Lp,pw(coeffs[t],32)))
                        Lp=nf(pmul(Lp,L32),GB)
                    r=nf(padd(nf_pow32(var,GB),acc),GB)
                    if r: ok=False
                if ok: res["triple_nonunit_ok"]+=1
                else: res["problems"].append(("triple support",ci,cj,g,h))
    res["seconds"]=round(time.time()-t0,1)
    return res
if __name__=="__main__":
    which=sys.argv[1]
    curves={
     "contact03":((38,14,10,47,47,43,30,4,8),{"P":((17,52),(8,53)),"Q":((18,35),(19,10))}),
     "line":((24,2,49,5,40,45,54,16,46),{"P":((24,23),(56,26)),"Q":((51,23),(23,34)),"R":((57,25),(55,21))}),
     "nonline":((37,55,55,1,1,2,61,1,5),{"P":((3,44),(14,44)),"Q":((18,34),(50,30)),"R":((12,26),(25,53))}),
    }
    s,pts=curves[which]
    out=run(which,s,pts)
    print(which,json.dumps(out,default=str),flush=True)
