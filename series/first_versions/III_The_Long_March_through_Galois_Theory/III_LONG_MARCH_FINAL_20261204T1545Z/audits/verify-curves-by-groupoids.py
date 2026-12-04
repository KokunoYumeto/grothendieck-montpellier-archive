"""Finite checks used in the independent curves-section reading."""
from collections import Counter
from itertools import combinations, permutations, product
from math import gcd
import sympy as sp

# A labelled boundary component of Mbar_0,5 is a two-subset.
pairs = list(combinations(range(5), 2))
edges = [p for p in combinations(pairs, 2) if set(p[0]).isdisjoint(p[1])]
assert len(edges) == 15
assert all(sum(a in e for e in edges) == 3 for a in pairs)
# The clean torus bouquet has one cyclic vertex and one cyclic face.
cycle = (1, 2, 3, 0)
reversal = (2, 3, 0, 1)
def comp(a, b):
    return tuple(a[i] for i in b)
aut = [p for p in permutations(range(4)) if comp(p,cycle)==comp(cycle,p) and comp(p,reversal)==comp(reversal,p)]
keep = [p for p in aut if {p[0],p[2]}=={0,2}]
assert len(aut)==4 and len(keep)==2
# Polynomial reduction of the equal-critical-value test at degree six.
z,c=sp.symbols('z c')
H=z**3*(z-1)**2*(z-c)
D=sp.cancel(sp.diff(H,z)/(z**2*(z-1)))
assert sp.expand(D-(6*z**2-(5*c+4)*z+3*c))==0
R=25*c**3-12*c**2-24*c-16
delta=25*c**2-32*c+16
a=sp.factor(sp.rem(H,D,z))
P=sp.factor(sp.expand(a).coeff(z))
Q=sp.factor(a.subs(z,0))
assert sp.expand(7776*P+delta*R)==0
assert sp.resultant(R,Q,c)==500 and sp.resultant(R,delta,c)==23328000
assert sp.discriminant(R,c)==-3*1296**2
assert all(R.subs(c,i)%7 for i in range(7))
# Kernel of the level-two matrix reduction and possible GL2(Z/4)-orders
identity=(1,0,0,1)
def multiply(a,b):
    return tuple((a[2*i]*b[j]+a[2*i+1]*b[j+2])%4 for i in range(2) for j in range(2))
orders=Counter()
for A in product(range(4),repeat=4):
    if (A[0]*A[3]-A[1]*A[2])%2==0:continue
    x=identity
    for n in range(1,97):
        x=multiply(x,A)
        if x==identity:
            orders[n]+=1
            break
assert sum(orders.values())==96 and set(orders)=={1,2,3,4,6}
assert (5**4-1)//4==156
for n in (3,5,7,9,15):
    assert (-2*n*n+3*n*(n-1)+2)//2==(n-1)*(n-2)//2
print('Petersen 10/15/3; dart centralizer 4/2; both critical resultants and discriminant; GL2(Z/4) orders',dict(sorted(orders.items())),'; Fermat genera; 156 quintic lines. All passed.')
