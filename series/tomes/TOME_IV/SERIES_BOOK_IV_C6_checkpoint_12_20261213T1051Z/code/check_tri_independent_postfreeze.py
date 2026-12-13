#!/usr/bin/env python3
"""Fresh post-freeze arithmetic checks of remaining printed finite claims.

The actual chapter has now been read. No contributing worker's code is used.
The genus-fourteen table is parsed solely as a claimed certificate and compared
against a fresh enumeration of all determinant-one matrices and all cosets.
"""
import collections
import hashlib
import itertools
import json
import re
from pathlib import Path

BASE=Path('/workspace/scratch/ea71791ded4d')
chapter=BASE/'TOME_IV/chapters/02_triangulated.tex'
txt=chapter.read_text()
p=13
def c(a):
    a=tuple(v%p for v in a)
    return min(a,tuple(-v%p for v in a))
def mul(a,b):
    return c((a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],
              a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]))
def inv(a): return c((a[3],-a[1],-a[2],a[0]))
I=c((1,0,0,1));x=c((0,1,12,0));y=c((1,4,9,11))
z=c((4,11,12,4));a=c((1,2,12,12))
G={c(g) for g in itertools.product(range(p),repeat=4)
   if (g[0]*g[3]-g[1]*g[2])%p==1}
assert len(G)==1092
seen={I};todo=collections.deque([I])
while todo:
    g=todo.popleft()
    for h in (x,z):
        k=mul(g,h)
        if k not in seen:seen.add(k);todo.append(k)
assert seen==G
C=[I]
for j in range(1,7):C.append(mul(C[-1],z))
assert len(set(C))==7 and mul(C[-1],z)==I
assert mul(x,x)==mul(a,a)==I and mul(y,mul(y,y))==I
assert z==inv(mul(x,y))
assert mul(a,mul(z,a))==inv(z)
assert mul(a,mul(x,a))==mul(C[5],mul(x,C[2]))
def coset(g):return min(mul(g,h) for h in C)
S={coset(g) for g in G};assert len(S)==156
root=coset(I)
edges={frozenset((coset(g),coset(mul(g,x)))) for g in G}
assert len(edges)==546 and all(len(e)==2 for e in edges)
adj={s:set() for s in S}
for u,v in map(tuple,edges):adj[u].add(v);adj[v].add(u)
assert all(len(v)==7 for v in adj.values())
faces={frozenset((coset(g),coset(mul(g,y)),coset(mul(g,mul(y,y))))) for g in G}
cliques={frozenset((s,t,u)) for s in S for t in adj[s] for u in adj[s]&adj[t]}
assert faces==cliques and len(faces)==364
for s in S:
    assert all(len(adj[t]&adj[s])==2 for t in adj[s])
    comp=set();todo=[next(iter(adj[s]))]
    while todo:
        t=todo.pop()
        if t in comp:continue
        comp.add(t);todo.extend(adj[t]&adj[s]-comp)
    assert comp==adj[s]
dist={root:0};todo=collections.deque([root])
while todo:
    s=todo.popleft()
    for t in adj[s]:
        if t not in dist:dist[t]=dist[s]+1;todo.append(t)
assert len(dist)==156
spheres=[sum(d==i for d in dist.values()) for i in range(8)]
assert spheres==[1,7,21,49,49,21,7,1]
eta={s:coset(mul(s,a)) for s in S}
assert all(eta[s]!=s and eta[eta[s]]==s for s in S)
assert {frozenset(eta[t] for t in e) for e in edges}==edges
assert dist[eta[root]]==7
twist={s:{eta[t] for t in adj[s]} for s in S}
twisted_triangles={frozenset((s,t,u)) for s in S for t in twist[s]
                   for u in twist[s]&twist[t]}
assert not twisted_triangles
def cyclic(v):return min(v,v[1:]+v[:1],v[2:]+v[:2])
oriented={cyclic((coset(g),coset(mul(g,y)),coset(mul(g,mul(y,y))))) for g in G}
assert len(oriented)==364
reverse={cyclic((s,u,t)) for s,t,u in oriented}
assert not oriented&reverse
directed_boundary=collections.Counter()
for s,t,u in oriented:
    directed_boundary[(s,t)]+=1;directed_boundary[(t,u)]+=1;directed_boundary[(u,s)]+=1
assert len(directed_boundary)==1092 and set(directed_boundary.values())=={1}
assert {cyclic(tuple(eta[v] for v in face)) for face in oriented}==reverse

block=txt.split(r'\(i\)&\(g_i\) as')[1].split(r'\end{tabular}')[0]
pattern=re.compile(r'^(\d+)&\\\(\((\d+),(\d+);(\d+),(\d+)\)\\\)&(\d+)&\\\(([\d,]+)\\\)\\\\$',re.M)
rows=[]
for m in pattern.finditer(block):
    i,*data=m.groups()
    matrix=tuple(map(int,data[:4]));level=int(data[4]);neighbors=list(map(int,data[5].split(',')))
    rows.append((int(i),c(matrix),level,neighbors))
assert len(rows)==24
orb_to_index={};index_to_orb={}
for i,g,level,nb in rows:
    orb={coset(mul(h,g)) for h in C}
    assert len(orb)==(1 if i in (1,24) else 7)
    assert all(s not in orb_to_index for s in orb)
    for s in orb:orb_to_index[s]=i
    index_to_orb[i]=orb
assert set(orb_to_index)==S
for i,g,level,nb in rows:
    s=coset(g)
    assert dist[s]==level
    assert sorted(orb_to_index[t] for t in adj[s])==nb

def cp12(v):
    v=tuple(t%12 for t in v)
    return min(v,tuple(-t%12 for t in v))
def image_x(q,m):
    (u,v),(c,d)=q
    return (((1-u)%m,(-v)%m),cp12((-d,c)))
def image_r(q,m):
    (u,v),(c,d)=q
    return ((v%m,(-u+v)%m),cp12((c+d,d)))
orbit_counts={}
for m in (1,2,3,5,7):
    s=((0,0),(1,0));orb={s};todo=collections.deque([s])
    while todo:
        q=todo.popleft()
        for fun in (image_x,image_r):
            w=fun(q,m)
            if w not in orb:orb.add(w);todo.append(w)
    orbit_counts[str(m)]=len(orb)
assert orbit_counts=={'1':48,'2':48,'3':144,'5':1200,'7':2352}

result={'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode',
        'check_type':'computation or formal certificate',
        'exposure':'Post-freeze targeted arithmetic control after reading the actual chapter; independently written code, no contributing-worker code imported.',
        'chapter_sha256':hashlib.sha256(chapter.read_bytes()).hexdigest(),
        'full_matrix_classes':len(G),'generated_classes':len(seen),
        'genus14_counts':[len(S),len(edges),len(faces)],
        'all_links_connected_cycles':7,'all_graph_triangles_equal_faces':True,
        'oriented_faces':len(oriented),'all_directed_face_boundaries_once':True,
        'eta_reverses_orientation':True,'eta_fixed_vertices':0,
        'eta_distance':dist[eta[root]],'sphere_sizes':spheres,
        'twisted_triangles':len(twisted_triangles),
        'printed_table_rows_verified':len(rows),
        'all_table_orbits_disjoint_and_exhaustive':True,
        'full_vertex_orbit_controls':orbit_counts}
Path(__file__).with_name('postfreeze_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
