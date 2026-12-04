"""Exact Q(sqrt(3)) check of the five printed generators and six rotations."""
from fractions import Fraction as F
from collections import Counter
from itertools import combinations
Q=lambda a=0,b=0:(F(a),F(b))
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def neg(x): return (-x[0],-x[1])
def sub(x,y): return add(x,neg(y))
def mul(x,y): return (x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def scale(x,c): return (x[0]*c,x[1]*c)
def sign(x):
 a,b=x
 if not b:return (a>0)-(a<0)
 if not a:return (b>0)-(b<0)
 if a>0 and b>0:return 1
 if a<0 and b<0:return -1
 c=a*a-3*b*b
 return ((c>0)-(c<0))*(1 if a>0 else -1)
def less(x,y):return sign(sub(x,y))<0
def d2(p,q):return add(mul(sub(p[0],q[0]),sub(p[0],q[0])),mul(sub(p[1],q[1]),sub(p[1],q[1])))
Z=(Q(5),Q(0,5))
points=[]
for x,y in [('1.479767','0.513396'),('3.292220','1.464194'),('5','0.331489'),('6.707780','1.464194'),('8.520233','0.513396')]:
 v=(sub(Q(F(x)),Z[0]),sub(Q(F(y)),Z[1]))
 for k in range(6):
  points.append((add(v[0],Z[0]),add(v[1],Z[1])))
  v=(scale(sub(v[0],mul(Q(0,1),v[1])),F(1,2)),scale(add(mul(Q(0,1),v[0]),v[1]),F(1,2)))
assert len(set(points))==30
assert all(less(Q(4),d2(p,q)) for p,q in combinations(points,2))
# The exact enclosing box makes enumeration of [-20,20]^2 exhaustive for distance<2.
assert all(less(Q(-5),p[0]) and less(p[0],Q(15)) and less(Q(-2),p[1]) and less(p[1],Q(19)) for p in points)
kills={}
owned=Counter()
for i in range(-20,21):
 for j in range(-20,21):
  v=(Q(2*i+j),Q(0,j))
  counts=sum(less(d2(p,v),Q(4)) for p in points)
  if counts:kills[(i,j)]=counts
for p in points:
 owned[sum(less(d2(p,(Q(2*i+j),Q(0,j))),Q(4)) for i in range(-20,21) for j in range(-20,21))]+=1
# Z=0*e1+5*e2; graph norm for triangular lattice is max(|i|,|j|,|i+j|).
expected={(i,j) for i in range(-20,21) for j in range(-20,21) if max(abs(i),abs(j-5),abs(i+j-5)) in (4,5)}
assert set(kills)==expected
assert Counter(kills.values())==Counter({2:48,3:6})
assert owned==Counter({4:24,3:6})
print("PASS: 30 distinct off-lattice points, pairwise distance strictly greater than 2; exactly rings 4 and 5 killed; multiplicities 48x2+6x3; 24 lozenge and 6 triangular owners.")
