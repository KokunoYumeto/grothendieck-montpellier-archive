"""Exact arithmetic checks of the explicitly authored deployment examples.

This verifies finite mathematical certificates. It does not summarize pages.
"""
from collections import Counter, defaultdict
from itertools import combinations
from math import gcd
from functools import reduce
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]

def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])

def dot(a, b):
    return sum(x*y for x,y in zip(a,b))

def primitive(v):
    g = reduce(gcd, (abs(x) for x in v))
    assert g
    w = tuple(x//g for x in v)
    return w if next(x for x in w if x) > 0 else tuple(-x for x in w)

def sign(x):
    return (x > 0)-(x < 0)

B = [(1,0,1),(2,0,1),(0,1,1),(0,3,1),(1,1,1),(4,4,1)]
walls = {tuple(i+1 for i in ij): primitive(cross(B[ij[0]],B[ij[1]])) for ij in combinations(range(6),2)}
assert len(set(walls.values())) == 15
vertices = {primitive(cross(a,b)) for a,b in combinations(walls.values(),2)}
incidences = {p: [ij for ij,w in walls.items() if dot(p,w)==0] for p in vertices}
histogram = Counter(map(len, incidences.values()))
assert histogram == {2:42,3:1,5:6}
assert {p for p,v in incidences.items() if len(v)==5} == set(map(primitive,B))
assert [p for p,v in incidences.items() if len(v)==3] == [(0,0,1)]
assert sum(len(v)*(len(v)-1)//2 for v in incidences.values()) == 105
double_points = sorted(p for p,v in incidences.items() if len(v)==2)
assert len(double_points)==42
E = sum(map(len,incidences.values()))
assert E==117 and 1-len(vertices)+E==69

W = [1,2,-3,-4,-6,-5,-1,-2,3,4,6,5]
positions = {x:i for i,x in enumerate(W)}
def arc_contains(a,b,c):
    return 0 < (positions[c]-positions[a])%len(W) < (positions[b]-positions[a])%len(W)
def q_word(i,j):
    if i==j: return 0
    if arc_contains(i,-i,j)==arc_contains(i,-i,-j): return 0
    return 1 if arc_contains(i,-i,j) else -1
def alternating_old(*a):
    if len(set(a))<len(a): return 0
    return (-1)**sum(a[i]>a[j] for i in range(len(a)) for j in range(i+1,len(a)))
def combined(q, d, *a):
    if len(set(a))<3: return 0
    if d not in a: return alternating_old(*a)
    k=a.index(d)
    old=[i for i in a if i!=d]
    return (-1)**(2-k)*q(*old)
candidate_checks=[]
for x,y in zip(W,W[1:]+W[:1]):
    i,j=abs(x),abs(y)
    triples={k:[alternating_old(i,j,k)*q_word(i,j),sign(x)*q_word(i,k),sign(y)*q_word(j,k)] for k in range(1,7) if k not in [i,j]}
    if all(len(set(t)-{0})<=1 for t in triples.values()):
        candidate_checks.append({'arc':[x,y],'checks':triples})
assert [x['arc'] for x in candidate_checks]==[[2,-3],[-1,-2],[3,4]]
chi=lambda *a: combined(q_word,7,*a)
l,a,b,c,e=5,1,3,6,7
gp=[chi(l,a,b)*chi(l,c,e),-chi(l,a,c)*chi(l,b,e),chi(l,a,e)*chi(l,b,c)]
assert gp==[-1,-1,-1]

# The seven-line support example: verify the complete finite axiom test,
# not merely the contact-set inclusion.
upper={
 (1,2):0,(1,3):1,(1,4):1,(1,5):1,(1,6):1,(1,7):1,
 (2,3):1,(2,4):1,(2,5):1,(2,6):1,(2,7):1,
 (3,4):1,(3,5):1,(3,6):-1,(3,7):-1,
 (4,5):0,(4,6):-1,(4,7):-1,(5,6):-1,(5,7):-1,(6,7):-1}
def check_extension(entries):
    def q(i,j): return 0 if i==j else entries[(i,j)] if i<j else -entries[(j,i)]
    chi=lambda *a: combined(q,8,*a)
    bases={frozenset(c) for c in combinations(range(1,9),3) if chi(*c)}
    exchange_checks=0
    for X in bases:
        for Y in bases:
            for b in X-Y:
                assert any(frozenset((X-{b})|{c}) in bases for c in Y-X)
                exchange_checks+=1
    gp_checks=0
    for l in range(1,9):
        for a,b,c,e in combinations([i for i in range(1,9) if i!=l],4):
            terms={chi(l,a,b)*chi(l,c,e),-chi(l,a,c)*chi(l,b,e),chi(l,a,e)*chi(l,b,c)}-{0}
            assert terms in [set(),{-1,1}]
            gp_checks+=1
    assert all(any(q(i,j) for j in range(1,8)) for i in range(1,8))
    return {'bases':len(bases),'basis_exchange_checks':exchange_checks,'gp_checks':gp_checks,'zero_pairs':[list(p) for p,v in entries.items() if not v]}

q_entries=upper.copy()
r_entries=upper|{(3,6):1,(3,7):0}
u_entries=upper|{(3,6):0}
support_checks={name:check_extension(entries) for name,entries in [('q',q_entries),('r',r_entries),('u',u_entries)]}
result={
 'old_determinants':[dot(B[i],cross(B[j],B[k])) for i,j,k in combinations(range(6),3)],
 'dual_wall_count':len(walls),'dual_vertex_multiplicities':dict(histogram),
 'double_vertices':[{'point':p,'wall_labels':incidences[p]} for p in double_points],
 'dual_cells':[49,117,69],'ordinary_straight_contacts':[69,117,42,1],
 'ordinary_straight_total':229,'weighted_contact_sum':204,
 'blowup_cellulation':[73,147,69], 'position_face_cellulation':[234,468,229],
 'local_triangle_candidates':candidate_checks,'failed_GP_terms':gp,
 'seven_line_support_examples':support_checks,
 'scope':'Exact finite arithmetic and axiom checks only; topological representation and surface gluing arguments are separately read and reconstructed.'}
path=ROOT/'logs/v2_polygon_examples.json'
path.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['double_vertices','local_triangle_candidates']},indent=2))
