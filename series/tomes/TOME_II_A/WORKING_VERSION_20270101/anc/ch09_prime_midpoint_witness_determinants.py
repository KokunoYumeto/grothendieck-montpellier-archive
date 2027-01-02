# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: an independent determinant check of the midpoint witnesses (reads midpoint_sequences.txt).
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_prime_midpoint_witness_determinants.py    Needs: none (Python 3)
# Independent determinant check of the midpoint witnesses: coefficient of y^{2 alpha} in det of the
# even principal minor (vertex 0 deleted), restricted to the support, equals c^{2 gamma}.
import sys, time
from functools import lru_cache
sys.setrecursionlimit(100000)
def check(l,mask,seq):
    m=(l-1)//2; inv2=(l+1)//2
    D={}
    for a in range(1,m+1):
        if mask>>(a-1)&1: D[a]=a; D[l-a]=a
    V=set(range(1,l)); alpha=[0]*l; gamma=[0]*(m+1)
    for t in seq:
        rem=set()
        for i in sorted(V):
            j=(2*t-i)%l
            if j!=i and j in V and ((i-j)%l) in D: rem.add(i)
        for i in rem:
            j=(2*t-i)%l
            if i<j: alpha[t]+=1; gamma[D[(i-j)%l]]+=1
        V-=rem
    assert not V
    target=tuple(2*e for e in alpha)
    rows=list(range(1,l))
    @lru_cache(maxsize=None)
    def coef(r,used,remaining):
        if r==len(rows): return frozenset([()]) if not any(remaining) else frozenset()
        i=rows[r]; out={}
        for j in rows:
            if used>>j&1: continue
            d=(i-j)%l
            if d not in D: continue
            mid=((i+j)*inv2)%l
            if remaining[mid]==0: continue
            rem=list(remaining); rem[mid]-=1
            sub=coef(r+1,used|(1<<j),tuple(rem))
            if not sub: continue
            a=D[d]
            for mono in sub:
                mm=list(mono) if mono else [0]*(m+1)
                mm[a]+=1; key=tuple(mm)
                out[key]=out.get(key,0)^1
        return frozenset(k for k,v in out.items() if v)
    res=coef(0,0,target)
    expected=tuple(2*g for g in gamma)
    n=coef.cache_info().currsize
    return res==frozenset([expected]), n
seqs={}
for line in open('midpoint_sequences.txt'):
    p=list(map(int,line.split()))
    if p[0] in (17,19,23): seqs.setdefault(p[0],[]).append((p[1],p[2:]))
for l in (17,19,23):
    t0=time.time(); ok=True; states=0
    for mask,seq in seqs[l]:
        r,n=check(l,mask,seq); ok&=r; states+=n
    print(f"l={l}: {len(seqs[l])} orbit witnesses, determinant coefficient equals c^(2 gamma): {ok}; states {states}; {time.time()-t0:.1f}s")
