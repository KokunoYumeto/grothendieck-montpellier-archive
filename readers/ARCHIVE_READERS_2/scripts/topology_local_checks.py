"""Finite counterexample checks actually performed during the translation review."""
from itertools import combinations
from pathlib import Path
import json
L=frozenset({0,1})
def powerset(s):
 return [frozenset(c) for n in range(len(s)+1) for c in combinations(s,n)]
def support(f):return frozenset().union(*f)
def admissible(f):
 for x in support(f):
  containing=[a for a in f if x in a]
  if not any(all(a<=b for b in containing) for a in containing):return False
 for a in f:
  boundary=frozenset().union(*(b for b in f if b<a))
  if not a-boundary:return False
 return True
def leq(f,g):return f<=g and all(b in f for a in f for b in g if b<=a)
figures=[f for f in powerset(powerset(L)) if admissible(f)]
M=[f for f in figures if f and any(all(b<=a for b in f) for a in f)]
comps=[];unseen=set(M)
while unseen:
 todo=[unseen.pop()];c=[]
 while todo:
  f=todo.pop();c.append(f)
  for g in list(unseen):
   if leq(f,g) or leq(g,f):unseen.remove(g);todo.append(g)
 comps.append(c)
assert len(figures)==7 and len(M)==5 and len(comps)==3
assert [frozenset({L})] in comps
# scan033:17: F' refines F but the open stratum of a common member shrinks.
F=frozenset({L});Fp=frozenset({frozenset({0}),L})
def interior(a,f):return a-frozenset().union(*(b for b in f if b<a))
assert admissible(F) and admissible(Fp)
assert interior(L,F)==L and interior(L,Fp)==frozenset({1})
# scan049:46: coarsest extension with S={0,1}, T={0}; tau has closed sets empty,T,S.
T=frozenset({0});U=L-T;closed=[frozenset(),T,L]
def closure(a):return frozenset.intersection(*(b for b in closed if a<=b))
A=U
assert closure(A)==L
rhs=closure(A&U)&closure(A&T)
assert rhs==frozenset() and rhs!=closure(A)
result={'156-5_scan014:13':{'figures':len(figures),'multistrata':len(M),'components':len(comps),'isolated_multistratum':'{L}','components_explicit':repr(comps)},'156-5_scan033:17':{'open_stratum_F':repr(interior(L,F)),'open_stratum_Fprime':repr(interior(L,Fp))},'156-5_scan049:46':{'closure_A':repr(closure(A)),'intersection_rhs':repr(rhs)}}
Path('/workspace/scratch/11746215f628/final_work/reports/topology_LOCAL_CHECKS.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
