"""Finite controls for the weighted cover argument. No topology inferred from enumeration."""
import itertools as it
from collections import Counter
def subsets(A):
 for i in range(len(A)+1):
  yield from it.combinations(A,i)
C=Counter()
for n in range(1,6):
 P=tuple(range(n))
 pp=tuple(it.combinations(P,2))
 for rel in subsets(pp):
  R=set(rel)
  if any((a,d) not in R for a,b in R for c,d in R if b==c):continue
  C['ordered_posets']+=1
  chains=[s for s in subsets(P) if all(z in R for z in it.combinations(s,2))]
  for w in it.product((1,2),repeat=n):
   C['weightings']+=1
   W=max(sum(w[i] for i in s) for s in chains)
   ends={};blocks={}
   for i in P:
    p=max([0]+[ends[a] for a,b in R if b==i])
    ends[i]=p+w[i];blocks[i]=set(range(p,ends[i]))
   assert W==max(ends.values())
   assert all(blocks[a].isdisjoint(blocks[b]) for a,b in R)
   terms=[s for s in subsets(P) if all(blocks[a].isdisjoint(blocks[b]) for a,b in it.combinations(s,2))]
   for i in P:
    # Formal coefficient sum after restriction: incomparable replacements
    # vanish. At i the replacement expands back to the same ordered word.
    kept=Counter()
    for s in terms:
     if all(a==i or (a,i) in R or (i,a) in R for a in s):
      kept[tuple(a for a in s if a!=i)]+=(-1)**len(s)
      C['surviving_terms']+=1
    assert all(j==0 for j in kept.values())
    C['open_restrictions']+=1
print(dict(C))
# Negative control: 1-cocycle on the oriented triangle without its face.
# Both proper paths in this cover have a primitive. The sum around the
# loop is 1, so a shared position would give a false vanishing assertion.
edges=[(0,1),(1,2),(2,0)];z=(0,0,1)
def primitive(sub):
 return next((f for f in it.product(range(2),repeat=3) if all((f[edges[i][1]]-f[edges[i][0]])%2==z[i] for i in sub)),None)
assert primitive([0,1]) is not None and primitive([1,2]) is not None
assert primitive([0,1,2]) is None
print('Triangle control: primitives on two paths; none globally. The corresponding open thickenings intersect.')

