"""Independent root-auditor reconstruction of the two unit003 examples.

Written from the matrices and geometric statements after reading the chapter
and primary proofs; does not import the writer's check program or its output.
"""
from itertools import product, combinations
from collections import deque, Counter
from pathlib import Path
import json,re

def comp(p,q):return tuple(p[q[i]] for i in range(len(p)))
def closure(gens):
    ident=tuple(range(len(gens[0]))); seen={ident}; todo=deque([ident])
    while todo:
        p=todo.popleft()
        for g in gens:
            q=comp(g,p)
            if q not in seen:seen.add(q);todo.append(q)
    return seen
def components(adj):
    left=set(adj); out=[]
    while left:
        seed=next(iter(left)); seen={seed}; todo=[seed]
        for a in todo:
            for b in adj[a]:
                if b not in seen:seen.add(b);todo.append(b)
        left-=seen;out.append(seen)
    return out
def residue(v,edges,faces):
    es=[e for e in edges if v in e];fs=[f for f in faces if v in f]
    adj={('e',e):set() for e in es};adj.update({('f',f):set() for f in fs})
    for e in es:
        for f in fs:
            if e<=f:adj['e',e].add(('f',f));adj['f',f].add(('e',e))
    assert all(len(n)==2 for n in adj.values())
    return sorted(map(len,components(adj)))

# Enumerate all 125 ambient field points; selected lines and planes are their
# complete affine point sets, not merely their selected endpoints or vertices.
A5=list(product(range(5),repeat=3)); index5={v:i for i,v in enumerate(A5)}
funcs=(lambda x,y,z:((1-x+y+z)%5,y,z),lambda x,y,z:(y,x,z),lambda x,y,z:(x,z,y))
g5=[tuple(index5[f(*v)] for v in A5) for f in funcs]
G5=closure(g5); assert len(G5)==300
v0=index5[0,0,0];line0=frozenset(index5[x,0,0] for x in range(5))
plane0=frozenset(index5[x,y,0] for x,y in product(range(5),repeat=2))
V5={g[v0] for g in G5}
L5={frozenset(g[i] for i in line0) for g in G5}
F5={frozenset(g[i] for i in plane0) for g in G5}
assert (len(V5),len(L5),len(F5))==(25,75,25)
E5={frozenset(L&V5) for L in L5};T5={frozenset(F&V5) for F in F5}
assert len(E5)==75 and len(T5)==25 and all(len(e)==2 for e in E5)
assert all(len(t)==6 for t in T5)
flags5={(v,L,F) for L in L5 for F in F5 if L<=F for v in L&V5}
assert len(flags5)==300
assert all(sum(L<=F for F in F5)==2 for L in L5)
assert all(sum(v in L and L<=F for L in L5)==2 for F in F5 for v in F&V5)
assert {residue(v,E5,T5).__repr__() for v in V5}=={'[6, 6]'}
assert len(closure(g5[1:]))==6 and sum(g[v0]==v0 for g in G5)==12
base=(v0,line0,plane0)
images={(g[v0],frozenset(g[i] for i in line0),frozenset(g[i] for i in plane0)) for g in G5}
assert images==flags5
for r,g in enumerate(g5):
    im=(g[v0],frozenset(g[i] for i in line0),frozenset(g[i] for i in plane0))
    assert [i for i in range(3) if base[i]!=im[i]]==[r]
assert all(index5[v] in V5 for v in ((0,0,0),(1,0,0),(0,1,0),(0,0,1)))

# Projective 2 by 2 arithmetic over F13, normalized by first nonzero entry.
mod=13
def norm(M):
    M=tuple(a%mod for a in M); inv=pow(next(a for a in M if a),-1,mod)
    return tuple(a*inv%mod for a in M)
I=(1,0,0,1)
def mm(M,N):
    a,b,c,d=M;e,f,g,h=N
    return norm((a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h))
def mi(M):
    a,b,c,d=M;return norm((d,-b,-c,a))
def power(M,n):
    R=I
    for _ in range(n):R=mm(R,M)
    return R
x=norm((0,1,12,0));y=norm((1,2,5,11));z=mi(mm(x,y))
a=norm((1,10,5,12));h=norm((1,7,7,12))
assert power(x,2)==power(y,3)==power(z,7)==I
G={I};todo=deque([I])
while todo:
    b=todo.popleft()
    for c in (x,y):
        d=mm(c,b)
        if d not in G:G.add(d);todo.append(d)
assert len(G)==1092
U={power(z,j) for j in range(7)};assert len(U)==7
def cos(g):return min(mm(g,u) for u in U)
S=sorted({cos(g) for g in G});idx={v:i for i,v in enumerate(S)}
origin=idx[cos(I)];assert len(S)==156
E={frozenset((idx[cos(g)],idx[cos(mm(g,x))])) for g in G}
T={frozenset(idx[cos(mm(g,power(y,j)))] for j in range(3)) for g in G}
assert len(E)==546 and len(T)==364 and all(len(f)==3 for f in T)
assert all(sum(e<=f for f in T)==2 for e in E)
assert residue(origin,E,T)==[14]
lam=tuple(idx[cos(mm(g,a))] for g in S)
assert all(lam[lam[i]]==i and lam[i]!=i for i in range(156))
adj={i:set() for i in range(156)}
for e in E:
    u,v=tuple(e);adj[u].add(v);adj[v].add(u)
dist={origin:0};todo=deque([origin])
while todo:
    v=todo.popleft()
    for w in adj[v]:
        if w not in dist:dist[w]=dist[v]+1;todo.append(w)
assert [Counter(dist.values())[i] for i in range(6)]==[1,7,21,56,63,8]
assert dist[lam[origin]]==5
assert not ({frozenset(lam[v] for v in e) for e in E}&E)

# Rebuild all 24 double-coset rows and compare with the printed chapter table.
def dc(g):return min(mm(mm(u,g),v) for u in U for v in U)
orbit_reps=sorted({dc(g) for g in S},key=lambda g:(dist[idx[cos(g)]],g))
oi={g:i for i,g in enumerate(orbit_reps)}
sizes=Counter(oi[dc(g)] for g in S)
assert len(oi)==24 and sorted(sizes.values())==[1,1]+[7]*22
table=[]
for j,g in enumerate(orbit_reps):
    neigh=sorted({oi[dc(mm(mm(g,u),x))] for u in U})
    table.append((j,g,dist[idx[cos(g)]],neigh))
text=(Path(__file__).parents[1]/'chapters/003_incidence_polyhedra.tex').read_text()
pat=r'^(\d+)&\$\((\d+),(\d+),(\d+),(\d+)\)\$&(\d+)&([0-9,]+)\\\\'
printed=[(int(m[0]),tuple(map(int,m[1:5])),int(m[5]),list(map(int,m[6].split(','))))
         for m in re.findall(pat,text,re.M)]
assert printed==table,(printed,table)
word=I
for b in (x,y,x,mi(y),x,y,x,mi(y),x,mi(y),x,y):word=mm(word,b)
assert word==norm((1,1,0,1))
path=I
for b in (x,power(z,3),x,power(z,3),x,power(z,4),x,power(z,4),x):path=mm(path,b)
assert cos(path)==cos(a)
assert mm(mm(a,x),mi(a))==norm((1,2,0,12))
assert oi[dc(mm(mm(a,x),mi(a)))]==16

quotient=sorted({min(i,lam[i]) for i in range(156)})
qindex={v:i for i,v in enumerate(quotient)}
q=lambda v:qindex[min(v,lam[v])]
QE={frozenset(q(v) for v in e) for e in E}
QT={frozenset(q(v) for v in f) for f in T}
assert (len(quotient),len(QE),len(QT))==(78,546,364)
assert all(len(e)==2 for e in QE) and all(len(f)==3 for f in QT)
assert all(sum(e<=f for f in QT)==2 for e in QE)
assert all(residue(v,QE,QT)==[14,14] for v in range(78))
flags={(v,e,f) for e in QE for f in QT if e<=f for v in e};assert len(flags)==2184
def theta(g):return mm(mm(h,g),mi(h))
def left(g):return tuple(idx[cos(mm(g,v))] for v in S)
r=tuple(idx[cos(mm(theta(v),x))] for v in S)
assert comp(r,r)==tuple(range(156)) and comp(r,lam)==comp(lam,r)
oldgens=(r,comp(r,left(y)),comp(r,left(x)))
newgens=tuple(tuple(q(g[v]) for v in quotient) for g in oldgens)
GG=closure(newgens);assert len(GG)==2184
assert len(closure(newgens[1:]))==14
q0=q(origin);assert sum(g[q0]==q0 for g in GG)==28
be=frozenset((q0,q(idx[cos(x)])))
bf=frozenset(q(idx[cos(power(y,j))]) for j in range(3))
base=(q0,be,bf)
ims={(g[q0],frozenset(g[v] for v in be),frozenset(g[v] for v in bf)) for g in GG}
assert ims==flags
for k,g in enumerate(newgens):
    im=(g[q0],frozenset(g[v] for v in be),frozenset(g[v] for v in bf))
    assert [i for i in range(3) if base[i]!=im[i]]==[k]

report={'independent_auditor':'root; GPT-6 Astra Pro; inherited effort',
 'characteristic_five':{'ambient_field_points':125,'vertices':25,'selected_full_lines':75,
 'selected_full_planes':25,'flags':300,'generated_group':300,'geometric_vertex_stabilizer':12,
 'formal_vertex_stabilizer':6,'every_vertex_residue':[6,6],'rank_changes_verified':True},
 'fold':{'PSL_group':1092,'original_vertices':156,'edges':546,'triangles':364,
 'distance_spheres':[1,7,21,56,63,8],'paired_distance':5,'all_printed_orbit_rows_verified':24,
 'folded_vertices':78,'flags_and_full_group':2184,'geometric_vertex_stabilizer':28,
 'formal_vertex_stabilizer':14,'every_folded_vertex_residue':[14,14],
 'rank_changes_verified':True,'edge_image_disjointness':True}}
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
