# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: thm-p3b-three-missing, prop-p3b-fixed-missing: the residual unique-pair-sum tests.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_prime_missing_classes.py    Needs: none (Python 3)
# Thm thm-p3b-three-missing and Prop prop-p3b-fixed-missing: residual unique-pair-sum tests, recomputed.
from itertools import combinations
from math import comb, gcd
from collections import Counter
def matchings(vs):
    if not vs: yield []; return
    i=vs[0]
    for k in range(1,len(vs)):
        j=vs[k]; rest=vs[1:k]+vs[k+1:]
        for mm in matchings(rest): yield [(i,j)]+mm
def accepted(p,Hhalf):
    H=set()
    for a in Hhalf: H|={a%p,(-a)%p}
    if len(H)!=2*len(Hhalf) or 0 in H: return None
    twoH={(2*h)%p for h in H}
    for t in H:
        V=sorted(({0}|H)-{(-t)%p})
        cnt=Counter()
        for mm in matchings(V):
            if all(((u-v)%p) not in twoH for u,v in mm):
                cnt[tuple(sorted((u+v)%p for u,v in mm))]+=1
        if any(v==1 for v in cnt.values()): return True
    return False
def sweep(h,primes):
    out=[]
    for p in primes:
        n=0; tot=0
        for rest in combinations(range(2,(p-1)//2+1),h-1):
            tot+=1
            if accepted(p,(1,)+rest): n+=1
        out.append((p,n,tot,comb((p-3)//2,h-1)))
    return out
r3=sweep(3,[11,13,17,19,23,29,31,37,41,43,47,53,59,61,67])
print("three missing: accepted",[n for p,n,t,b in r3])
print("   all accepted and equal to binom((p-3)/2,2):",all(n==t==b for p,n,t,b in r3))
for p in (3,5,7):
    print(f"   p={p}: triples (1,b,c) available:",len(list(combinations(range(2,(p-1)//2+1),2))))
r4=sweep(4,[47,53,59,61,67,71,73,79,83,89,97,137])
print("four missing: accepted",[n for p,n,t,b in r4])
print("   all accepted and equal to binom((p-3)/2,3):",all(n==t==b for p,n,t,b in r4))
print("p=17, H={1,2,4,8}: test accepts?",accepted(17,(1,2,4,8)))
# form counts
def forms(h):
    P=[tuple(0 for _ in range(h))]
    for i in range(h):
        for s in (1,-1):
            v=[0]*h; v[i]=s; P.append(tuple(v))
    S=set()
    def add(v):
        if all(x==0 for x in v): return
        g=0
        for x in v: g=gcd(g,abs(x))
        v=tuple(x//g for x in v)
        neg=tuple(-x for x in v)
        S.add(max(v,neg))
    nz=[q for q in P if any(q)]
    for u in P:
        for v in P:
            if u!=v:
                add(tuple(a-b for a,b in zip(u,v)))
                for hh in nz: add(tuple(a-b-2*c for a,b,c in zip(u,v,hh)))
    pairs=[(u,v) for i,u in enumerate(P) for v in P[i+1:]]
    for (u,v),(u2,v2) in combinations(pairs,2):
        add(tuple(a+b-c-d for a,b,c,d in zip(u,v,u2,v2)))
    return S
F3=forms(3); F4=forms(4)
print("primitive forms: h=3",len(F3),"max l1",max(sum(map(abs,f)) for f in F3),"; h=4",len(F4),"max squared norm",max(sum(x*x for x in f) for f in F4))
