"""Exact finite controls for Originals361–365.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/three_nets_338_346.
Target counts, selected index check summaries and EJ2.11 were exposed.
This independently written control is not a claim of unexposed discovery.
"""
from itertools import combinations, permutations, product
from collections import Counter, deque
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

start=datetime.now(timezone.utc).isoformat()
W=Path(__file__).resolve().parent
blocks=[set(range(3*i,3*i+3)) for i in range(3)]
vertices=[frozenset((a,b)) for a,b in combinations(range(9),2) if a//3!=b//3]
vi={v:i for i,v in enumerate(vertices)}
support=[frozenset(x//3 for x in v) for v in vertices]
def linked(i,j):
    if i==j:return False
    return not bool(vertices[i]&vertices[j]) if support[i]==support[j] else bool(vertices[i]&vertices[j])
adj=[frozenset(j for j in range(27) if linked(i,j)) for i in range(27)]
triads=[frozenset(t) for t in combinations(range(27),3) if all(not linked(i,j) for i,j in combinations(t,2))]
sixers=[frozenset(t) for t in combinations(range(27),6) if all(not linked(i,j) for i,j in combinations(t,2))]
assert len(triads)==720 and len(sixers)==72
def grid_of(t):return frozenset(set(t)|{v for v in range(27) if v not in t and len(adj[v]&t)==2})
grids=sorted(set(map(grid_of,triads)),key=lambda s:tuple(sorted(s)))
assert len(grids)==120
partition=tuple(frozenset(i for i,s in enumerate(support) if k not in s) for k in range(3))
X=partition[2]

def triad_type(t):
    groups={s:[i for i in t if support[i]==s] for s in set(support[i] for i in t)}
    if len(groups)==1:return 'coordinate'
    if len(groups)==3:return 'III'
    double=next(v for v in groups.values() if len(v)==2)
    single=next(v[0] for v in groups.values() if len(v)==1)
    common=next(iter(vertices[double[0]]&vertices[double[1]]))
    shared=next(iter(support[double[0]]&support[single]))
    return 'I' if common//3==shared else 'II'
type_counts=Counter(map(triad_type,triads))
assert type_counts=={'coordinate':18,'I':324,'II':162,'III':216}

perms=list(permutations(range(3)))
H=[]
for perm_blocks in perms:
    for inside in product(perms,repeat=3):
        f={3*b+a:3*perm_blocks[b]+inside[b][a] for b in range(3) for a in range(3)}
        H.append(tuple(vi[frozenset(f[a] for a in v)] for v in vertices))
assert len(set(H))==1296
def act(p,s):return frozenset(p[i] for i in s)
H_X=[p for p in H if act(p,X)==X]
assert len(H_X)==432
triad_orbits=[];left=set(triads)
while left:
    t=min(left,key=lambda s:tuple(sorted(s)))
    orbit={act(p,t) for p in H}
    assert orbit<=left
    triad_orbits.append({'type':triad_type(t),'size':len(orbit),'representative':sorted(t)})
    left-=orbit
assert {r['type']:r['size'] for r in triad_orbits}==type_counts

# All grids by three explicit families relative to the canonical partition.
def vertex(a,b):return vi[frozenset((a,b))]
bowties=[]
for missing in range(3):
    alpha,beta=sorted({0,1,2}-{missing})
    A,B,C=blocks[alpha],blocks[beta],blocks[missing]
    for a,b,c in product(A,B,C):
        g=frozenset([vertex(a,b)]+
            [vertex(x,y) for x in A-{a} for y in B-{b}]+
            [vertex(x,c) for x in A-{a}]+[vertex(y,c) for y in B-{b}])
        assert g in grids
        bowties.append(g)
assert len(set(bowties))==81
triangle_grids=[]
A,B,C=map(sorted,blocks)
for u,v in product(perms,repeat=2):
    g=frozenset(vertex(x,y) for a in range(3)
        for x,y in [(A[a],B[u[a]]),(A[a],C[v[a]]),(B[u[a]],C[v[a]])])
    assert g in grids
    triangle_grids.append(g)
assert len(set(triangle_grids))==36
assert set(grids)==set(partition)|set(bowties)|set(triangle_grids)

intersections=Counter(len(g&X) for g in grids)
assert intersections=={9:1,0:2,5:27,2:54,3:36}
relative_orbits=[];left=set(grids)
while left:
    g=min(left,key=lambda s:tuple(sorted(s)))
    orbit={act(p,g) for p in H_X};assert orbit<=left
    relative_orbits.append({'intersection_size':len(g&X),'size':len(orbit),'representative':sorted(g)})
    left-=orbit
assert {r['intersection_size']:r['size'] for r in relative_orbits}==intersections
intersection_fibres=Counter(g&X for g in grids if len(g&X) in (2,3,5))
assert Counter((len(s),n) for s,n in intersection_fibres.items())=={(5,3):9,(2,3):18,(3,6):6}
for s,n in intersection_fibres.items():
    degrees=sorted(len(adj[v]&s) for v in s)
    assert degrees=={2:[0,0],3:[2,2,2],5:[2,2,2,2,4]}[len(s)]

# Linked triads are complementary triples in a sixer.
link={t:set() for t in triads}
for s in sixers:
    for t in combinations(sorted(s),3):
        t=frozenset(t);link[t].add(s-t)
assert {len(v) for v in link.values()}=={2}
components=[];left=set(triads)
while left:
    t=min(left,key=lambda s:tuple(sorted(s)));seen={t};todo=[t]
    while todo:
        for u in link[todo.pop()]:
            if u not in seen:seen.add(u);todo.append(u)
    assert len(seen)==6
    components.append(seen);left-=seen
profiles=Counter(tuple(sorted(Counter(map(triad_type,c)).items())) for c in components)
assert profiles=={(('coordinate',6),):3,(('I',4),('II',2)):81,(('III',6),):36}
examples=[]
for typ in ['I','III']:
    first=next(t for t in triads if triad_type(t)==typ)
    cycle=[first];prev=None;cur=first
    while True:
        nxt=min((x for x in link[cur] if x!=prev),key=lambda s:tuple(sorted(s)))
        if nxt==first:break
        cycle.append(nxt);prev,cur=cur,nxt
    assert len(cycle)==6
    examples.append({'type':typ,'cycle':[{'kind':triad_type(t),'vertices':[sorted(vertices[i]) for i in sorted(t)]} for t in cycle]})

# Each coorientation is a partition of a grid into three independent triads.
families={}
for g in grids:
    ts=[t for t in triads if t<=g]
    fs={frozenset(f) for f in combinations(ts,3) if len(set().union(*f))==9}
    assert len(ts)==6 and len(fs)==2
    families[g]=fs
objects={(g,f) for g,fs in families.items() for f in fs}
opposed={t:frozenset(v for v in range(27) if all(linked(v,x) for x in t)) for t in triads}
assert all(u in link and opposed[u]==t for t,u in opposed.items())
def O(x):
    g,f=x;ff=frozenset(opposed[t] for t in f);gg=frozenset().union(*ff)
    assert (gg,ff) in objects
    return gg,ff
def C(x):
    g,f=x;return g,next(ff for ff in families[g] if ff!=f)
assert all(O(O(x))==C(C(x))==x for x in objects)
assert all(O(C(O(C(O(C(x))))))==x for x in objects)
coorbits=[];left=set(objects)
while left:
    x=next(iter(left));seen={x};todo=[x]
    while todo:
        y=todo.pop()
        for z in [O(y),C(y)]:
            if z not in seen:seen.add(z);todo.append(z)
    assert len(seen)==6
    assert len({g for g,f in seen})==3
    coorbits.append(seen);left-=seen
assert len(objects)==240 and len(coorbits)==40

# Weyl generators from the already proved explicit integral model.
def vector(a,*b):return (a,)+b
h=(1,0,0,0,0,0,0)
E={i:tuple(int(k==i) for k in range(7)) for i in range(1,7)}
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def scale(k,x):return tuple(k*a for a in x)
def dot(x,y):return x[0]*y[0]-sum(a*b for a,b in zip(x[1:],y[1:]))
def pair(i,j):return add(add(h,scale(-1,E[i])),scale(-1,E[j]))
Q={i:add(scale(2,h),tuple(-sum(E[j][k] for j in range(1,7) if j!=i) for k in range(7))) for i in range(1,7)}
line=[]
for v in vertices:
    a,b=sorted(v)
    if a<3 and b<6:line.append(pair(a+1,b+1))
    elif a<3:
        line.append(Q[a+1] if b==6 else E[a+1] if b==7 else pair(*[i for i in range(1,4) if i!=a+1]))
    else:
        line.append(E[a+1] if b==6 else Q[a+1] if b==7 else pair(*[i for i in range(4,7) if i!=a+1]))
li={v:i for i,v in enumerate(line)}
roots=[add(E[i],scale(-1,E[i+1])) for i in range(1,6)]+[add(h,tuple(-sum(E[j][k] for j in (1,2,3)) for k in range(7)))]
gens=[tuple(li[add(v,scale(dot(v,r),r))] for v in line) for r in roots]
weyl={tuple(range(27))};todo=list(weyl)
while todo:
    p=todo.pop()
    for q in gens:
        z=tuple(q[i] for i in p)
        if z not in weyl:weyl.add(z);todo.append(z)
assert len(weyl)==51840
Y=frozenset(set(X)|{i for i,v in enumerate(vertices) if 6 in v})
envelopes={act(p,Y) for p in weyl}
assert len(envelopes)==36
for y in envelopes:
    stars=[frozenset(t) for t in combinations(sorted(y),5) if all(not linked(i,j) for i,j in combinations(t,2))]
    assert len(stars)==6
    inverse={v:frozenset(j for j,s in enumerate(stars) if v in s) for v in y}
    assert all(len(s)==2 for s in inverse.values()) and len(set(inverse.values()))==15
    assert all(linked(i,j)==(not bool(inverse[i]&inverse[j])) for i,j in combinations(y,2))
    inner=[g for g in grids if g<=y]
    assert len(inner)==10
    for g in inner:
        intersections_star={s&g for s in stars}
        assert len(intersections_star)==6 and all(len(t)==3 for t in intersections_star)
assert all(sum(g<=y for y in envelopes)==3 for g in grids)
stabY=[p for p in weyl if act(p,Y)==Y]
stabYX=[p for p in stabY if act(p,X)==X]
triangle=frozenset(vertex(a,b) for a,b in zip(blocks[0],blocks[1]))
stabYXT=[p for p in stabYX if act(p,triangle)==triangle]
assert len(stabY)==1440 and len(stabYX)==144 and len(stabYXT)==24
assert len({tuple(p[i] for i in sorted(Y)) for p in stabY})==720
assert len({tuple(p[i] for i in sorted(X)) for p in stabYX})==72
assert len({tuple(p[i] for i in sorted(X)) for p in H_X})==72

finish=datetime.now(timezone.utc).isoformat()
result=dict(started_at_utc=start,finished_at_utc=finish,program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    triad_orbits=triad_orbits,grid_orbits=relative_orbits,
    intersection_fibres=[{'size':k[0],'multiplicity':k[1],'number':v} for k,v in sorted(Counter((len(s),n) for s,n in intersection_fibres.items()).items())],
    linked_hexagon_profiles=[{'profile':list(k),'number':v} for k,v in profiles.items()],linked_hexagon_examples=examples,
    cooriented_objects=len(objects),coorientation_orbits=len(coorbits),coorientation_orbit_size=6,
    KG15_envelopes=len(envelopes),grids_per_envelope=10,envelopes_per_grid=3,
    stabilizers={'KG15':len(stabY),'KG15_and_grid':len(stabYX),'KG15_grid_triangle':len(stabYXT)},
    actual_finite_control=True,proof_assistant_verification=False,all_assertions_passed=True)
(W/'control.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
