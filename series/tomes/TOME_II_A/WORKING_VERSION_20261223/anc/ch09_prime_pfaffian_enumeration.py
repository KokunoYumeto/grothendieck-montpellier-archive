# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: the full Pfaffian expansion of P_0 by the recurrence of the chapter, with parity cancellation (the table for l=11, 13, 17).
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_prime_pfaffian_enumeration.py 11 13 17    Needs: none (Python 3)
# Full Pfaffian enumeration of P_0 for B_y(i,j)=c_{i-j} y_{(i+j)/2}, index 0 deleted; parity cancellation.
import sys, time
from functools import lru_cache
def run(l):
    m=(l-1)//2; inv2=(l+1)//2
    # packing: c_1..c_m at slots 0..m-1, y_0..y_{l-1} at slots m..m+l-1; 4 bits each
    def cvar(a): return 1<<(4*(a-1))
    def yvar(i): return 1<<(4*(m+i))
    edge={}
    for i in range(1,l):
        for j in range(1,l):
            if i!=j:
                d=(i-j)%l; a=min(d,l-d)
                edge[(i,j)]=cvar(a)+yvar(((i+j)*inv2)%l)
    memo={}
    sys.setrecursionlimit(10000)
    def P(I):
        if I==0: return {0}
        if I in memo: return memo[I]
        i=(I&-I).bit_length()-1
        rest=I&~(1<<i)
        out=set()
        J=rest
        while J:
            j=(J&-J).bit_length()-1; J&=J-1
            e=edge[(i,j)]
            for mono in P(rest&~(1<<j)):
                out^={mono+e}
        memo[I]=out
        return out
    V0=sum(1<<i for i in range(1,l))
    t=time.time(); P0=P(V0)
    # formal matchings = (l-2)!!
    fm=1
    for k in range(l-2,0,-2): fm*=k
    ymask=sum(15<<(4*(m+i)) for i in range(l)); cmask=sum(15<<(4*a) for a in range(m))
    groups={}
    for mono in P0:
        groups.setdefault(mono&ymask,[]).append(mono&cmask)
    def csupp(cm): return {a for a in range(1,m+1) if (cm>>(4*(a-1)))&15}
    supports_ok=0
    for mask in range(1,1<<m):
        D={a for a in range(1,m+1) if mask>>(a-1)&1}
        ok=any(sum(1 for cm in cs if csupp(cm)<=D)==1 for cs in groups.values())
        supports_ok+=ok
    return fm,len(P0),len(groups),supports_ok,(1<<m)-1,time.time()-t,P0,m
for l in [int(a) for a in sys.argv[1:]]:
    fm,nmono,ng,sok,ns,dt,P0,m=run(l)
    print(f"l={l}: formal matchings {fm}, surviving monomials {nmono}, y-coefficients {ng}, supports with witness {sok}/{ns}  ({dt:.1f}s)")
    if l in (3,5,7):
        def show(mono):
            s=[]
            for a in range(1,m+1):
                e=(mono>>(4*(a-1)))&15
                if e: s.append(f"c{a}^{e}" if e>1 else f"c{a}")
            for i in range(l):
                e=(mono>>(4*(m+i)))&15
                if e: s.append(f"y{i}^{e}" if e>1 else f"y{i}")
            return '*'.join(s)
        print("   P_0 =", ' + '.join(sorted(show(x) for x in P0)) if len(P0)<20 else f"({len(P0)} terms)")
        if l==7:
            cs=set()
            ymask=sum(15<<(4*(m+i)) for i in range(l)); cmask=sum(15<<(4*a) for a in range(m))
            g={}
            for mono in P0: g.setdefault(mono&ymask,set()).add(mono&cmask)
            singles=sorted(show(next(iter(v))) for v in g.values() if len(v)==1)
            print("   single-monomial y-coefficients:",singles)
