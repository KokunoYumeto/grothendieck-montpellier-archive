# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: the support lemma for the DE-Moore determinant: the 9! permutations give 55,296 monomials in 2,080 x-coefficients; the 400 supports with a single-monomial coefficient and the four affine families of the other 111.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_moore.py    Needs: sympy
# Moore-matrix support lemma (Ch. 10, lem DE-Moore-support), recomputed: det(c_{a-b} x_{a+b}) over G=F_3^2 in char 2.
import itertools, time, sys
from collections import defaultdict
T0=time.time()
def log(*a): print(*a,"  [%.1fs]"%(time.time()-T0)); sys.stdout.flush()
G=[(i,j) for i in range(3) for j in range(3)]          # lexicographic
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
log("monomials:",len(mons),"  (text: 55296)")
byx=defaultdict(list)
for u,v in mons: byx[v].append(u)
log("nonzero x-coefficients:",len(byx),"  (text: 2080)")
# support exclusion
bad=0; good=[]
for mask in range(1,512):
    S={n for n in range(9) if mask>>n&1}
    single=False
    for v,us in byx.items():
        res=[u for u in us if all(u[n]==0 for n in range(9) if n not in S)]
        if len(res)==1: single=True; break
    if single: bad+=1
    else: good.append(frozenset(S))
log("supports excluded by a single-monomial coefficient:",bad,"; remaining:",len(good),"  (text: 400, 111)")
# classify remaining supports
def is_sym_about_missing(S):
    return [h for h in range(9) if h not in S and all(idx[sub(add(G[h],G[h]),G[s])] in S for s in S)]
from collections import Counter
sizes=Counter(len(S) for S in good)
print("sizes of remaining supports:",dict(sorted(sizes.items())),"  (text: 2:36, 4:54, 6:12, 8:9)")
print("every remaining support is symmetric about a missing coordinate:",all(is_sym_about_missing(S) for S in good))
# expected families
pairs=set(); fours=set(); sixes=set(); eights=set()
for h in G:
    opp=[]
    for v in G:
        if v==(0,0): continue
        pr=frozenset({idx[add(h,v)],idx[sub(h,v)]})
        if pr not in opp: opp.append(pr)
    for pr in opp: pairs.add(pr)
    for p1,p2 in itertools.combinations(opp,2): fours.add(p1|p2)
    eights.add(frozenset(set(range(9))-{idx[h]}))
lines=set()
for h in G:
    for v in G:
        if v!=(0,0): lines.add(frozenset({idx[h],idx[add(h,v)],idx[add(h,add(v,v))]}))
for ln in lines: sixes.add(frozenset(set(range(9))-ln))
print("family sizes (pairs, fours, sixes, eights):",len(pairs),len(fours),len(sixes),len(eights))
print("remaining supports = union of the four families:",set(good)==(pairs|fours|sixes|eights))
# coefficient formulas: polynomials in c over F_2 as sets of exponent tuples
def restrict(S):
    out=defaultdict(set)
    for v,us in byx.items():
        res=[u for u in us if all(u[n]==0 for n in range(9) if n not in S)]
        for u in res: out[v]^={u}
    return {v:s for v,s in out.items() if s}
def pmul(A,B):
    r=defaultdict(int)
    for a in A:
        for b in B: r[tuple(x+y for x,y in zip(a,b))]^=1
    return {k for k,val in r.items() if val}
def padd(A,B): return set(A)^set(B)
def var(g,e=1):
    t=[0]*9; t[idx[g]]=e; return {tuple(t)}
ONE={tuple([0]*9)}
def cube(g): return var(g,3)
def strip_monomial(P):
    # divide out the gcd monomial
    m=[min(t[n] for t in P) for n in range(9)]
    return {tuple(t[n]-m[n] for n in range(9)) for t in P}
S2=frozenset({idx[(0,1)],idx[(0,2)]})
r2=restrict(S2)
target=pmul(pmul(padd(cube((0,1)),cube((0,2))),padd(cube((0,1)),cube((0,2)))),padd(cube((0,1)),cube((0,2))))
print("two-point support: only x-monomial is prod x_v and its coefficient is (c01^3+c02^3)^3:",list(r2.keys())==[tuple([1]*9)] and r2[tuple([1]*9)]==target)
S4=frozenset(idx[g] for g in [(0,1),(0,2),(1,0),(2,0)])
r4=restrict(S4)
f1=pmul(padd(cube((0,1)),cube((0,2))),pmul(cube((1,0)),cube((2,0))))
f2=pmul(padd(cube((1,0)),cube((2,0))),pmul(cube((0,1)),cube((0,2))))
cofs4=[strip_monomial(P) for P in r4.values()]
print("four-point support: both displayed coefficients occur (up to monomial factors):",strip_monomial(f1) in cofs4, strip_monomial(f2) in cofs4)
S6=frozenset(idx[(i,j)] for i in (1,2) for j in range(3))
r6=restrict(S6)
cofs6=[strip_monomial(P) for P in r6.values()]
A=[(1,i) for i in range(3)]; B=[(2,i) for i in range(3)]
prodA=pmul(pmul(var(A[0]),var(A[1])),var(A[2])); prodB=pmul(pmul(var(B[0]),var(B[1])),var(B[2]))
e1=padd(prodA,prodB); e1=pmul(pmul(e1,e1),e1)
s3=set()
for g in A+B: s3=padd(s3,cube(g))
e2=pmul(pmul(s3,s3),s3)
ok=[strip_monomial(e1) in cofs6, strip_monomial(e2) in cofs6]
for rr in range(3):
    P=ONE
    for i in range(3): P=pmul(P,padd(cube(A[i]),cube(B[(i+rr)%3])))
    ok.append(strip_monomial(P) in cofs6)
print("six-point support: the five displayed coefficients occur:",ok)
# eight-point chart: coefficient of x_0^7 x_v x_{-v} with c_0=0
S8=frozenset(set(range(9))-{idx[(0,0)]})
r8=restrict(S8)
okb=True
for v in [(0,1),(1,0),(1,1),(1,2)]:
    mv=[0]*9; mv[idx[(0,0)]]=7; mv[idx[v]]+=1; mv[idx[sub((0,0),v)]]+=1
    P=r8.get(tuple(mv),set())
    exp=padd(cube(v),cube(sub((0,0),v)))
    for u in G:
        if u not in [(0,0),v,sub((0,0),v)]: exp=pmul(exp,var(u))
    okb&=(P==exp)
print("eight-point chart: coefficient of x_0^7 x_v x_-v equals (c_v^3+c_-v^3) prod_{u} c_u:",okb)
# phase analysis over F_4: c_v = zeta^{r_v} d_v, c_{-v} = d_v
reps=[(0,1),(1,0),(1,1),(1,2)]
negs=[sub((0,0),v) for v in reps]
good_phases=[]
for rs in itertools.product(range(3),repeat=4):
    allzero=True
    for v,P in r8.items():
        acc=defaultdict(lambda:[0,0,0])
        for u in P:
            ph=sum(rs[i]*u[idx[reps[i]]] for i in range(4))%3
            dm=tuple(u[idx[reps[i]]]+u[idx[negs[i]]] for i in range(4))
            acc[dm][ph]^=1
        if any(not(a[0]==a[1]==a[2]) for a in acc.values()): allzero=False; break
    if allzero: good_phases.append(rs)
chars=[]
for l1 in range(3):
    for l2 in range(3):
        ell=lambda g:(l1*g[0]+l2*g[1])%3
        chars.append(tuple(ell(v) for v in reps))
print("phase quadruples with identically zero determinant:",len(good_phases),"; equal to the 9 characters:",sorted(good_phases)==sorted(chars))
log("done")
