"""Root's independent finite audit of the section written by read_rings.

Construct the vertex graph directly from the stated neighbor rule. Derive
triads, automorphisms, dual cycles and lifted flag-cell orbits independently.
No data or code is imported from the writer's certificate.
"""
from itertools import combinations, permutations
import json

class Graph:
    def __init__(self): self.adj={}
    def add_nodes_from(self,vs):
        for v in vs:self.adj.setdefault(v,set())
    def add_edge(self,a,b):
        self.add_nodes_from((a,b));self.adj[a].add(b);self.adj[b].add(a)
    def add_edges_from(self,es):
        for a,b in es:self.add_edge(a,b)
    def has_edge(self,a,b):return b in self.adj[a]
    def __getitem__(self,v):return self.adj[v]
    def __iter__(self):return iter(self.adj)
    def degree(self):return ((v,len(a)) for v,a in self.adj.items())

def isomorphisms(A,B):
    mapping={};used=set()
    def rec():
        if len(mapping)==len(A.adj):
            yield dict(mapping);return
        a=max((v for v in A if v not in mapping),
              key=lambda v:len(A[v]&mapping.keys()))
        for b in B:
            if b in used or len(A[a])!=len(B[b]):continue
            if any((x in A[a])!=(y in B[b]) for x,y in mapping.items()):continue
            mapping[a]=b;used.add(b)
            yield from rec()
            used.remove(b);del mapping[a]
    yield from rec()

def neg(v): return (v+6)%12
def edge(a,b): return tuple(sorted((a,b)))
E=set()
for i in range(5):
    a=1+i
    for b in (0,1+(i-1)%5,1+(i+1)%5,7+(i-2)%5,7+(i+2)%5):
        E.add(edge(a,b)); E.add(edge(neg(a),neg(b)))
G=Graph(); G.add_nodes_from(range(12)); G.add_edges_from(E)
assert len(E)==30 and set(dict(G.degree()).values())=={5}
F=[tuple(c) for c in combinations(range(12),3)
   if all(edge(a,b) in E for a,b in combinations(c,2))]
assert len(F)==20
flags=[(v,e,f) for f in F for e in combinations(f,2) for v in e]
assert len(flags)==120
def opposite(e): return edge(*(neg(v) for v in e))
def direction(e): return min(e,opposite(e))
D=sorted({direction(e) for e in E}); assert len(D)==15
rho={}
for e in D:
    out=[]
    for s,t in (e,e[::-1]):
        other=[v for v in G[s] if v!=t and not G.has_edge(v,t)]
        assert len(other)==2 and G.has_edge(*other)
        out.append(direction(tuple(other)))
    assert out[0]==out[1]
    rho[e]=out[0]
assert all(rho[rho[rho[e]]]==e and rho[e]!=e for e in D)
T=sorted({tuple(sorted((e,rho[e],rho[rho[e]]))) for e in D})
assert len(T)==5
colour={e:i for i,t in enumerate(T) for e in t}
assert all({colour[direction(edge(v,w))] for w in G[v]}==set(range(5))
           for v in G)
for t in T:
    expanded=[e for d in t for e in (d,opposite(d))]
    assert sorted(v for e in expanded for v in e)==list(range(12))

def parity(p): return sum(p[i]>p[j] for i in range(len(p))
                          for j in range(i+1,len(p)))%2
autos=list(isomorphisms(G,G))
assert len(autos)==120
def on_triad(g,t):
    return tuple(sorted(direction(edge(g[a],g[b])) for a,b in t))
images=[tuple(T.index(on_triad(g,t)) for t in T) for g in autos]
assert len(set(images))==60 and all(parity(p)==0 for p in images)
kernel=[g for g,p in zip(autos,images) if p==tuple(range(5))]
assert len(kernel)==2
assert {tuple(g[v] for v in G) for g in kernel}=={
    tuple(range(12)),tuple(neg(v) for v in G)}
stabilizers=[]
for cell,expected in (({0},10),({0,1},4),({0,1,2},6)):
    ps=[p for g,p in zip(autos,images) if {g[v] for v in cell}==cell]
    assert len(ps)==len(set(ps))==expected
    stabilizers.append(expected)

# The dual graph has exactly twelve simple cycles of length five.
dual=Graph(); dual.add_nodes_from(range(20))
dual.add_edges_from((i,j) for i,j in combinations(range(20),2)
                    if len(set(F[i])&set(F[j]))==2)
cycles=set()
def visit(path):
    if len(path)==5:
        if dual.has_edge(path[-1],path[0]):
            c=tuple(path)
            cycles.add(min(c,c[:1]+tuple(reversed(c[1:]))))
        return
    for v in dual[path[-1]]:
        if v>path[0] and v not in path: visit(path+[v])
for v in dual: visit([v])
assert len(cycles)==12
assert {frozenset(c) for c in cycles}=={
    frozenset(i for i,f in enumerate(F) if v in f) for v in G}

# Independent signed-flag construction from even five-enumerations.
even=[p for p in permutations(range(5)) if parity(p)==0]
S=[(p,s) for p in even for s in (-1,1)]
orders=((0,3,4,1,2),(1,0,4,3,2),(0,4,3,2,1))
def switch(x,i):
    p,s=x
    return tuple(p[k] for k in orders[i]),-s
assert all(switch(switch(x,i),i)==x for x in S for i in range(3))
def orbit(seed,allowed):
    seen={seed};todo=[seed]
    while todo:
        x=todo.pop()
        for i in allowed:
            y=switch(x,i)
            if y not in seen:seen.add(y);todo.append(y)
    return frozenset(seen)
assert len(orbit(S[0],range(3)))==120
cells=[]
for rank,size,count in ((0,10,12),(1,4,30),(2,6,20)):
    allowed=[i for i in range(3) if i!=rank]
    cs=set(orbit(x,allowed) for x in S)
    assert len(cs)==count and {len(c) for c in cs}=={size}
    cells.append(list(cs))
lift=Graph();lift.add_nodes_from(range(12))
for e in cells[1]:
    ends=[i for i,v in enumerate(cells[0]) if v&e]
    assert len(ends)==2
    lift.add_edge(*ends)
assert next(isomorphisms(G,lift),None) is not None
assert all(len([v for v in cells[0] if v&f])==3 for f in cells[2])
print(json.dumps({'graph_vertices':12,'graph_edges':30,'faces':20,
                  'automorphisms':120,'triads':5,'alternating_image_order':60,
                  'kernel_order':2,'stabilizers_vertex_edge_face':stabilizers,
                  'dual_five_cycles':12,'signed_flags':120,
                  'lifted_cell_counts':[len(c) for c in cells],
                  'lift_graph_isomorphic_to_icosahedron':True,
                  'status':'All independently constructed checks passed.'},indent=2))
