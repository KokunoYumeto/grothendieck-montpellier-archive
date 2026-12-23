# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: the two normal-form lemmas: the Pfaffian cubic of the normal-form trivector, its polar, and the 81x81 minor of the infinitesimal action.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_polar_minors.py    Needs: sympy
# Ch.10 two normal-form lemmas: Pfaffian cubic of the Rains-Sam normal-form trivector, its alternating polar B,
# and the 81x81 minor of the infinitesimal action matrix X -> X.B over F_2[a,b,c].
import itertools, sympy as sp
from functools import lru_cache
X=sp.symbols('X1:10'); a,b,c=sp.symbols('a b c')
GENS=list(X)+[a,b,c]
def trip(s):
    return tuple(sorted(int(ch) for ch in s))
BASE=['267','258','348','169','357','249','178','456']
def tensor(extra):
    T={}
    for t in BASE: T[trip(t)]=T.get(trip(t),0)+1
    for t,co in extra: T[trip(t)]=T.get(trip(t),0)+co
    return T
def contraction(T):
    C=[[0]*10 for _ in range(10)]
    for (i,j,k),co in T.items():
        for (p,q,r) in [(i,j,k),(j,i,k),(k,i,j)]:
            C[q][r]+=co*X[p-1]; C[r][q]+=co*X[p-1]
    return C
def pfaff(C,J):
    J=tuple(J)
    memo={}
    def rec(J):
        if not J: return sp.Integer(1)
        if J in memo: return memo[J]
        i=J[0]; tot=0
        for j in J[1:]:
            if C[i][j]!=0:
                rest=tuple(x for x in J if x not in (i,j))
                tot+=C[i][j]*rec(rest)
        r=sp.expand(tot); memo[J]=r; return r
    return rec(J)
def P2(e): return sp.Poly(sp.expand(e),*GENS,modulus=2)
def polar_and_cubic(T):
    C=contraction(T)
    cubics=[]
    for i in range(1,10):
        J=[j for j in range(1,10) if j!=i]
        p=P2(pfaff(C,J))
        qq,rr=sp.div(p,P2(X[i-1]))
        assert rr.is_zero, ("not divisible",i)
        cubics.append(qq)
    same=all((cc-cubics[0]).is_zero for cc in cubics)
    cub=cubics[0]
    B={}
    for mon,co in cub.terms():
        ex=mon[:9]
        if sorted(ex)==[0]*6+[1]*3:
            t=tuple(i+1 for i,e in enumerate(ex) if e==1)
            coef=sp.Poly(sp.Integer(co)*sp.prod([g**e for g,e in zip([a,b,c],mon[9:])]),a,b,c,modulus=2)
            B[t]=B.get(t,sp.Poly(0,a,b,c,modulus=2))+coef
    B={t:v for t,v in B.items() if not v.is_zero}
    return same,cub,B
def Bprinted(spec):
    B={}
    for t,co in spec:
        B[trip(t)]=B.get(trip(t),sp.Poly(0,a,b,c,modulus=2))+sp.Poly(co,a,b,c,modulus=2)
    return {t:v for t,v in B.items() if not v.is_zero}
# ---- GF(2)[a,b,c] polys as frozensets of exponent tuples
def topoly(p):
    s=set()
    for mon,co in p.terms():
        if int(co)%2: s^={mon}
    return frozenset(s)
def padd(p,q): return p^q
def pmul(p,q):
    s=set()
    for m in p:
        for n in q:
            s^={(m[0]+n[0],m[1]+n[1],m[2]+n[2])}
    return frozenset(s)
ONE=frozenset({(0,0,0)})
def action_matrix(B,deleted):
    rows=[t for t in itertools.combinations(range(1,10),3) if t not in deleted]
    ridx={t:i for i,t in enumerate(rows)}
    cols=[(u,v) for u in range(1,10) for v in range(1,10)]
    M=[[frozenset() for _ in cols] for _ in rows]
    for ci,(u,v) in enumerate(cols):
        for t,co in B.items():
            if v in t:
                nt=[u if x==v else x for x in t]
                if len(set(nt))<3: continue
                nt=tuple(sorted(nt))
                if nt in ridx:
                    M[ridx[nt]][ci]=padd(M[ridx[nt]][ci],topoly(co))
    return M
def unit_pivot_reduce(M):
    M=[row[:] for row in M]; n=len(M); used_r=set(); used_c=set(); piv=0
    while True:
        found=None
        for i in range(n):
            if i in used_r: continue
            for j in range(n):
                if j in used_c: continue
                if M[i][j]==ONE: found=(i,j); break
            if found: break
        if not found: break
        i,j=found; used_r.add(i); used_c.add(j); piv+=1
        for r in range(n):
            if r==i or r in used_r: continue
            f=M[r][j]
            if f:
                for cc in range(n):
                    if cc in used_c and cc!=j: continue
                    if M[i][cc]: M[r][cc]=padd(M[r][cc],pmul(f,M[i][cc]))
    rem_r=[i for i in range(n) if i not in used_r]; rem_c=[j for j in range(n) if j not in used_c]
    return piv,[[M[i][j] for j in rem_c] for i in rem_r]
def tosym(p): return sum((a**m[0]*b**m[1]*c**m[2] for m in p),sp.Integer(0))
for name,extra,Bspec,deleted,target in [
  ("two-rank zero",[('235',1),('147',a),('145',b),('134',c)],
   [('129',1),('138',1),('156',1),('179',1),('236',1),('259',1),('268',1),('349',1),('367',1),('457',1),
    ('134',a),('148',a),('157',a),('146',b),('126',c),('135',c)],[(4,6,7),(4,7,8),(5,7,8)],sp.Integer(1)),
  ("two-rank one",[('148',1),('147',a),('134',b)],
   [('158',1),('167',1),('179',1),('247',1),('259',1),('268',1),('349',1),('367',1),('457',1),
    ('148',a),('157',a),('126',b),('135',b)],[(1,2,3),(3,4,5),(3,5,6)],b**4)]:
    T=tensor(extra)
    same,cub,B=polar_and_cubic(T)
    Bp=Bprinted(Bspec)
    eqB=(set(B)==set(Bp)) and all((B[t]-Bp[t]).is_zero for t in B)
    print(name,": nine divisions agree:",same,"; polar B as printed:",eqB)
    M=action_matrix(B,set(deleted))
    piv,R=unit_pivot_reduce(M)
    print("   unit pivots:",piv,"; remaining block size:",len(R))
    if R:
        Ms=sp.Matrix([[tosym(e) for e in row] for row in R])
        d=sp.Poly(Ms.det(method='berkowitz'),a,b,c,modulus=2)
        print("   remaining block:",Ms.tolist())
        print("   det =",d.as_expr(),"; equals target:",(d-sp.Poly(target,a,b,c,modulus=2)).is_zero)
    else:
        print("   det = 1 (all unit pivots); equals target:",target==1)
