#!/usr/bin/env python3
"""Independent exact finite controls made from statement-only data.

No source or chapter proof is read by this program. This verifies the finite
base data; the arbitrary-m and topological arguments are in the frozen proof.
"""
import collections
import hashlib
import itertools
import json
from pathlib import Path

N = 12
def neg(a):
    return tuple((-x) % N for x in a)
def canonical(a):
    a = tuple(x % N for x in a)
    return min(a, neg(a))
def mul(a,b):
    return canonical((a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3],
                      a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3]))
def act(a,v):
    return canonical((a[0]*v[0]+a[1]*v[1],a[2]*v[0]+a[3]*v[1]))
I=canonical((1,0,0,1)); X=canonical((0,-1,1,0)); U=canonical((1,1,0,1))
C=canonical((1,0,0,-1)); D=canonical((5,0,0,1)); L=canonical((5,0,0,5))

def closure(gens):
    seen={I}; todo=collections.deque([I])
    while todo:
        a=todo.popleft()
        for g in gens:
            b=mul(a,g)
            if b not in seen:
                seen.add(b);todo.append(b)
    return seen

Q=closure((X,U)); G=closure((X,U,C)); Pair=closure((X,U,C,D))
assert len(Q)==576 and len(G)==1152 and len(Pair)==2304
chi={I:0}; todo=collections.deque([I]); checked_edges=0
while todo:
    a=todo.popleft()
    for g,c in ((X,3),(U,1)):
        b=mul(a,g); cb=(chi[a]+c)%6; checked_edges+=1
        if b in chi:
            assert chi[b]==cb
        else:
            chi[b]=cb;todo.append(b)
assert set(chi)==Q and chi[L]==0
P={canonical((a,b)) for a in range(N) for b in range(N)
   if __import__('math').gcd(a,b,N)==1}
assert len(P)==48
s=canonical((1,0)); xs=act(X,s)
darts={(act(q,s),act(q,xs)) for q in Q}
edges={frozenset(d) for d in darts}
assert len(darts)==576 and len(edges)==288 and all(len(e)==2 for e in edges)
adj={p:set() for p in P}
for a,b in map(tuple,edges):
    adj[a].add(b);adj[b].add(a)
triangles={frozenset((p,q,r)) for p in P for q in adj[p]
           for r in adj[p]&adj[q]}
assert len(triangles)==192
assert all(len(adj[p])==12 and all(len(adj[q]&adj[p])==2 for q in adj[p]) for p in P)
def components(vertices, neighbors):
    unseen=set(vertices); sizes=[]
    while unseen:
        seed=unseen.pop(); comp={seed}; todo=[seed]
        while todo:
            p=todo.pop()
            for q in neighbors(p):
                if q in unseen:
                    unseen.remove(q);comp.add(q);todo.append(q)
        sizes.append(len(comp))
    return sorted(sizes)
assert components(P,lambda p:adj[p])==[48]
assert all(components(adj[p],lambda q:adj[q]&adj[p])==[12] for p in P)
lam={p:act(L,p) for p in P}; f={p:act(D,p) for p in P}
edges1={frozenset((a,lam[b])) for a,b in darts}
assert len(edges1)==288 and not(edges&edges1)
assert {frozenset(f[p] for p in e) for e in edges}==edges1
adj1={p:set() for p in P}
for a,b in map(tuple,edges1):
    adj1[a].add(b);adj1[b].add(a)
triangles1={frozenset((p,q,r)) for p in P for q in adj1[p]
           for r in adj1[p]&adj1[q]}
assert len(triangles1)==192 and not(triangles&triangles1)
neighbors=[canonical((k,1)) for k in range(12)]
assert len(set(neighbors))==12
assert {tuple(sorted((k,l))) for k in range(12) for l in range(k+1,12)
        if neighbors[l] in adj[neighbors[k]]}=={
            tuple(sorted((k,(k+1)%12))) for k in range(12)}
assert {tuple(sorted((k,l))) for k in range(12) for l in range(k+1,12)
        if neighbors[l] in adj1[neighbors[k]]}=={
            tuple(sorted((k,(k+5)%12))) for k in range(12)}
assert mul(D,mul(X,D))==mul(L,X)
assert mul(D,mul(U,D))==canonical((1,5,0,1))
assert mul(C,mul(U,C))==canonical((1,-1,0,1))
assert mul(C,mul(X,C))==X
stab={q for q in Q if act(q,s)==s}; upper=closure((U,))
assert stab==upper and len(stab)==12
lower={mul(X,mul(q,X)) for q in upper}
T={I,L}; NN={I,L,X,mul(L,X)}
B0={mul(t,u) for t in T for u in upper}
assert len(lower)==12 and upper&lower=={I}
assert B0&NN==T and B0&lower=={I}
triple=[mul(u,mul(t,v)) for u in upper for t in T for v in lower]
assert len(set(triple))==len(triple)==288
fixed=[p for p in P if act(U,p)==p and act(C,p)==p]
assert set(fixed)=={s,lam[s]}

def matmul_int(a,b):
    return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],
            a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
A=(1,-1,1,0); Ai=(1,0,0,1); Ap=[Ai]
for k in range(1,7):
    Ai=matmul_int(Ai,A);Ap.append(Ai)
assert Ap[3]==(-1,0,0,-1) and Ap[6]==Ap[0]
avec=[(Ap[(-k)%6][0],Ap[(-k)%6][2]) for k in range(12)]
integer_edge_checks=0
for k in range(12):
    for sign in (-1,1):
        l=(k+sign)%12
        v=neighbors[k];z=neighbors[l]
        b=canonical((v[0],z[0],v[1],z[1]))
        det=(b[0]*b[3]-b[1]*b[2])%12
        if det==11:
            b=canonical((b[0],-b[1],b[2],-b[3]))
        assert b in Q
        w=(Ap[(-chi[b])%6][0],Ap[(-chi[b])%6][2])
        delta=(avec[l][0]-avec[k][0],avec[l][1]-avec[k][1])
        assert delta==w
        integer_edge_checks+=1

torus_controls=[]
for m in (3,4,5,6,8):
    W=list(itertools.product(range(m), repeat=2))
    dd={(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)}
    ad={p:{((p[0]+d[0])%m,(p[1]+d[1])%m) for d in dd} for p in W}
    tri={frozenset((p,q,r)) for p in W for q in ad[p] for r in ad[p]&ad[q]}
    prescribed=set()
    for x,y in W:
        p=(x,y);q=((x+1)%m,y);r=(x,(y+1)%m);s1=((x+1)%m,(y+1)%m)
        prescribed.add(frozenset((p,q,s1)));prescribed.add(frozenset((p,r,s1)))
    expected=(m>=4)
    assert (tri==prescribed)==expected
    torus_controls.append({'m':m,'vertices':len(W),'edges':sum(map(len,ad.values()))//2,
        'prescribed_faces':len(prescribed),'all_graph_triangles':len(tri),
        'faces_equal_graph_triangles':tri==prescribed,
        'expected_statement_scope':expected})

def phi(n):
    return sum(__import__('math').gcd(a,n)==1 for a in range(n))
table={1:[3,4,6],2:[5,8,10,12],3:[7,9,14,18],4:[15,16,20,30],
       5:[11,22],6:[13,26],8:[17,34],9:[19,38]}
assert all(phi(n)//2==order for order,ns in table.items() for n in ns)
assert all((phi(n)//2>=3)==(n in (7,9,11) or n>=13) for n in range(3,1001))
result={
 'author':'GPT-6 Astra (OpenAI), ChatGPT Pro mode',
 'exposure':'Constructed before any Chapter 2 or existing proof/certificate was opened; statement-only packets only.',
 'scope':'Exact finite controls only; the general proof is in REPROOF_FROZEN.md.',
 'Q12_order':len(Q),'G12_order':len(G),'pair_group_order':len(Pair),
 'primitive_sign_classes':len(P),'chi_generator_edges_verified':checked_edges,
 'chi_scalar5':chi[L],'chi_fiber_sizes':dict(collections.Counter(chi.values())),
 'surface0_counts':[len(P),len(edges),len(triangles)],
 'surface1_counts':[len(P),len(edges1),len(triangles1)],
 'base_links':'Every induced link is connected C12; steps 1 and 5 checked in the common indexing.',
 'edge_and_face_sets_disjoint':True,
 'pinned_product_image':len(set(triple)),
 'integer_neighbor_displacement_checks':integer_edge_checks,
 'stabilizer_fixed_points':[list(p) for p in fixed],
 'torus_controls':torus_controls,
 'unit_table_verified':table,
 'threshold_finite_control_range':[3,1000],
}
out=Path(__file__).with_name('independent_base12_certificate.json')
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
