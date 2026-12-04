"""Independent finite checks for the arithmetic, apposition and dessin examples."""
from collections import Counter
from itertools import combinations, permutations
from math import factorial
from fractions import Fraction

# Quotient (F_2)^5/<(1,1,1,1,1)>: pick the representative with zero bit 4.
def reduce5(x):
    return x ^ 31 if x & 16 else x
e=[reduce5(1<<j) for j in range(5)]
def perm(x,fn):
    y=0
    for j in range(5):
        if x & (1<<j):y^=e[fn(j)%5]
    return y
def apply(H,fn):
    return tuple(sorted(perm(x,fn) for x in H))
def orbit(H):
    return min(apply(H,lambda i:i+b) for b in range(5))
planes={tuple(sorted((x,y,x^y))) for x,y in combinations(range(1,16),2)}
orbits={orbit(H) for H in planes}
assert len(planes)==35 and len(orbits)==7
genera=sorted(2-sum(j in H for j in e) for H in orbits)
assert genera==[0,0,1,1,1,2,2]
m2={H:orbit(apply(H,lambda i:2*i)) for H in orbits}
assert sum(h==m2[h] for h in m2)==1
assert all(m2[m2[h]]==h for h in m2)
assert all(orbit(apply(h,lambda i:-i))==h for h in m2)
# For n=4,6 count fixed-point-free simultaneous reversing affine maps directly.
for n,phi,answer,classes in [(4,2,8,18),(6,2,192,7200)]:
    from math import gcd
    unit=[i for i in range(n) if gcd(i,n)==1]
    def good(k,b):return all((k*(k*x+b)+b)%n==x and (k*x+b)%n!=x for x in range(n))
    # On dual cyclic labels the linear multiplier is the negative reciprocal.
    pairs=sum(sum(good(k,b) for b in range(n))*sum(good((-pow(k,-1,n))%n,b) for b in range(n)) for k in unit)
    d=n*n*phi
    assert pairs*(2**(n//2)*factorial(n//2))**2//d==answer
    assert factorial(n)**2//d==classes
# In the truncated two-letter algebra over F2, verify the degree-four obstruction.
def mul(a,b):return {x+y for x in a for y in b if sum(u+v==x+y for u in a for v in b)%2}
def bracket(a,b): return mul(a,b)^mul(b,a)
X,Y={'x'},{'y'}
W=bracket(X,bracket(Y,bracket(X,Y)))
assert W=={'xxyy','yyxx'}
U=mul(mul(X|Y,X|Y),X|Y)
assert 'yyyx' in bracket(U,X) and 'yyyx' not in W
print('Seven dessins; seven genera; three quadratic orbits plus one singleton; dimension-four and -six apposition stabilizer counts; degree-four noninner word: all passed.')
