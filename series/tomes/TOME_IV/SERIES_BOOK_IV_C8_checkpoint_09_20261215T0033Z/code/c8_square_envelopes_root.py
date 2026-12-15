"""Exact root control from label adjacency and explicit grid catalogues.

GPT-6 Astra, ChatGPT Pro mode, C8/root. The author's proof and computation
description were read after the root's two fixed analytic derivations.
No author program is read or imported. The independent construction here
uses E/L/Q adjacency and the already proved three grid catalogues, rather
than the author's integral vectors and triad-generated grid catalogue.
"""
from itertools import combinations, permutations
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import hashlib,json

def utc():
    return datetime.now(timezone.utc).isoformat()
start=utc()
I=set(range(6))
E={i:('E',i) for i in I}
Q={i:('Q',i) for i in I}
L={frozenset((i,j)):('L',i,j) for i,j in combinations(range(6),2)}
V=tuple(E.values())+tuple(L.values())+tuple(Q.values())
def adjacent(x,y):
    if x==y:return False
    if x[0]==y[0]:
        return x[0]=='L' and set(x[1:]).isdisjoint(y[1:])
    if x[0]=='L':x,y=y,x
    if y[0]=='L':return x[1] in y[1:]
    return x[1]!=y[1]
N={x:{y for y in V if adjacent(x,y)} for x in V}
assert set(map(len,N.values()))=={10}
for x,y in combinations(V,2):
    assert len(N[x]&N[y])==(1 if adjacent(x,y) else 5)
def lam(A):
    return {L[frozenset(p)] for p in combinations(sorted(A),2)}
def cross(A,B):
    return {L[frozenset((a,b))] for a in A for b in B}
grids=set()
for U in combinations(range(6),3):
    A=set(U)
    grids.add(frozenset({E[i] for i in A}|{Q[i] for i in A}|lam(A)))
    grids.add(frozenset(cross(A,I-A)))
for U in combinations(range(6),2):
    A=set(U)
    for T in combinations(sorted(I-A),2):
        B=set(T);C=I-A-B
        grids.add(frozenset({E[i] for i in A}|{Q[i] for i in B}|
                            cross(A,B)|lam(C)))
assert len(grids)==120 and set(map(len,grids))=={9}
for G in grids:
    assert {len(N[x]&G) for x in G}=={4}
    for x,y in combinations(G,2):
        assert len(N[x]&N[y]&G)==(1 if adjacent(x,y) else 2)

K={frozenset(L.values())}
for U in combinations(range(6),3):
    A=set(U);B=I-A
    K.add(frozenset({E[i] for i in A}|{Q[i] for i in B}|cross(A,B)))
for U in combinations(range(6),2):
    A=set(U);B=I-A
    K.add(frozenset({E[i] for i in B}|{Q[i] for i in B}|lam(A)|lam(B)))
assert len(K)==36 and set(map(len,K))=={15}

def envelope_adj(i,j):
    if i==j:return False
    if i>j:i,j=j,i
    if j==8:return i>=4
    if j<4:return (j-i)%4 in (1,3)
    if i>=4:return j-i==2
    return i in ((j-4)%4,(j-3)%4)

squares=[];anti=[];extension_maps=0
square_grid=Counter();anti_grid=Counter()
for F in combinations(V,4):
    C=frozenset(F)
    degrees=sorted(len(N[x]&C) for x in C)
    if degrees==[2,2,2,2]:
        squares.append(C)
        owners=[G for G in grids if C<=G]
        assert len(owners)==1
        G=owners[0];square_grid[G]+=1
        out=set(V)-C
        hist=Counter(len(N[x]&C) for x in out)
        assert hist=={0:1,1:12,2:10}
        o=next(x for x in out if not N[x]&C)
        sides={frozenset((x,y)):next(iter(N[x]&N[y]))
               for x,y in combinations(C,2) if adjacent(x,y)}
        assert len(set(sides.values()))==4
        assert G==C|set(sides.values())|{o}
        for order in permutations(F):
            if not all(adjacent(order[i],order[(i+1)%4]) for i in range(4)):
                continue
            image=order+tuple(sides[frozenset((order[i],order[(i+1)%4]))]
                              for i in range(4))+(o,)
            assert len(set(image))==9
            for i,j in combinations(range(9),2):
                assert adjacent(image[i],image[j])==envelope_adj(i,j)
            extension_maps+=1
    elif degrees==[1,1,1,1]:
        anti.append(C)
        centers=[x for x in set(V)-C if C<=N[x]]
        assert len(centers)==1
        owners=[G for G in grids if C<=G]
        assert len(owners)==4
        for G in owners:
            anti_grid[G]+=1
            assert N[centers[0]]&G==C

assert len(squares)==1080 and len(anti)==270
assert extension_maps==8640
assert set(square_grid.values())==set(anti_grid.values())=={9}
for k in K:
    assert {len(N[x]&k) for x in k}=={6}
    assert sum(C<=k for C in squares)==90
    assert sum(G<=k for G in grids)==10
for C in squares:
    assert sum(C<=k for k in K)==3

# Complement-dual map on the intrinsic nine-element model.
# Dual vertices are indexed by old edges; dual edge j joins old edges j,j+1.
# An old vertex i maps to the dual edge meeting at its antipode i+2,
# hence dual edge index i+1.
f=lambda i: (4+(i+1)%4 if i<4 else i-4 if i<8 else 8)
assert len({f(i) for i in range(9)})==9
for i,j in combinations(range(9),2):
    assert not envelope_adj(i,j)==envelope_adj(f(i),f(j))

report={'started_at_utc':start,'finished_at_utc':utc(),
        'construction':'E/L/Q combinatorial adjacency and three explicit grid families',
        'vertices':27,'grids':len(grids),'kneser_configurations':len(K),
        'squares':len(squares),'anti_squares':len(anti),
        'grids_per_square':1,'grids_per_anti_square':4,
        'squares_per_grid':9,'anti_squares_per_grid':9,
        'forced_labelled_extension_maps':extension_maps,
        'outside_square_neighbor_distribution':{'0':1,'1':12,'2':10},
        'squares_per_kneser_configuration':90,
        'kneser_configurations_per_square':3,
        'natural_complement_dual_map':True,
        'result':'all assertions passed',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
