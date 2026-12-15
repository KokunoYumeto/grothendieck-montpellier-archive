"""Independent exact shadow/reconstruction control for Original 368.
Only the already established partial-section definition is an input.
No other workspace code, certificate, or proof is read.
"""
from itertools import combinations, permutations, product
from collections import deque, Counter
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json

start = datetime.now(timezone.utc).isoformat()
vertices = [frozenset(((i,a),(j,b))) for i,j in combinations(range(3),2)
            for a,b in product(range(3),repeat=2)]
index = {v:i for i,v in enumerate(vertices)}
support = [frozenset(i for i,a in v) for v in vertices]
def edge(i,j):
    if i == j:
        return False
    if support[i] == support[j]:
        return not bool(vertices[i]&vertices[j])
    return bool(vertices[i]&vertices[j])
adj = [frozenset(j for j in range(27) if edge(i,j)) for i in range(27)]
X = frozenset(i for i in range(27) if support[i] == {0,1})
outside = frozenset(range(27))-X
def independent(t):
    return all(not edge(i,j) for i,j in combinations(t,2))
triads = tuple(frozenset(t) for t in combinations(sorted(X),3) if independent(t))
assert len(triads) == 6
shadow = {v:adj[v]&X for v in outside}
assert set(shadow.values()) == set(triads)
assert Counter(shadow.values()) == Counter({t:3 for t in triads})
families = tuple(frozenset(t for t in triads if t==s or not t&s) for s in triads)
families = tuple(sorted(set(families),key=lambda f:sorted(sorted(t) for t in f)))
assert len(families) == 2 and all(len(f)==3 for f in families)
assert all(len(s&t)==1 for s in families[0] for t in families[1])
complementary = tuple(frozenset(t) for t in combinations(sorted(outside),3)
                      if independent(t)
                      and len({shadow[v] for v in t})==3
                      and all(not shadow[v]&shadow[w] for v,w in combinations(t,2)))
assert len(complementary)==6
assert set().union(*complementary)==set(outside)
assert sum(map(len,complementary))==len(outside)
cross = {(u,v):sum(edge(x,y) for x in u for y in v)
         for u,v in combinations(range(6),2)
         for u,v in [(complementary[u],complementary[v])]}
opposite = {}
for u in complementary:
    vv=[v for v in complementary if v!=u and sum(edge(x,y) for x in u for y in v)==9]
    assert len(vv)==1
    opposite[u]=vv[0]
    assert all(sum(edge(x,y) for x in u for y in v) in (0,6,9)
               for v in complementary if v!=u)
I0 = tuple(sorted({frozenset((u,opposite[u])) for u in complementary},
                  key=lambda p:sorted(sorted(u) for u in p)))
assert len(I0)==3
block = [frozenset().union(*p) for p in I0]
quotient = {v:c for c,b in enumerate(block) for v in b}
triad_index = {t:i for i,t in enumerate(triads)}
coords = {v:(triad_index[shadow[v]],quotient[v]) for v in outside}
assert set(coords.values())==set(product(range(6),range(3)))
inverse_coords = {c:v for v,c in coords.items()}

def recovered_edge(v,w):
    if v==w:
        return False
    if v in X and w in X:
        return edge(v,w)
    if v in X:
        return v in shadow[w]
    if w in X:
        return w in shadow[v]
    a,c=coords[v];b,d=coords[w]
    if a==b:
        return False
    if not triads[a]&triads[b]:
        return c!=d
    assert len(triads[a]&triads[b])==1
    return c==d

assert all(recovered_edge(v,w)==edge(v,w) for v,w in combinations(range(27),2))
for v,w in product(outside,repeat=2):
    sigma,tau=shadow[v],shadow[w]
    relation=(v==w or (len(sigma&tau)==1 and edge(v,w))
              or (not sigma&tau and not edge(v,w)))
    assert relation==(quotient[v]==quotient[w])

# The cross-family adjacency graph is exactly three complete bipartite blocks.
cross_adj = {v:{w for w in outside if edge(v,w) and len(shadow[v]&shadow[w])==1}
             for v in outside}
seen=set();components=[]
for v in sorted(outside):
    if v in seen:continue
    todo=[v];comp=set()
    while todo:
        w=todo.pop()
        if w in comp:continue
        comp.add(w);todo.extend(cross_adj[w]-comp)
    seen|=comp;components.append(frozenset(comp))
assert set(components)==set(block)
for b in block:
    assert len(b)==6 and all(len(adj[v]&b)==3 for v in b)
    halves=[u for u in complementary if u<=b]
    assert len(halves)==2
    assert all(edge(v,w) for v in halves[0] for w in halves[1])

def compose(p,q):
    return tuple(p[q[i]] for i in range(27))
def image(p,s):
    return frozenset(p[i] for i in s)
def permutation(f):
    inv={f[a]:a for a in range(3)}
    def point(i,a):
        return (1,f[a]) if i==0 else (0,inv[a]) if i==1 else (2,a)
    return tuple(index[frozenset(point(i,a) for i,a in v)] for v in vertices)
generators=[permutation(f) for f in permutations(range(3))]
identity=tuple(range(27));parity={identity:0};queue=deque([identity])
while queue:
    p=queue.popleft()
    for g in generators:
        q=compose(g,p)
        if q in parity:
            assert parity[q]==1-parity[p]
        else:
            parity[q]=1-parity[p];queue.append(q)
group=tuple(parity);even=tuple(g for g in group if parity[g]==0)
assert len(group)==36 and len(even)==18
assert all(edge(i,j)==edge(g[i],g[j]) for g in group for i,j in combinations(range(27),2))
def orbits(group,domain):
    remaining=set(domain);result=[]
    while remaining:
        v=min(remaining);o=frozenset(g[v] for g in group)
        assert o<=remaining;remaining-=o;result.append(o)
    return tuple(result)
assert set(orbits(group,outside))==set(block)
assert set(orbits(even,outside))==set(complementary)
assert orbits(group,X)==(X,)

# Each envelope is identified explicitly with all pairs of the six X-triads.
envelopes=[]
for c,b in enumerate(block):
    env=X|b;pairmap={}
    for x in X:
        pairmap[x]=frozenset(triad_index[t] for t in triads if x in t)
    for v in b:
        sigma=shadow[v]
        fam=next(f for f in families if sigma in f)
        pairmap[v]=frozenset(triad_index[t] for t in fam if t!=sigma)
    assert set(pairmap.values())=={frozenset(p) for p in combinations(range(6),2)}
    assert all(edge(v,w)==(not pairmap[v]&pairmap[w]) for v,w in combinations(env,2))
    envelopes.append({'index':c,'vertices':sorted(env),
                      'pair_map':{str(v):sorted(p) for v,p in pairmap.items()}})

# Every envelope has one outside vertex per X-shadow. Enumerate all 3^6 choices.
fibres=[[v for v in outside if shadow[v]==t] for t in triads]
valid=[]
for choice in product(*fibres):
    ok=all(edge(choice[i],choice[j])==bool(triads[i]&triads[j])
           for i,j in combinations(range(6),2))
    if ok:valid.append(frozenset(choice))
assert len(valid)==3 and set(valid)==set(block)

# The typed complementary-triad terminology, and the linked six-cycle.
relation_counts=Counter(cross.values())
assert relation_counts=={0:6,6:6,9:3}
linked={u:{v for v in complementary if v!=u and sum(edge(x,y) for x in u for y in v)==0}
        for u in complementary}
assert all(len(v)==2 for v in linked.values())
visited=set();todo=[complementary[0]]
while todo:
    u=todo.pop()
    if u in visited:continue
    visited.add(u);todo.extend(linked[u]-visited)
assert len(visited)==6

finish=datetime.now(timezone.utc).isoformat()
report={
 'start_utc':start,'finish_utc':finish,'all_assertions_passed':True,
 'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'vertices':[sorted(v) for v in vertices], 'grid':sorted(X),
 'X_triads':[sorted(t) for t in triads],
 'shadows':{str(v):sorted(t) for v,t in shadow.items()},
 'complementary_triads':[sorted(u) for u in complementary],
 'opposition_pairs':[[sorted(u) for u in sorted(p,key=lambda t:sorted(t))] for p in I0],
 'quotient_coordinates':{str(v):list(c) for v,c in coords.items()},
 'K33_blocks':[sorted(b) for b in block],
 'inner_generators':generators,'inner_group_order':len(group),'even_order':len(even),
 'inner_outside_orbits':[sorted(o) for o in orbits(group,outside)],
 'even_outside_orbits':[sorted(o) for o in orbits(even,outside)],
 'envelopes':envelopes,'all_729_selections_checked':True,
 'complementary_triad_relation_counts':dict(relation_counts),
 'scope':'One canonical grid, sufficient for every grid by the established full-W transitivity; complete reconstruction and all induced adjacency checks.'
}
Path(__file__).with_name('strict_certificate.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ['start_utc','finish_utc','all_assertions_passed','program_sha256','inner_group_order','even_order','complementary_triad_relation_counts']},indent=2))
