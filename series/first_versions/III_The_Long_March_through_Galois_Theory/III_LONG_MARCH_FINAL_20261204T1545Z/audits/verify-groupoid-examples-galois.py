from fractions import Fraction
from itertools import product
from sympy import bernoulli
from sympy.ntheory.factor_ import multiplicity
for w,expected in [(32,1),(284,2)]:
 x=bernoulli(w)/w
 v=multiplicity(37,int(x.p))-multiplicity(37,int(x.q))
 assert v==expected
 print('Bernoulli',w,v)
assert len([(x,y) for x,y in product(range(5),repeat=2) if not (y*y-x**3-3*x-2)%5])+1==5
for j in (1,2,3):assert all(sum(t)%20 for t in product((1,3,7,9),repeat=j))
P=[(x,y,1) for x,y in product(range(11),repeat=2)]+[(x,1,0) for x in range(11)]+[(1,0,0)]
points=[p for p in P if not sum(x**5 for x in p)%11]
assert len(points)==15 and all(x*y*z==0 for x,y,z in points)
print('F5 elliptic order 5; modulo-20 Frobenius sums verified; F11 quintic boundary count 15')
