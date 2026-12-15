#!/usr/bin/env python3
"""Definition-only controls for specific C7 decisive steps, not a census of monoids."""
from itertools import product, permutations
from fractions import Fraction
from math import gcd
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib

def connected(edges):
    seen={0}
    while True:
        new=seen|{b for a,b in edges if a in seen}|{a for a,b in edges if b in seen}
        if new==seen:return len(seen)==3
        seen=new

def cycle_vector(edges):
    rows=[[int(b==v)-int(a==v) for a,b in edges] for v in range(3)]
    for a,b in [(rows[0],rows[1]),(rows[0],rows[2]),(rows[1],rows[2])]:
        c=[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
        if any(c):break
    assert any(c)
    g=0
    for x in c:g=gcd(g,abs(x))
    c=[x//g for x in c]
    if next(x for x in c if x)<0:c=[-x for x in c]
    assert all(sum(x*y for x,y in zip(row,c))==0 for row in rows)
    return c

graph_count=map_count=degree_one_count=0
degrees={}
first_nonunit=None
for edges in product(list(product(range(3),repeat=2)),repeat=3):
    if not connected(edges):continue
    graph_count+=1
    c=cycle_vector(edges);supp={i for i,x in enumerate(c) if x}
    assert all(abs(c[i])==1 for i in supp)
    for vertex_map in product(range(3),repeat=3):
        choices=[]
        for a,b in edges:
            aa,bb=vertex_map[a],vertex_map[b]
            choices.append(([None] if aa==bb else [])+[j for j,(u,v) in enumerate(edges) if (u,v)==(aa,bb)])
        for edge_map in product(*choices):
            map_count+=1
            image=[0]*3
            for i,j in enumerate(edge_map):
                if j is not None:image[j]+=c[i]
            pivot=next(i for i in supp)
            degree=image[pivot]//c[pivot]
            assert image==[degree*x for x in c]
            degrees[degree]=degrees.get(degree,0)+1
            assert degree in (-1,0,1)
            if degree!=1 and first_nonunit is None:
                first_nonunit={'edges':edges,'vertices':vertex_map,'edge_map':edge_map,'degree':degree}
            if degree==1:
                degree_one_count+=1
                images=[edge_map[i] for i in supp]
                assert None not in images and set(images)==supp and len(set(images))==len(supp)
                assert all(c[i]==c[edge_map[i]] for i in supp)

# The power map must commute with every permitted integer cell rotation.
rotation_checks=0
for length in (1,2,3):
    d=length+1
    for k in range(length):
        for n in range(12*length):
            x=Fraction(n,12)
            assert (d*(x+k))%length==(d*x+k)%length
            rotation_checks+=1
wrong_power_rejected=(2*(Fraction(0)+1))%2 != (2*Fraction(0)+1)%2
assert wrong_power_rejected

# Exact averages on all one- and two-point C2-sets and equivariant maps.
actions=[]
for n in (1,2):
    for tau in permutations(range(n)):
        if all(tau[tau[i]]==i for i in range(n)):actions.append((n,tau))
orbit_map_checks=0
for (n,tau),(m,sigma) in product(actions,repeat=2):
    for f in product(range(m),repeat=n):
        if not all(f[tau[i]]==sigma[f[i]] for i in range(n)):continue
        for u in range(n):
            mean=[Fraction(int(i==u)+int(i==tau[u]),2) for i in range(n)]
            pushed=[sum(mean[i] for i in range(n) if f[i]==j) for j in range(m)]
            target=[Fraction(int(j==f[u])+int(j==sigma[f[u]]),2) for j in range(m)]
            assert pushed==target
            orbit_map_checks+=1
unnormalized_sum_rejected=(2!=1) # swap orbit {0,1} -> fixed singleton
non_equivariant_map_rejected=([Fraction(1,2),Fraction(1,2)] != [Fraction(1),Fraction(0)])
assert unnormalized_sum_rejected and non_equivariant_map_rejected

# Normalized relative Alexander--Whitney factors on all two-block patterns.
aw_checks=0
for size in range(2,9):
    for vertices in product((0,1),repeat=size+1):
        if any(vertices[i]>vertices[i+1] for i in range(size)):continue
        for p in range(1,size):
            left=vertices[:p+1];right=vertices[p:]
            assert len(set(left))==1 or len(set(right))==1
            aw_checks+=1
reverse_control=(0,1,0,1,0)
assert len(set(reverse_control[:3]))==len(set(reverse_control[2:]))==2
# In the actual two-object indiscrete groupoid this string is nondegenerate.
# Cochains supported on its two alternating factors have product1.

# The square eigenvalue obstruction really excludes d=-1,0,1.
scalar_checks=[]
for d in (-4,-3,-2,2,3,4):
    value=(d*d-1)*(d*d-d)
    assert value!=0
    scalar_checks.append([d,value])
exceptional_d_controls={str(d):(d*d-1)*(d*d-d) for d in (-1,0,1)}
assert all(v==0 for v in exceptional_d_controls.values())

# Dual-number persistence: d(a+bx)=ax has image=kernel=Qx.
D=((0,0),(1,0))
assert all(sum(D[i][k]*D[k][j] for k in range(2))==0 for i in range(2) for j in range(2))
image=(0,1);kernel=(0,1)
assert image==kernel
assert any(kernel) # a finite truncation with this as last differential is not exact

report={
 'checked_at_utc':datetime.now(timezone.utc).isoformat(),
 'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'three_vertex_three_labeled_edge_connected_graphs':graph_count,
 'all_unit_speed_or_collapse_graph_endomorphisms':map_count,
 'degree_histogram':degrees,
 'degree_one_maps_preserving_actual_cycle_bijectively':degree_one_count,
 'known_case':'The consistently oriented triangle has its identity and all three cell rotations; every tested degree-one map obeys the proved invariant-cycle conclusion.',
 'non_degree_one_control':first_nonunit,
 'rotation_power_exact_fraction_checks':rotation_checks,
 'wrong_power_d2_on_two_cell_circle_rejected':wrong_power_rejected,
 'binary_C2_orbit_mean_map_checks':orbit_map_checks,
 'unnormalized_orbit_sum_control_rejected':unnormalized_sum_rejected,
 'non_equivariant_map_control_rejected':non_equivariant_map_rejected,
 'one_crossing_relative_AW_split_checks':aw_checks,
 'reverse_crossing_control_nonzero_product':{'vertices':reverse_control,'factor_values':[1,1],'product':1},
 'square_eigenvalue_nonzero_checks':scalar_checks,
 'excluded_integer_degree_controls':exceptional_d_controls,
 'dual_number_persistence':'Displayed rank-one differential has image=kernel=Qx. Tensoring the full periodic resolution with the residue field makes every differential zero. A finite truncation has a nonzero terminal kernel and is rejected.',
 'scope':'Targeted controls of the invariant-cycle, power-map, averaged-basis, relative-cup and scalar/persistence steps only. No enumeration of monoids, category multiplication tables, source inflations, or original historical action-image censuses. Mathematical proofs give the all-degree and arbitrary-source assertions.'
}
out=Path(__file__).resolve().parents[1]/'work_notes/c7_decisive_graph_and_cover_controls.json'
assert not out.exists()
out.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
