"""Maps of equivalence relations to the walking isomorphism.
For each strict fibre product, arrows are unique when they exist.
"""
from itertools import product
def covers(test):
 # equivalence classes must each meet vertex zero
 return all(0 in [c for j,c in test if i==j] for i,b in test)
def lifts(test):
 return all(any(i==j and c==t for j,c in test) for i,b in test for t in (0,1))
good=bad=0
for n in range(5):
 for bits in product(range(2),repeat=n):
  for classes in product(range(n),repeat=n):
   test=list(zip(classes,bits))
   both=covers(test) and covers([(i,1-b) for i,b in test])
   assert lifts(test)==both
   if both:good+=1
   else:bad+=1
assert covers([(0,0)]) and not lifts([(0,0)])
assert not covers([(0,1)]) and lifts([(0,0),(0,1)])
print('Both choices of inclusion of an endpoint. Lifting',good,'failing',bad)
