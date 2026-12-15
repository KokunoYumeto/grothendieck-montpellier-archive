"""Finite controls for the ten-arrow separation; no table is imported."""
from itertools import combinations_with_replacement as cwr, product, permutations
from collections import Counter
from math import prod
import json

def comp(f,g):
    return tuple(f[i] for i in g)
def maps(i,j):
    return list(cwr(range(j+1),i+1))

M=maps(2,2)
C=[(i,j,f) for i,j in product(range(3),repeat=2) for f in maps(i,j)]
assert (len(M),len(C))==(10,31)
edges="abcde"
triangles="bea dca eda cdb ebc".split()
def sim(n):
    return [('v',)] + [(e,)+f for e in edges for f in maps(n,1) if len(set(f))==2]+[(t,) for t in triangles if n==2]
def act(q,f):
    k=q[0]
    if k=='v': return q
    w=comp((0,1,2) if len(k)==3 else q[1:],f)
    key=tuple(sorted(set(w)))
    if len(key)==1: return ('v',)
    if len(key)==3: return q
    if len(k)==3:k=k[{(0,1):0,(1,2):1,(0,2):2}[key]]
    return (k,)+tuple(key.index(i) for i in w)
for i,j,f in C:
    for p in sim(j):
        assert act(p,f) in sim(i)
        for k,l,g in C:
            if l==i:assert act(p,comp(f,g))==act(act(p,f),g)
assert [len(sim(n)) for n in range(3)]==[1,6,16]
def det(a):
    return sum((-1)**sum(x>y for i,x in enumerate(s) for y in s[i+1:])*
               prod(row[j] for j,row in zip(s,a)) for s in permutations(range(len(a))))
def boundary(ts):
    return [[t[0:2].count(e)-(e==t[2]) for e in edges] for t in ts]
def perm(cyc):
    return tuple(cyc[(cyc.index(i)+1)%len(cyc)] if i in cyc else i for i in range(5))
rho={a:perm([int(b)-1 for b in s]) for a,s in zip(edges,['15432','12453','13425','14235','14523'])}
def errors(ts):return [a+b+c for a,b,c in ts if comp(rho[a],rho[b])!=rho[c]]
assert not errors(triangles)
assert det(boundary(triangles))==1
bad=['eba']+triangles[1:]
assert det(boundary(bad))==1 and errors(bad)==['eba']
seen={tuple(range(5))};todo=list(seen)
while todo:
    x=todo.pop()
    for y in rho.values():
        p=comp(x,y)
        if p not in seen:todo.append(p)
        seen.add(p)
assert len(seen)==60
# A second low-degree integral check directly on the category
# of elements over M, without replacing it by a presentation.
P=sim(2); ids=(0,1,2)
A=[(p,f) for p in P for f in M if f!=ids]
tree={(p,(0,0,0)) for p in P[1:]}
assert all(act(p,f)==P[0] for p,f in tree)
basis={a:k for k,a in enumerate(a for a in A if a not in tree)}
def relations():
    for p,f in A:
        for g in M:
            if g==ids:continue
            row=Counter()
            for a,c in [((p,f),1),((act(p,f),g),1),((p,comp(f,g)),-1)]:
                if a in basis:row[basis[a]]+=c
            yield {i:v for i,v in row.items() if v}
rels=list(relations())
# Integral substitutions only; opposing torsion would block a unit pivot.
pivots=[]
while len(pivots)<len(basis):
    q=min((row for row in rels if 1 in map(abs,row.values())),key=len)
    p=next(i for i,v in q.items() if abs(v)==1)
    pivots.append(p)
    for row in rels:
        if p not in row or row is q:continue
        v=-row[p]*q[p]
        for i,c in q.items():
            row[i]=row.get(i,0)+c*v
            if not row[i]:del row[i]
    q.clear()
assert not any(rels) and len(set(pivots))==len(basis)
print(json.dumps(dict(C=len(C),M=len(M),H=[len(sim(n)) for n in range(3)],
    multiplication=[[M.index(comp(f,g)) for g in M] for f in M],maps=M,
    points=P,action=[[P.index(act(p,f)) for f in M] for p in P],
    relations=triangles, boundary=boundary(triangles), determinant=det(boundary(triangles)),
    representation_zero_based=rho,fail_control=[det(boundary(bad)),errors(bad)],
    category_nerve_normalized=[len(P),len(A),len(rels)],unit_pivots=len(pivots),
    H1=0),indent=1))

