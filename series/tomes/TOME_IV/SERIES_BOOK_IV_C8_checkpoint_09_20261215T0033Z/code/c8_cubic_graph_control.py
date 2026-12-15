"""Exact finite models of the cubic-line graph and E6 roots (originals352–353).
GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV, C8, root.
The root had indexed check-summary exposure before this reconstruction.
No matching author-proof body or independent worker's proof/code is used.
"""
from itertools import combinations, product
from collections import Counter, deque
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import sympy as sp

start = datetime.now(timezone.utc).isoformat()
zero = (0,)*7
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def scale(k,x): return tuple(k*a for a in x)
def dot(x,y): return x[0]*y[0]-sum(a*b for a,b in zip(x[1:],y[1:]))
basis = [tuple(int(i==j) for i in range(7)) for j in range(7)]
h = basis[0]
e = {i:basis[i] for i in range(1,7)}
lines = dict((f'E{i}',e[i]) for i in range(1,7))
lines.update((f'L{i}{j}',sub(sub(h,e[i]),e[j])) for i,j in combinations(range(1,7),2))
lines.update((f'Q{i}',sub(scale(2,h),tuple(sum(e[j][k] for j in range(1,7) if j!=i) for k in range(7)))) for i in range(1,7))
names = list(lines)
vectors = list(lines.values())
idx = {v:i for i,v in enumerate(vectors)}
adj = [sum(1<<j for j,w in enumerate(vectors) if i!=j and dot(v,w)==1) for i,v in enumerate(vectors)]
def linked(i,j): return bool(adj[i] & (1<<j))
assert len(vectors)==27 and all(dot(v,v)==-1 for v in vectors)
assert {x.bit_count() for x in adj} == {10}
common = Counter((linked(i,j),(adj[i]&adj[j]).bit_count()) for i,j in combinations(range(27),2))
assert set(common)=={(True,1),(False,5)}

# An explicit bijection from size-two partial sections of three3sets.
# Its component tags AB,AC,BC have the usual coordinate order.
sections = list(product(('AB','AC','BC'),range(3),range(3)))
image = {}
for comp,a,b in sections:
    if comp=='AB': name=f'L{a+1}{b+4}'
    elif comp=='AC':
        i=a+1
        if b==0: name=f'E{i}'
        elif b==1: name=f'Q{i}'
        else: name='L'+''.join(str(j) for j in range(1,4) if j!=i)
    else:
        i=a+4
        if b==0: name=f'Q{i}'
        elif b==1: name=f'E{i}'
        else: name='L'+''.join(str(j) for j in range(4,7) if j!=i)
    image[comp,a,b]=names.index(name)
assert len(set(image.values()))==27
def partial_adj(x,y):
    c,a,b=x;d,u,v=y
    if c==d: return a!=u and b!=v
    dx=dict(zip(c,(a,b)));dy=dict(zip(d,(u,v)))
    common_coordinate=(set(c)&set(d)).pop()
    return dx[common_coordinate]==dy[common_coordinate]
assert all(partial_adj(x,y)==linked(image[x],image[y]) for x,y in combinations(sections,2))
inverse={v:k for k,v in image.items()}
assert all(inverse[image[x]]==x for x in sections)

independent = [t for t in combinations(range(27),3) if all(not linked(i,j) for i,j in combinations(t,2))]
assert len(independent)==720
distributions = Counter()
grids = set()
complementary_grids = set()
for t in independent:
    counts = {n:[v for v in range(27) if v not in t and sum(linked(v,x) for x in t)==n] for n in range(4)}
    distributions[tuple(len(counts[n]) for n in range(4))]+=1
    grids.add(tuple(sorted(t+tuple(counts[2]))))
    complementary_grids.add(tuple(counts[1]))
assert distributions==Counter({(6,9,6,3):720})
assert len(grids)==120 and complementary_grids==grids
for g in grids:
    assert len(g)==9
    assert all(sum(linked(i,j) for j in g if j!=i)==4 for i in g)
    assert sum(all(not linked(i,j) for i,j in combinations(t,2)) for t in combinations(g,3))==6
    assert all(sum(linked(i,k) and linked(j,k) for k in g if k not in (i,j)) == (1 if linked(i,j) else 2) for i,j in combinations(g,2))
grids=sorted(grids)
grid_index={g:i for i,g in enumerate(grids)}
partitions=set()
for i,g in enumerate(grids):
    disjoint=[j for j,hg in enumerate(grids) if set(g).isdisjoint(hg)]
    assert len(disjoint)==2
    assert set(grids[disjoint[0]]).isdisjoint(grids[disjoint[1]])
    partitions.add(tuple(sorted([i]+disjoint)))
assert len(partitions)==40

# Exhaustive independent6sets, with no random search.
sixes=[t for t in combinations(range(27),6) if all(not linked(i,j) for i,j in combinations(t,2))]
assert len(sixes)==72
sixer_types=Counter((sum(names[i].startswith('E') for i in t),sum(names[i].startswith('Q') for i in t)) for t in sixes)
assert sixer_types==Counter({(6,0):1,(0,6):1,(3,0):20,(0,3):20,(1,1):30})

positive=[sub(e[i],e[j]) for i,j in combinations(range(1,7),2)]
positive += [sub(h,tuple(sum(e[i][k] for i in t) for k in range(7))) for t in combinations(range(1,7),3)]
positive += [sub(scale(2,h),tuple(sum(e[i][k] for i in range(1,7)) for k in range(7)))]
roots=sorted(set(positive+[scale(-1,r) for r in positive]))
assert len(roots)==72 and all(dot(r,r)==-2 for r in roots)
root_index={r:i for i,r in enumerate(roots)}
def reflection(r):
    return tuple(idx[add(v,scale(dot(v,r),r))] for v in vectors)
reflections=[reflection(r) for r in roots]
assert all(all(linked(i,j)==linked(p[i],p[j]) for i,j in combinations(range(27),2)) for p in reflections)
planes=set()
for r,s in combinations(roots,2):
    if dot(r,s)==1:
        plane=tuple(sorted(root_index[x] for x in (r,s,add(r,s),scale(-1,r),scale(-1,s),scale(-1,add(r,s)))))
        assert len(set(plane))==6
        planes.add(plane)
planes=sorted(planes)
assert len(planes)==120
plane_grids=[]
for plane in planes:
    fixed=tuple(v for v in range(27) if all(reflections[r][v]==v for r in plane))
    assert fixed in grid_index
    assert tuple(r for r,p in enumerate(reflections) if all(p[v]==v for v in fixed))==plane
    plane_grids.append(grid_index[fixed])
assert set(plane_grids)==set(range(120))
orthogonal=[[all(dot(roots[r],roots[s])==0 for r in p for s in q) for q in planes] for p in planes]
decompositions=[t for t in combinations(range(120),3) if all(orthogonal[i][j] for i,j in combinations(t,2))]
assert len(decompositions)==40
assert {tuple(sorted(plane_grids[i] for i in t)) for t in decompositions}==partitions

simple=[sub(e[i],e[i+1]) for i in range(1,6)]+[sub(sub(sub(h,e[1]),e[2]),e[3])]
simple_gram=sp.Matrix([[dot(x,y) for y in simple] for x in simple])
assert simple_gram.det()==3
root456=sub(sub(sub(h,e[4]),e[5]),e[6])
coeffs=tuple(sp.Matrix.hstack(*[sp.Matrix(x) for x in simple]).gauss_jordan_solve(sp.Matrix(root456))[0])
assert coeffs==(1,2,3,2,1,1)
a2basis=[sub(e[1],e[2]),sub(e[2],e[3]),sub(e[4],e[5]),sub(e[5],e[6]),simple[-1],root456]
a2gram=sp.Matrix([[dot(x,y) for y in a2basis] for x in a2basis])
assert a2gram.det()==27

# Generate the Weyl permutation group. The analytic upper bound is72*6!,
# since an ordered independent6set determines every other line by incidences.
generators=[reflection(r) for r in simple]
identity=tuple(range(27)); group={identity}; frontier=[identity]
while frontier:
    p=frontier.pop()
    for g in generators:
        q=tuple(g[p[i]] for i in range(27))
        if q not in group:
            group.add(q);frontier.append(q)
assert len(group)==51840
triad_orbit={tuple(sorted(g[i] for i in (0,1,2))) for g in group}
assert triad_orbit==set(independent)
code=Path(__file__).resolve()
report={
 'actor':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV, C8, root',
 'started_at_utc':start,'finished_at_utc':datetime.now(timezone.utc).isoformat(),
 'program_sha256':hashlib.sha256(code.read_bytes()).hexdigest(),
 'scope':'Exact exhaustive finite computation; analytic completeness arguments are separate; not a proof-assistant certificate.',
 'line_names':names,'line_vectors':vectors,'adjacency_bitmasks':adj,
 'partial_section_to_line':[(list(k),names[v]) for k,v in image.items()],
 'graph_parameters':[27,10,1,5],
 'independent_triples':independent,'independent_sixes':sixes,
 'sixer_types':{str(k):v for k,v in sixer_types.items()},
 'grids':grids,'three_grid_partitions':sorted(partitions),
 'roots':roots,'A2_planes':planes,'plane_to_fixed_grid':plane_grids,
 'orthogonal_A2_cubed_decompositions':decompositions,
 'simple_gram':[[int(x) for x in row] for row in simple_gram.tolist()],
 'simple_determinant':int(simple_gram.det()),'A2_cubed_determinant':int(a2gram.det()),
 'A2_cubed_index':3,'r456_simple_coefficients':[int(x) for x in coeffs],
 'weyl_generators':generators,'weyl_order':len(group),'triad_orbit_size':len(triad_orbit),
 'all_assertions_passed':True,
}
code.with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ['started_at_utc','finished_at_utc','program_sha256','graph_parameters','weyl_order','triad_orbit_size','A2_cubed_index','r456_simple_coefficients','all_assertions_passed']}))
