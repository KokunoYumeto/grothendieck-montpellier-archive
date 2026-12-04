"""Independent tetrahedral calculation: permutation model A4, not the paper's F4 code.
GPT-6 Astra Pro, 2026-12-04. Standard-library pair enumeration; SymPy Schreier-Sims order.
"""
from itertools import permutations
from collections import Counter
import json
from sympy.combinatorics import Permutation, PermutationGroup
I=tuple(range(4))
def mul(p,q): return tuple(p[q[i]] for i in range(4))
def inv(p): return tuple(p.index(i) for i in range(4))
def even(p): return sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2==0
def closure(gens):
 seen={I};todo=[I]
 while todo:
  a=todo.pop()
  for g in gens:
   b=mul(a,g)
   if b not in seen:seen.add(b);todo.append(b)
 return seen
def order(g):
 a=g;n=1
 while a!=I:a=mul(a,g);n+=1
 return n
H=list(filter(even,permutations(range(4))))
T=[(a,b) for a in H for b in H if len(closure([a,b]))==12]
ix={v:i for i,v in enumerate(T)}
def cby(g,p):return mul(mul(g,p),inv(g))
def orbits(group):
 unseen=set(T);ans=[]
 while unseen:
  a,b=min(unseen);orb={(cby(g,a),cby(g,b)) for g in group};unseen-=orb;ans.append(orb)
 return ans
moves=[lambda a,b:(inv(a),b),lambda a,b:(inv(b),inv(a)),lambda a,b:(b,mul(inv(b),inv(a)))]
perms=[[ix[f(a,b)] for a,b in T] for f in moves]
def induced_order(orb):
 lookup={t:i for i,o in enumerate(orb) for t in o}
 ps=[[lookup[f(*next(iter(o)))] for o in orb] for f in moves]
 return int(PermutationGroup([Permutation(p) for p in ps]).order())
inner=orbits(H);aut=orbits(list(permutations(range(4))))
out={'group_order':len(H),'generating_pairs':len(T),'inner_classes':len(inner),'aut_classes':len(aut),'types':{str(k):v for k,v in sorted(Counter((order(a),order(b),order(mul(a,b))) for a,b in T).items())},'action_orders':[int(PermutationGroup([Permutation(p) for p in perms]).order()),induced_order(inner),induced_order(aut)],'algorithm':'Exhaustive generating-pair and conjugation enumeration; exact SymPy Schreier-Sims permutation-group order; no floating arithmetic'}
assert out['action_orders']==[110592,48,24]
print(json.dumps(out,indent=2))
