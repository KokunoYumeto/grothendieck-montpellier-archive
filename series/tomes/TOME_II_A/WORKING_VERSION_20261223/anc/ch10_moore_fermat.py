# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: the coefficient reductions on the Fermat remainder R_c: 1,085 coefficients and 47,349 monomials, the coefficient of prod x_g, the 112 remaining supports and the nine character phases.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_moore_fermat.py    Needs: sympy
# Fermat remainder of the Moore determinant (Ch. 10, lem DE-Fermat-coefficient-reductions and lem DE-Fermat-affine-lines).
import itertools, time, sys
from collections import defaultdict
T0=time.time()
def log(*a): print(*a,"  [%.1fs]"%(time.time()-T0)); sys.stdout.flush()
G=[(i,j) for i in range(3) for j in range(3)]
idx={g:n for n,g in enumerate(G)}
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
mons=[k for k,val in mon.items() if val]
log("D_c monomials:",len(mons))
# expansions of (sum_{g!=0} x_g^3)^q mod 2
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
for u,v in mons:
    q,r=divmod(v[0],3)
    for m in SP[q]:
        x=list(v); x[0]=r
        x=[x[i]+m[i] if i>0 else x[0] for i in range(9)]
        rem[(u,tuple(x))]^=1
rmons=[k for k,val in rem.items() if val]
byx=defaultdict(list)
for u,x in rmons: byx[x].append(u)
log("R_c: coefficient polynomials",len(byx),"; monomials",len(rmons),"  (text: 1085, 47349)")
def P_(terms): return set(terms)
def pmul(A,B):
    r=defaultdict(int)
    for a in A:
        for b in B: r[tuple(x+y for x,y in zip(a,b))]^=1
    return {k for k,val in r.items() if val}
def padd(A,B): return set(A)^set(B)
def var(g,e=1):
    t=[0]*9; t[idx[g]]=e; return {tuple(t)}
ONE={tuple([0]*9)}
s3=set()
for g in G: s3=padd(s3,var(g,3))
cube=lambda A: pmul(pmul(A,A),A)
allx=tuple([1]*9)
print("coefficient of prod x_g is (sum c_g^3)^3:",set(byx[allx])==cube(s3))
coefsets=[set(us) for us in byx.values()]
for v in [(0,1),(1,0),(1,1),(1,2)]:
    H=[(0,0),v,add(v,v)]
    cos=set(); PH=set()
    for g0 in G:
        cs=frozenset(idx[add(g0,h)] for h in H)
        if cs in cos: continue
        cos.add(cs)
        pr=ONE
        for n in cs: pr=pmul(pr,var(G[n]))
        PH=padd(PH,pr)
    print("direction",v,": P_H^3 is a remainder coefficient:",cube(PH) in coefsets)
# supports
bad=0; good=[]
for mask in range(1,512):
    S={n for n in range(9) if mask>>n&1}
    single=False
    for x,us in byx.items():
        res=[u for u in us if all(u[n]==0 for n in range(9) if n not in S)]
        if len(res)==1: single=True; break
    if single: bad+=1
    else: good.append(frozenset(S))
from collections import Counter
log("supports excluded:",bad,"; remaining:",len(good),"; sizes:",dict(sorted(Counter(len(S) for S in good).items())),"  (text: 399, 112 = 36,54,12,9 and the full support)")
def restrict(S):
    out=defaultdict(set)
    for x,us in byx.items():
        for u in us:
            if all(u[n]==0 for n in range(9) if n not in S): out[x]^={u}
    return [s for s in out.values() if s]
def strip(P):
    m=[min(t[n] for t in P) for n in range(9)]
    return frozenset(tuple(t[n]-m[n] for n in range(9)) for t in P)
S2=frozenset({idx[(0,1)],idx[(0,2)]}); S4=frozenset(idx[g] for g in [(0,1),(0,2),(1,0),(2,0)]); S6=frozenset(idx[(i,j)] for i in (1,2) for j in range(3))
c3=lambda g: var(g,3)
targets2=[cube(padd(c3((0,1)),c3((0,2))))]
targets4=[pmul(padd(c3((0,1)),c3((0,2))),pmul(c3((1,0)),c3((2,0)))), pmul(padd(c3((1,0)),c3((2,0))),pmul(c3((0,1)),c3((0,2))))]
A=[(1,i) for i in range(3)]; B=[(2,i) for i in range(3)]
pA=pmul(pmul(var(A[0]),var(A[1])),var(A[2])); pB=pmul(pmul(var(B[0]),var(B[1])),var(B[2]))
t6=[cube(padd(pA,pB))]
ss=set()
for g in A+B: ss=padd(ss,c3(g))
t6.append(cube(ss))
for rr in range(3):
    P=ONE
    for i in range(3): P=pmul(P,padd(c3(A[i]),c3(B[(i+rr)%3])))
    t6.append(P)
for name,S,tg in (("two",S2,targets2),("four",S4,targets4),("six",S6,t6)):
    rs=restrict(S); ex={frozenset(P) for P in rs}; up={strip(P) for P in rs}
    print(name+"-point: displayed coefficients occur exactly:",[frozenset(t) in ex for t in tg],"; up to monomial factor:",[strip(t) in up for t in tg])
# phases on the eight-support remainder
S8=frozenset(set(range(9))-{idx[(0,0)]})
r8=restrict(S8)
reps=[(0,1),(1,0),(1,1),(1,2)]; negs=[sub((0,0),v) for v in reps]
goodph=[]
for rs_ in itertools.product(range(3),repeat=4):
    allzero=True
    for P in r8:
        acc=defaultdict(lambda:[0,0,0])
        for u in P:
            ph=sum(rs_[i]*u[idx[reps[i]]] for i in range(4))%3
            dm=tuple(u[idx[reps[i]]]+u[idx[negs[i]]] for i in range(4))
            acc[dm][ph]^=1
        if any(not(a[0]==a[1]==a[2]) for a in acc.values()): allzero=False; break
    if allzero: goodph.append(rs_)
chars=sorted(tuple((l1*v[0]+l2*v[1])%3 for v in reps) for l1 in range(3) for l2 in range(3))
print("eight-support remainder: phase choices giving zero:",len(goodph),"; exactly the characters:",sorted(goodph)==chars)
# affine group order
aff=0
for M in itertools.product(range(3),repeat=4):
    if (M[0]*M[3]-M[1]*M[2])%3: aff+=1
print("|AGL_2(F_3)| =",aff*9)
# line configurations: one line per direction
lines_by_dir={}
for v in reps:
    ls=set()
    for g0 in G: ls.add(frozenset(idx[add(g0,h)] for h in [(0,0),v,add(v,v)]))
    lines_by_dir[v]=sorted(ls,key=sorted)
conc=0; triple=0; other=0
for choice in itertools.product(*[lines_by_dir[v] for v in reps]):
    cnt=Counter(n for ln in choice for n in ln)
    mx=max(cnt.values())
    if mx==4: conc+=1
    elif mx==3 and sum(1 for c_ in cnt.values() if c_==3)==1: triple+=1
    else: other+=1
print("configurations: concurrent",conc,"; unique triple point",triple,"; other",other,"  (text: 9, 72, 0)")
log("done")
# the 3x3 block determinant (83): entries gamma_{a-b} y_{a+b}, a,b in F_3
import sympy as sp
g0,g1,g2,y0,y1,y2=sp.symbols('g0 g1 g2 y0 y1 y2')
gm=[g0,g1,g2]; ym=[y0,y1,y2]
M=sp.Matrix(3,3,lambda a,b: gm[(a-b)%3]*ym[(a+b)%3])
det=sp.Poly(sp.expand(M.det()),*gm,*ym,modulus=2)
claim=sp.Poly(g0*g1*g2*(y0**3+y1**3+y2**3)+(g0**3+g1**3+g2**3)*y0*y1*y2,*gm,*ym,modulus=2)
print("block determinant (83):",det==claim)
