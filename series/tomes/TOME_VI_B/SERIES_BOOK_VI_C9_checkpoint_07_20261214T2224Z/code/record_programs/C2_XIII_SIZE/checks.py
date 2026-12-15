"""Finite structural witnesses. They make no claim about infinite cardinal arithmetic."""
from itertools import combinations, product
from collections import Counter
from datetime import datetime,timezone
from pathlib import Path
import hashlib,sys
d=Path(__file__).resolve().parent
print(datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
assert hashlib.sha256((d/'attempt.md').read_bytes()).hexdigest()==(d/'SEAL.txt').read_text().split()[1]
def subsets(s,lo=0,hi=100):
    for i in range(lo,min(hi,len(s))+1):
        for t in combinations(s,i):
            yield frozenset(t)
c=Counter()
for n in range(1,6):
    objs=tuple(range(n))
    for pairs in subsets(tuple(combinations(objs,2))):
        up={i:frozenset({i}|{k for (j,k) in pairs if j==i}) for i in objs}
        if not all(up[j]<=up[i] for i in objs for j in up[i]):continue
        c['posets']+=1
        def bounds(t):return frozenset(objs).intersection(*(up[i] for i in t))
        if not bounds(objs):
            c['control_unbounded']+=1
            continue
        c['top']+=1
        sub=tuple(subsets(objs))
        def directed(t):return bool(t) and all(bounds(p)&t for p in combinations(t,2))
        J=tuple(t for t in sub if directed(t))
        for t in sub:
            assert bounds(t)
            for u in bounds(t):
                assert t|{u} in J
                assert bounds(t|{u})&(t|{u})=={u}
                c['top_enlargements']+=1
        for A in subsets(J,1,4):
            union=frozenset().union(*A)
            assert any(union<=t for t in J)
            if any(not any((u|v)<=w for w in A) for u,v in combinations(A,2)):
                c['incomparable_family']+=1
                if union not in J: c['control_bad_union']+=1
                continue
            assert union in J
            assert all(union<=t for t in J if all(w<=t for w in A))
            # Value at i given by its principal lower set. Colimits of inclusions are unions.
            def val(t):return frozenset(i for i in objs if up[i]&t)
            assert val(union)==frozenset().union(*(val(w) for w in A))
            c['directed_unions']+=1
assert c['control_bad_union'] and c['control_unbounded']
print(dict(c))

# Fibre diagrams in Set indexed by i=0<1, with X_0={0,1}, X_1={0}, collapse as transition.
# Take the skeleton [0],[1],[2] of sets of size at most two.
X=[range(2),range(1)]
def arrows(p,q):return list(product(range(q),repeat=p))
def comp(g,f):return tuple(g[i] for i in f)
def identity(p):return tuple(range(p))
C=[(i,p,x) for i in range(2) for p in range(3) for x in arrows(p,len(X[i]))]
def Hom(a,b):
    i,p,x=a
    j,q,y=b
    if j<i:return []
    z=x if i==j else (0,)*p
    return [f for f in arrows(p,q) if comp(y,f)==z]
A=[(a,b,f) for a in C for b in C for f in Hom(a,b)]
terminal=[(i,len(X[i]),identity(len(X[i]))) for i in range(2)]
ncomp=0
for a,b,f in A:
    i,p,x=a
    j,q,y=b
    assert Hom(a,terminal[i])==[x]
    assert len(Hom(a,terminal[1]))==1
    assert identity(p) in Hom(a,(j,p,x if i==j else (0,)*p))
    for e in C:
        for g in Hom(b,e):
            assert comp(g,f) in Hom(a,e)
            ncomp+=1
# Count cocones of total and iterated diagrams against the three test targets.
counts=[]
for n in range(3):
    pairs=list(product(arrows(2,n),arrows(1,n)))
    byfib=[h for h in pairs if h[0]==comp(h[1],(0,0))]
    bytotal=[]
    for h in pairs:
        t={a:comp(h[a[0]],a[2]) for a in C}
        if all(t[a]==comp(t[b],f) for a,b,f in A):bytotal.append(h)
    assert bytotal==byfib and len(bytotal)==n
    counts.append((n,len(pairs),len(bytotal)))
assert counts[-1]==(2,8,2)
print('triples',len(C),'arrows',len(A),'composable pairs',ncomp,'(target, omit transport, compatible cones)',counts)
# A concrete test against dropping the fresh apex. A single-object subcategory with
# two endomorphisms (identity + absorbing idempotent) lacks a terminal in that subcategory.
m=[(0,1),(0,0)]
assert len(m)>1 and all(comp(m[1],f)==m[1] for f in m)
print('control: at old apex two endomorphisms. A fresh apex and the constant arrow respect both composites.')
print('PASS. The controls test the finite structure only. No finite diagonal calculation can decide the cardinal bounds.')
