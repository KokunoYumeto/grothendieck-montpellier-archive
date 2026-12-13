"""Supplementary finite checks for 40.7, 40.9, 40.10, and the LPRV precedent."""
from itertools import product, permutations, combinations
from collections import Counter

def subsets(items):
    a=tuple(items)
    return (frozenset(s) for r in range(len(a)+1) for s in combinations(a,r))

# 40.7, automorphism-free variant from FIRST. Along n->X and n->T,
# the last ordinal in a truncation has no proper successor.
def ordinals(n):
    X,T=n,n+1
    objects=range(n+2)
    def arrows(i,j):
        if i>j: return []
        return [(i,j,k) for k in range(2 if j==X and i<X else 1)]
    def comp(g,f):
        assert f[1]==g[0]
        return (f[0],g[1],(g[2]+f[2]) if g[1]==X else 0)
    all_arrows=[a for i,j in product(objects,repeat=2) for a in arrows(i,j)]
    monic=[a for a in all_arrows if all(len(arrows(i,a[0]))==len({comp(a,f) for f in arrows(i,a[0])}) for i in objects)]
    assert set(all_arrows)-set(monic)=={(X,T,0)}
    lifts=Counter()
    for a in monic:
        i,j,k=a
        for f in arrows(i,X):
            ok=any(comp(g,a)==f for g in arrows(j,X))
            if j<X: assert ok
            if a==(0,T,0): assert not ok
            lifts[ok]+=1
    misses=[]
    for i,j,k in monic:
        if i==j: continue
        if (i+1>=n or not any(comp(b,(i,i+1,0))==(i,j,k) for b in arrows(i+1,j))): misses.append((i,j,k))
    assert misses==[(n-1,X,0),(n-1,X,1),(n-1,T,0)]
    print('40.7',n,'ordinal stages, squares admitting a lift',lifts[True],'obstructions',lifts[False],'missed at boundary',misses)
ordinals(8)

# 40.9, left cyclic group of order four, including the empty action.
def power(t,n):
    u=tuple(range(len(t)))
    for i in range(n): u=tuple(t[x] for x in u)
    return u
def fixed(t,n):
    return {x for x,y in enumerate(power(t,n)) if x==y}
def equivariant(u,v):
    for f in product(range(len(v)),repeat=len(u)):
        if all(f[u[i]]==v[f[i]] for i in range(len(u))): yield f
def has_section(u,v,f):
    return any(all(f[h[i]]==i for i in range(len(v))) for h in equivariant(v,u))
def cyclic(n):
    acts=[t for k in range(n+1) for t in permutations(range(k)) if power(t,4)==tuple(range(k))]
    outcomes=Counter()
    for u,v in product(acts,repeat=2):
        for f in equivariant(u,v):
            tests=tuple({f[x] for x in fixed(u,d)}==fixed(v,d) for d in (1,2,4))
            assert all(tests)==has_section(u,v,f)
            outcomes[tests]+=1
    print('40.9 cyclic-4 actions',len(acts),'equivariant maps',sum(outcomes.values()),'lift all',outcomes[(True,True,True)],'fail only order two',outcomes[(True,False,True)])
cyclic(4)

# 40.10, extra example from FIRST. All suborders including non-full ones.
def orders(s,cap):
    diag=frozenset((x,x) for x in s)
    for d in subsets({(x,y) for x,y in cap if x in s and y in s and x!=y}):
        r=d|diag
        if any((y,x) in d for x,y in d): continue
        if all((x,z) in r for x,y in d for j,z in d if j==y): yield r
def generated(r):
    while True:
        nxt=r|{(x,z) for x,y in r for j,z in r if y==j}
        if r==nxt: return r
        r=nxt
def internal(n):
    a,b,extra=0,0,0
    for i in range(n+1):
        s=range(i)
        for target in orders(s,set(product(s,repeat=2))):
            a+=1
            sub=[r for t in subsets(s) for r in orders(t,target)]
            for left,right in product(sub,repeat=2):
                union=generated(left|right)
                assert union<=target
                b+=1
                extra+=bool(union-(left|right))
    opposite={(0,1),(1,0)}
    assert generated(opposite)==set(product(range(2),repeat=2))
    print('40.10 posets',a,'ordered pairs of subobjects',b,'new comparisons',extra,'opposite pushout collapses both points')
internal(3)

# LPRV Example 4.1. For F_2 spaces represented by bit masks, a compatible
# cocone from E123 and E2 is a pair x,y at V1,V2 with fx=y and gy=0.
# Maps from E1 correspond to x with fx=0. Factorization sends x to (x,0).
def linear(n,m):
    for images in product(range(2**m),repeat=n):
        table=[0]
        for v in images: table=table+[x^v for x in table]
        yield tuple(table)
def quivers(bound):
    cnt=Counter()
    for i,j,k in product(range(bound+1),repeat=3):
        for f,g in product(linear(i,j),linear(j,k)):
            admissible=all(y==0 or g[y]!=0 for y in set(f))
            pairs={(x,f[x]) for x in range(len(f)) if g[f[x]]==0}
            from_e1={(x,0) for x in range(len(f)) if f[x]==0}
            assert (pairs==from_e1)==admissible
            cnt[admissible]+=1
    print('LPRV 4.1, F2 dimensions through',bound,'targets passing',cnt[True],'excluded negative controls',cnt[False])
quivers(3)
