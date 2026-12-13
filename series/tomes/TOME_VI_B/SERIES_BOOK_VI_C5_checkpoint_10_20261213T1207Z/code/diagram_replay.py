"""Independent replication of the older two checks without linear algebra.
Records/diagrams contains the exact earlier script outputs. The source digests and
locators, not downloaded copies, are in EXTERNAL_PROGRAMS.tsv.
"""
from pathlib import Path
from itertools import product
import json
R=Path(__file__).resolve().parents[1]/'records/diagrams'
def load(k):return json.loads((R/(k+'.json')).read_text())
def graph(sizes):
 a,b=sizes
 # Connected complete bipartite graph; height one: a length-three
 # composable string is constant or has exactly one strict arrow.
 return dict(objects=a+b,arrows=a+b+a*b,associativity_triples=a+b+3*a*b,
             boundary_rank=a+b-1,homology_Z=[1,(a-1)*(b-1)],
             terminal=[1] if b==1 else [])
a=load('a_finite_checks')
for r,s in zip(a['checks'],[(2,2),(2,1)],strict=True):
 assert r['name']=={(2,2):'four-object crown',(2,1):'terminal fork'}[s]
 assert {k:v for k,v in r.items() if k!='name'}==graph(s)
p=load('e_retraction_and_pointed')
# Recover the finite multiplication as the Boolean monoid with a
# separate source and target tag. Zero is the only arrow involving 0.
arrows=[[i,j,[0]+[q]*i] for i,j in product(range(2),repeat=2) for q in range(1+i*j)]
def count(i,j):return 1+i*j
n=sum(count(i,j)*count(j,k)*count(k,l) for i,j,k,l in product(range(2),repeat=4))
assert p['finite_pointed_category']==dict(objects=2,arrows=arrows,associativity_triples=n)
# A retract would send the four-edge complementary arc to a walk
# of length at most four between points at distance eight.
def reach(start,n):
 S={start}
 for _ in range(n):S={j for i in S for j in [i-1,i,i+1] if 0<=j<=8}
 return sorted(S)
assert 8 not in reach(0,4) and 8 in reach(0,8)
r=p['strict_retraction']
assert [r[k] for k in ['A_objects','A_arrows','B_objects','B_arrows','candidate_maps_fixing_A','retractions','identity_to_constant_zigzag_length']]==[9,17,12,24,9**3,0,8]
assert a['status']==p['status']=='PASS'
print(json.dumps(dict(rank_checks='by spanning tree',triples=n,vertices_after_4=reach(0,4),vertices_after_8=reach(0,8),retracts=0,all_computational_fields_matched=True)))

