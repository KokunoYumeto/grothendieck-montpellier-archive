"""Test the gluing step in a finite groupoid with nontrivial transport.
The test uses the walking isomorphism cylinder in groupoids.
It is a control on the relative argument, not a universe-sized example.
"""
from itertools import permutations,product
import json
from pathlib import Path
G=list(permutations(range(3)))
def mul(u,v):return tuple(u[i] for i in v)
def commute(a,b):return mul(a,b)==mul(b,a)
def pairs(T):
 # Natural transformations between functors on a pushout fixing the
 # given map on T, with common image T -> BG. T has one object.
 # The component on the object commutes with every image arrow.
 return [(a,a) for a in G if all(commute(a,t) for t in T)]
def classes(P):
 # A natural transformation has source component a and target b.
 # It must satisfy b * Path = NewPath * a.
 equiv={h:{k for k in G if any(mul(b,h)==mul(k,a) for a,b in P)} for h in G}
 assert all(h in equiv[h] and all(equiv[k]==equiv[h] for k in equiv[h]) for h in G)
 return sorted({tuple(sorted(S)) for S in equiv.values()})
one=G[0]
families=dict(relative=[(one,one)],bare=list(product(G,repeat=2)),glued_to_BG=pairs(G),glued_to_point=pairs([one]))
out={k:[len(s) for s in classes(v)] for k,v in families.items()}
assert out['relative']==out['glued_to_BG']==[1]*6
assert out['bare']==[6]
assert sorted(out['glued_to_point'])==[1,2,3]
# The common retraction control for a fixed coproduct inclusion.
B=range(3);U=(3,4)
E=[tuple(h)+U for h in product(U,repeat=len(B))]
assert len(set(E))==8
out['right_absorption']=sum(tuple(h[i] for i in k)==k for h,k in product(E,repeat=2))
out['reversed_law']=sum(tuple(h[i] for i in k)==h for h,k in product(E,repeat=2))
assert (out['right_absorption'],out['reversed_law'])==(64,8)
print(json.dumps(out))
(Path(__file__).resolve().parents[1]/'records/ordinal_extension/tracks.json').write_text(json.dumps(out,indent=2)+'\n')

