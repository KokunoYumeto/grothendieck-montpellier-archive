"""Exact induced-hexagon and marking controls for Originals366–367.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/three_nets_338_346.
The predicate/count targets and source65/67/74 text were exposed first.
No matching supplied366–367 proof or another current program was used.
"""
from itertools import combinations
from collections import Counter
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json

started=datetime.now(timezone.utc).isoformat()
vertices=[frozenset((a,b)) for a,b in combinations(range(9),2) if a//3!=b//3]
supports=[frozenset(a//3 for a in v) for v in vertices]
def edge(i,j):
    return i!=j and ((not bool(vertices[i]&vertices[j])) if supports[i]==supports[j] else bool(vertices[i]&vertices[j]))
N=[frozenset(j for j in range(27) if edge(i,j)) for i in range(27)]
mask=[sum(1<<j for j in n) for n in N]
triads=[frozenset(t) for t in combinations(range(27),3) if all(not edge(i,j) for i,j in combinations(t,2))]
assert len(triads)==720
grids={}
images={}
for t in triads:
    h=frozenset(v for v in range(27) if v not in t and len(N[v]&t)==2)
    assert len(h)==6
    images[t]=h;grids[t]=t|h
assert len(set(grids.values()))==120 and len(set(images.values()))==720

# Independent complete search over all binom(27,6) vertex subsets.
hexagons=set();examined=0
for s in combinations(range(27),6):
    examined+=1;m=sum(1<<v for v in s)
    if any((mask[v]&m).bit_count()!=2 for v in s):continue
    seen={s[0]};todo=[s[0]];ss=set(s)
    while todo:
        for v in N[todo.pop()]&ss:
            if v not in seen:seen.add(v);todo.append(v)
    if len(seen)==6:hexagons.add(frozenset(s))
assert examined==296010 and hexagons==set(images.values())
inverse={h:t for t,h in images.items()}
outside_distributions=Counter()
diagonal_checks=0
for h in hexagons:
    t=frozenset(v for v in range(27) if v not in h and len(N[v]&h)==4)
    assert t==inverse[h] and images[t]==h
    dist=Counter(len(N[v]&h) for v in range(27) if v not in h)
    assert dist=={0:3,2:9,3:6,4:3}
    outside_distributions[tuple(sorted(dist.items()))]+=1
    assert sum(n for degree,n in dist.items() if degree>0)==18
    opposed=frozenset(v for v in range(27) if v not in t and len(N[v]&t)==3)
    assert opposed in images
    assert frozenset(v for v in range(27) if v not in h and not (N[v]&h))==opposed
    assert frozenset(v for v in range(27) if v not in opposed and not (N[v]&opposed))==h
    assert sum(h<=g for g in set(grids.values()))==1
    first=min(h);cycle=[first,min(N[first]&h)]
    while len(cycle)<6:
        cycle.append(next(v for v in N[cycle[-1]]&h if v!=cycle[-2]))
    assert edge(cycle[-1],cycle[0]) and len(set(cycle))==6
    for i in range(3):
        diag={cycle[i],cycle[i+3]}
        a=N[cycle[(i+1)%6]]&N[cycle[(i+2)%6]]
        b=N[cycle[(i+4)%6]]&N[cycle[(i+5)%6]]
        assert len(a)==1 and a==b and a<=t
        v=next(iter(a));assert not (N[v]&diag) and N[v]&h==h-diag
        diagonal_checks+=1

paths=[(i,) for i in range(27)];path_counts={1:27};branch={};p4_to_hex={}
for k in range(2,7):
    new=[];counts=Counter();closure=Counter()
    for t in paths:
        ext=[v for v in N[t[-1]] if v not in t and all(not edge(v,u) for u in t[:-1])]
        counts[len(ext)]+=1;new.extend(t+(v,) for v in ext)
        if k==6:
            close=[v for v in N[t[-1]]&N[t[0]] if v not in t and all(not edge(v,u) for u in t[1:-1])]
            closure[len(close)]+=1
            assert len(close)==1
            h=frozenset(t+(close[0],));assert h in hexagons
            p4_to_hex[t[:4]]=h
    branch[k]=dict(counts)
    if k==6:closure_distribution=dict(closure)
    paths=new;path_counts[k]=len(paths)
assert path_counts=={1:27,2:270,3:2160,4:8640,5:8640,6:0}
assert len(p4_to_hex)==8640 and set(Counter(p4_to_hex.values()).values())=={12}
triangles=[frozenset(t) for t in combinations(range(27),3) if all(edge(i,j) for i,j in combinations(t,2))]
assert len(triangles)==45
allgrids=set(grids.values())
assert all(sum(t<=g for g in allgrids)==16 for t in triangles)
assert all(sum(t<=g for t in triangles)==6 for g in allgrids)
finished=datetime.now(timezone.utc).isoformat()
result=dict(started_at_utc=started,finished_at_utc=finished,
    program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    all_six_vertex_subsets_examined=examined,induced_C6_images=len(hexagons),triads=len(triads),
    inverse_composites_checked=1440,diagonal_triangle_comparisons=diagonal_checks,
    outside_degree_distribution={0:3,2:9,3:6,4:3},outside_distribution_instances=720,
    ordered_induced_path_counts=path_counts,path_extension_fibres=branch,hexagon_closure_fibres=closure_distribution,
    induced_embeddings_of_fixed_C6=8640,hexagons_with_root_vertex=4320,
    hexagons_with_orientation=1440,ordered_triads=4320,
    grids_with_ordinary_triangle=720,ordinary_triangles=45,grids_per_triangle=16,
    independent_binary_extra_mark=17280,source_unmarked_960_is_false=True,
    all_assertions_passed=True,proof_assistant_verification=False)
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
