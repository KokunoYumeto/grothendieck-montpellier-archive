"""Independent source-exposed reconstruction check for Originals378–380.
Only graph definitions and earlier proved model inputs are used. No matching
root/worker proof, check_reason, code or certificate is read.
"""
from itertools import combinations,permutations,product
from collections import deque,Counter
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json

start=datetime.now(timezone.utc).isoformat()
def square_sets(n,edge):
    return tuple(frozenset(s) for s in combinations(range(n),4)
                 if all(sum(edge(x,y) for y in s if y!=x)==2 for x in s))
rook=lambda x,y:x!=y and (x//3==y//3 or x%3==y%3)
local_squares=square_sets(9,rook)
assert len(local_squares)==9
local_triads=tuple(frozenset(t) for t in combinations(range(9),3)
                   if all(not rook(a,b) for a,b in combinations(t,2)))
assert len(local_triads)==6
centers={}
side_shadows={}
diag_marks={};corner_marks={};side_marks={}
for c in local_squares:
    cc=[o for o in range(9) if o not in c and all(not rook(o,x) for x in c)]
    assert len(cc)==1
    o=cc[0];centers[c]=o
    y=set(range(9))-c-{o}
    sides={frozenset((a,b)) for a,b in combinations(c,2) if rook(a,b)}
    shadows={v:frozenset(x for x in c if rook(v,x)) for v in y}
    assert len(sides)==4 and set(shadows.values())==sides
    assert all(rook(o,v) for v in y)
    assert all(rook(v,w)==(not shadows[v]&shadows[w]) for v,w in combinations(y,2))
    side_shadows[c]=shadows
    diagonals=[frozenset((a,b)) for a,b in combinations(c,2) if not rook(a,b)]
    assert len(diagonals)==2
    for d in diagonals:
        assert d|{o} in local_triads
        diag_marks[c,d]=(d|{o},o)
    for v in c:
        other=[w for w in c if w!=v and not rook(v,w)]
        assert len(other)==1
        corner_marks[c,v]=(o,v,other[0])
    for v,e in shadows.items():
        side_marks[c,e]=(o,v)
assert len(set(centers.values()))==9
assert set(diag_marks.values())=={(t,v) for t in local_triads for v in t}
assert len(diag_marks)==len(set(diag_marks.values()))==18
assert set(corner_marks.values())=={p for t in local_triads for p in permutations(t)}
assert len(corner_marks)==len(set(corner_marks.values()))==36
assert set(side_marks.values())=={(a,b) for a,b in product(range(9),repeat=2) if rook(a,b)}
assert len(side_marks)==len(set(side_marks.values()))==36
anti=tuple(frozenset(s) for s in combinations(range(9),4)
           if all(sum(rook(x,y) for y in s if y!=x)==1 for x in s))
assert len(anti)==9
assert set(anti)=={frozenset(x for x in range(9) if rook(o,x)) for o in range(9)}

local_group=set()
for a,b,swap in product(permutations(range(3)),permutations(range(3)),range(2)):
    local_group.add(tuple(3*a[x%3]+b[x//3] if swap else 3*a[x//3]+b[x%3]
                          for x in range(9)))
assert len(local_group)==72
assert all(rook(i,j)==rook(g[i],g[j]) for g in local_group for i,j in combinations(range(9),2))
c0=frozenset((0,1,3,4));cyc=(0,1,4,3)
def subset_image(g,c):return frozenset(g[v] for v in c)
square_stab=[g for g in local_group if subset_image(g,c0)==c0]
assert len(square_stab)==8
assert len({tuple(g[v] for v in sorted(c0)) for g in square_stab})==8
diag=frozenset((0,4));side=frozenset((0,1))
def orientation(t):return min(t[i:]+t[:i] for i in range(4))
marked=[
 ('unmarked',lambda g:None,1,8),
 ('diagonal',lambda g:subset_image(g,diag),2,4),
 ('vertex',lambda g:g[0],4,2),
 ('oriented_diagonal',lambda g:(g[0],g[4]),4,2),
 ('side',lambda g:subset_image(g,side),4,2),
 ('oriented_side',lambda g:(g[0],g[1]),8,1),
 ('vertex_side_flag',lambda g:(g[0],subset_image(g,side)),8,1),
 ('cyclic_orientation',lambda g:orientation(tuple(g[v] for v in cyc)),2,4),
]
marking_report=[]
for name,action,count,stab in marked:
    orbit={action(g) for g in square_stab};target=action(tuple(range(9)))
    assert len(orbit)==count
    assert sum(action(g)==target for g in square_stab)==stab
    marking_report.append({'marking':name,'per_square':count,'per_grid':9*count,'grid_automorphism_stabilizer':stab})

# Explicit P(C), its rook model, and its dual-complement map.
def Pedge(x,y):
    if x==y:return False
    if x==8 or y==8:return (y if x==8 else x)>=4
    if x<4 and y<4:return (x-y)%4 in (1,3)
    if x>=4 and y>=4:return (x-y)%4==2
    if x>=4:x,y=y,x
    e=y-4
    return x==e or x==(e+1)%4
rook_map=(0,1,4,3,2,7,5,6,8)
assert set(rook_map)==set(range(9))
assert all(Pedge(i,j)==rook(rook_map[i],rook_map[j]) for i,j in combinations(range(9),2))
dual_map=tuple(4+(i+1)%4 for i in range(4))+tuple(range(4))+(8,)
assert all((not Pedge(i,j))==Pedge(dual_map[i],dual_map[j]) for i,j in combinations(range(9),2))
self_complement=tuple(3*((x//3+x%3)%3)+(x//3-x%3)%3 for x in range(9))
assert all(rook(i,j)!=(rook(self_complement[i],self_complement[j])) for i,j in combinations(range(9),2))
# Every point stabilizer has only that point fixed: no natural self-complement map.
assert all([y for y in range(9) if all(g[y]==y for g in local_group if g[x]==x)]==[x] for x in range(9))

# Construct the global27 graph directly from its integral vectors.
def dot(x,y):return x[0]*y[0]-sum(a*b for a,b in zip(x[1:],y[1:]))
e=[tuple([0]+[int(i==j) for j in range(6)]) for i in range(6)]
ell=[tuple([1]+[-int(k in (i,j)) for k in range(6)]) for i,j in combinations(range(6),2)]
q=[tuple([2]+[-int(k!=i) for k in range(6)]) for i in range(6)]
lines=e+ell+q;li={v:i for i,v in enumerate(lines)}
adj=[frozenset(j for j,y in enumerate(lines) if i!=j and dot(x,y)==1) for i,x in enumerate(lines)]
edge=lambda a,b:b in adj[a]
global_squares=square_sets(27,edge)
assert len(global_squares)==1080
triads=[frozenset(t) for t in combinations(range(27),3) if all(not edge(a,b) for a,b in combinations(t,2))]
grids=tuple(sorted({tuple(sorted(t|{x for x in range(27) if x not in t and len(adj[x]&t)==2})) for t in triads}))
assert len(grids)==120
grid_sets=[frozenset(g) for g in grids]
global_anti=tuple(frozenset(s) for s in combinations(range(27),4)
                  if all(sum(edge(x,y) for y in s if y!=x)==1 for x in s))
assert len(global_anti)==270
assert all(sum(c<=g for g in grid_sets)==4 for c in global_anti)
assert all(len(set.intersection(*(set(adj[x]) for x in c)))==1 for c in global_anti)
envelope_index={}
maps_per_grid=Counter()
square_records=[]
for c in global_squares:
    gi=[i for i,g in enumerate(grid_sets) if c<=g]
    assert len(gi)==1
    i=gi[0];envelope_index[c]=i;g=grid_sets[i]
    o=[x for x in g-c if all(not edge(x,v) for v in c)]
    assert len(o)==1
    o=o[0]
    sides=[frozenset((a,b)) for a,b in combinations(c,2) if edge(a,b)]
    third={s:adj[a]&adj[b] for s in sides for a,b in [tuple(s)]}
    assert all(len(t)==1 for t in third.values())
    assert set().union(*third.values())==set(g-c-{o})
    cyclic=[t for t in permutations(c) if all(edge(t[j],t[(j+1)%4]) for j in range(4))]
    assert len(cyclic)==8
    image_maps=[]
    for t in cyclic:
        m=t+tuple(next(iter(third[frozenset((t[j],t[(j+1)%4]))])) for j in range(4))+(o,)
        assert len(set(m))==9 and frozenset(m)==g
        assert all(Pedge(a,b)==edge(m[a],m[b]) for a,b in combinations(range(9),2))
        image_maps.append(m);maps_per_grid[i]+=1
    square_records.append({'vertices':sorted(c),'unique_grid_index':i,'center':o,
                           'side_completion_vertices':[[sorted(s),next(iter(third[s]))] for s in sides],
                           'eight_extension_maps':image_maps})
assert set(maps_per_grid.values())=={72} and sum(maps_per_grid.values())==8640

roots=[tuple(a-b for a,b in zip(e[i],e[i+1])) for i in range(5)]+[(1,-1,-1,-1,0,0,0)]
generators=[tuple(li[tuple(a+dot(x,r)*b for a,b in zip(x,r))] for x in lines) for r in roots]
identity=tuple(range(27));W={identity};todo=deque([identity])
while todo:
    a=todo.popleft()
    for b in generators:
        c=tuple(b[a[i]] for i in range(27))
        if c not in W:W.add(c);todo.append(c)
assert len(W)==51840
gc=global_squares[0]
assert {subset_image(g,gc) for g in W}==set(global_squares)
gcstab=[g for g in W if subset_image(g,gc)==gc]
assert len(gcstab)==48
assert len({tuple(g[i] for i in sorted(gc)) for g in gcstab})==8
assert sum(all(g[i]==i for i in gc) for g in gcstab)==6
finish=datetime.now(timezone.utc).isoformat()
report={'start_utc':start,'finish_utc':finish,'all_assertions_passed':True,
        'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'source_exposure':'Source82–87 images were viewed before derivation; no matching supplied/root proof or code was read.',
        'local_squares':[sorted(c) for c in local_squares],
        'local_centers':[{'square':sorted(c),'center':centers[c]} for c in local_squares],
        'marking_counts':marking_report,'local_automorphism_order':72,
        'P_to_rook_map':rook_map,'dual_complement_map':dual_map,
        'rook_self_complement_map':self_complement,
        'global_W_order':len(W),'global_squares':len(global_squares),
        'global_square_stabilizer':len(gcstab),'global_pointwise_square_kernel':6,
        'global_grids':[list(g) for g in grids],
        'global_anti_squares':len(global_anti),'grids_per_global_anti_square':4,
        'global_square_records':square_records,
        'all_grid_extension_maps':8640,
        'general_scope':'Finite checks address the9-grid and27-graph. The arbitrary-target extension theorem requires explicit triangle axioms in the analytic proof. The source84 general envelope question is not resolved by these checks.'}
Path(__file__).with_name('strict_certificate.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ['start_utc','finish_utc','all_assertions_passed','program_sha256','local_automorphism_order','global_W_order','global_squares','global_square_stabilizer','global_pointwise_square_kernel','all_grid_extension_maps']},indent=2))
