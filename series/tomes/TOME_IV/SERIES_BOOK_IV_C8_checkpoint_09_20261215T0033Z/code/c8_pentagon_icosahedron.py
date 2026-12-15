"""Exact check of the five-set polygon claim and oriented correction.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV, C8, root.
No matching independent worker proof or supplied check proof read.
"""
from itertools import permutations,combinations
from collections import Counter
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
start=datetime.now(timezone.utc).isoformat()
def cyclic(c):
    k=c.index(0)
    return tuple(c[k:]+c[:k])
def inverse(c):return cyclic(tuple(reversed(c)))
def unoriented(c):return min(cyclic(c),inverse(c))
def parity(c):return sum(c[i]>c[j] for i in range(5) for j in range(i+1,5))%2
def directed(c):return frozenset((c[i],c[(i+1)%5]) for i in range(5))
def undirected(c):return frozenset(frozenset(e) for e in directed(c))
def image(g,c):return cyclic(tuple(g[i] for i in c))
C=sorted((0,)+p for p in permutations(range(1,5)))
P=sorted({unoriented(c) for c in C})
W=list(permutations(range(5)));Alt=[g for g in W if parity(g)==0]
c0=(0,1,2,3,4)
stab=[g for g in W if unoriented(image(g,c0))==c0]
remain=set(P);orbits=[]
while remain:
    p=min(remain);o=sorted({unoriented(image(g,p)) for g in stab})
    assert set(o)<=remain;remain-=set(o)
    orbits.append({'members':o,'size':len(o),'common_edges':len(undirected(c0)&undirected(p)),'relative_parity':parity(p)})
assert sorted(o['size'] for o in orbits)==[1,1,5,5]
assert len(P)==12 and len(C)==24 and len(stab)==10
graphs={}
for k in [2,3]:
    adj={p:{q for q in P if q!=p and len(undirected(p)&undirected(q))==k} for p in P}
    assert {len(v) for v in adj.values()}=={5}
    if k==2:assert all((q in adj[p])==(p!=q and parity(p)==parity(q)) for p in P for q in P)
    else:assert all((q in adj[p])==(parity(p)!=parity(q) and bool(undirected(p)&undirected(q))) for p in P for q in P)
    graphs[str(k)]={'adjacency_indices':[[P.index(q) for q in sorted(adj[p])] for p in P],'neighbor_link_edges':sorted(sum(v in adj[u] for u,v in combinations(adj[p],2)) for p in P),'triangles':sum(all(b in adj[a] for a,b in combinations(t,2)) for t in combinations(P,3))}
E=[c for c in C if parity(c)==0]
adj={c:{d for d in E if c!=d and len(directed(c)&directed(d))==2} for c in E}
assert len(E)==12 and {len(v) for v in adj.values()}=={5}
for c in E:
    N=adj[c]
    assert all(len(adj[v]&N)==2 for v in N)
    todo=[next(iter(N))];seen=set(todo)
    while todo:
        for z in adj[todo.pop()]&N:
            if z not in seen:seen.add(z);todo.append(z)
    assert seen==N
r=tuple((i+2)%5 for i in range(5));u0=(0,1,3,4,2)
U=[];u=u0
for i in range(5):U.append(u);u=image(r,u)
V=[inverse(u) for u in U];q=inverse(c0)
assert set([c0,q]+U+V)==set(E)
cross=[]
for i in range(5):
    assert adj[U[i]]=={c0,U[(i+1)%5],U[(i-1)%5],V[(i+2)%5],V[(i-2)%5]}
    assert adj[V[i]]=={q,V[(i+1)%5],V[(i-1)%5],U[(i+2)%5],U[(i-2)%5]}
    cross.append([j for j in range(5) if V[j] in adj[U[i]]])
triangles=[tuple(E.index(v) for v in t) for t in combinations(E,3) if all(b in adj[a] for a,b in combinations(t,2))]
assert len(triangles)==20
edgecount=sum(map(len,adj.values()))//2;assert edgecount==30
for a,b in combinations(E,2):
    if b in adj[a]:assert len(adj[a]&adj[b])==2
perms=set()
for g in Alt:
    for rev in [False,True]:
        f=tuple(E.index(inverse(image(g,c)) if rev else image(g,c)) for c in E)
        assert all((d in adj[c])==(E[f[E.index(d)]] in adj[E[f[E.index(c)]]]) for c in E for d in E)
        perms.add(f)
assert len(perms)==120
result={'actor':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV,C8,root','started_at_utc':start,'finished_at_utc':datetime.now(timezone.utc).isoformat(),'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'oriented_cycles':C,'unoriented_polygons':P,'D10_relative_orbits':orbits,'unoriented_invariant_five_regular_graphs':graphs,'oriented_even_cycles':E,'icosahedron_adjacency':[[E.index(d) for d in sorted(adj[c])] for c in E],'icosahedron_poles':[E.index(c0),E.index(q)],'upper_ring':[E.index(c) for c in U],'lower_ring':[E.index(c) for c in V],'cross_ring_indices':cross,'triangles':triangles,'orientation_preserving_label_permutations_and_reversal':sorted(perms),'counts':{'unoriented_polygons':12,'oriented_orders':24,'orientation_compatible_orders':12,'edges':30,'triangle_faces':20,'exhibited_automorphisms':120},'all_assertions_passed':True}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'started_at_utc':start,'finished_at_utc':result['finished_at_utc'],'counts':result['counts'],'orbits':[(o['size'],o['common_edges'],o['relative_parity']) for o in orbits],'graphs':graphs,'cross':cross,'all_assertions_passed':True}))
