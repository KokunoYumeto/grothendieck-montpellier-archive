"""Finite certificates for two explicit tests of cote-80 claims.

This verifies constructed incidence data; it does not summarize source pages.
The associated proofs and precise source scope are in READING/80.md.
"""
from itertools import combinations
from collections import Counter
from math import gcd
from functools import reduce
from pathlib import Path
import json

def dot(u,v):return sum(a*b for a,b in zip(u,v))
def cross(u,v):return (u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
def norm(v):
 d=reduce(gcd,(abs(x) for x in v));assert d
 v=tuple(x//d for x in v)
 return tuple(-x for x in v) if next(x for x in v if x)!=abs(next(x for x in v if x)) else v
def sign(x):return (x>0)-(x<0)

vectors={i:tuple((i>>k)&1 for k in range(3)) for i in range(1,8)}
lines={i:frozenset(j for j in vectors if dot(vectors[i],vectors[j])%2==0) for i in vectors}
assert all(len(L)==3 for L in lines.values())
assert all(len(lines[i]&lines[j])==1 for i,j in combinations(lines,2))
assert not set.intersection(*(set(L) for L in lines.values()))
point_degrees={p:sum(p in L for L in lines.values()) for p in vectors}
assert set(point_degrees.values())=={3}
cover_counts={f'{p},{q}':sum(p in L or q in L for L in lines.values()) for p,q in combinations(vectors,2)}
assert set(cover_counts.values())=={5}
simple_five=[]
for ids in combinations(lines,5):
 pair_vertices=[next(iter(lines[i]&lines[j])) for i,j in combinations(ids,2)]
 if len(set(pair_vertices))==10:simple_five.append(ids)
assert not simple_five
edges=[(i,tuple(sorted(pair))) for i,L in lines.items() for pair in combinations(sorted(L),2)]
assert len(edges)==21
assert len({pair for i,pair in edges})==21

forms=[(0,1,-1),(0,1,0),(0,1,1),(1,0,0),(1,0,-1)]
vertices=sorted({norm(cross(a,b)) for a,b in combinations(forms,2)})
degrees={str(v):sum(dot(a,v)==0 for a in forms) for v in vertices}
line_vertex_counts=[sum(dot(a,v)==0 for v in vertices) for a in forms]
assert line_vertex_counts==[3,3,3,4,4]
assert Counter(degrees.values())=={2:7,3:1}
P=(1,0,0);Q=(0,1,0)
assert P in vertices and Q in vertices
assert all(not(dot(a,P)==0 and dot(a,Q)==0) for a in forms)
alpha=(1,1,1,1,1);beta=(1,1,1,-1,-1)
assert tuple(sign(dot(a,(2,2,1))) for a in forms)==alpha
assert tuple(sign(dot(a,(-1,2,1))) for a in forms)==beta
assert norm(cross(forms[3],forms[4]))==Q
assert norm(cross(forms[0],forms[1]))==P
assert all(dot(a,P)==0 for a in forms[:3])
assert all(dot(a,Q)==0 for a in forms[3:])
assert all(dot(a,P)>=0 for a in forms)
assert all(dot(a,Q)>=0 for a in forms)
assert all(b*dot(a,Q)>=0 for a,b in zip(forms,beta))
assert all(-b*dot(a,P)>=0 for a,b in zip(forms,beta))

result={
 'fano':{'lines':{str(i):sorted(L) for i,L in lines.items()},'point_degrees':point_degrees,
          'distinct_edges':len(edges),'two_point_cover_counts':sorted(set(cover_counts.values())),
          'five_line_subsets_checked':len(list(combinations(lines,5))),'simple_five_line_subsets':simple_five,
          'source_scope':'scan041 abstract one-dimensional definition; no compatibility or surface realization assumed'},
 'two_pencils':{'forms':forms,'vertices':vertices,'point_multiplicities':dict(Counter(degrees.values())),
                'vertices_on_each_line':line_vertex_counts,'edges':sum(degrees.values()),
                'faces_by_projective_euler':1-len(vertices)+sum(degrees.values()),
                'chamber_signs':[alpha,beta], 'chamber_witnesses':[(2,2,1),(-1,2,1)],
                'closure_intersection_projective_vertices':[P,Q],
                'join_line_z_equals_zero_present':False,
                'source_scope':'scan023 II_3,2; scan027 criterion interpreted as not itself II4, with bigonal meaning two vertices on a pseudoline'}
}
out=Path('/workspace/scratch/ee2aa507d31a/deliverables/logs/80_counterexamples.json')
out.write_text(json.dumps(result,indent=2)+'\n')
print('Fano: 7 triangular lines; all 21 pairs meet once; all 21 five-line subsets fail simplicity; every two vertices cover exactly 5 lines.')
print('Two pencils: 5 lines; line vertex counts 3,3,3,4,4; V=8,E=17,F=10; two closed faces intersect exactly at P,Q and no edge.')
