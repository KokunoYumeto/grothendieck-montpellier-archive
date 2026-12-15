"""Seven-element test. Direct symbolic chain boundary and all defect tuples."""
from collections import Counter
from itertools import product
from datetime import datetime,timezone
from pathlib import Path
import json
M=[(i,j) for i in (0,1) for j in (0,1)]+['q','r','u']
def mul(a,b):
 if b=='u':return a
 if a=='u':return b
 if type(b)==tuple:
  return (a[0],b[1]) if type(a)==tuple else b
 return (a[0],0) if type(a)==tuple else a
def z(a,b,d):
 return int(a in [(1,0),(1,1)] and b=='q' and d in [(0,1),(1,1)])
def d(f,a,b,c,e):
 return f(b,c,e)-f(mul(b,a),c,e)+f(a,mul(c,b),e)-f(a,b,mul(e,c))+f(a,b,c)
def mutated(a,b,c):
 return z(a,b,c) if (a,b,c)!=((1,0),'q',(0,1)) else 0
bad=[];squares=[]
for a,b,c in product(M,repeat=3):assert mul(mul(a,b),c)==mul(a,mul(b,c))
for v in product(M,repeat=4):
 assert d(z,*v)==0
 if d(mutated,*v):bad.append(v)
assert bad
for t in ['r',(0,0)]:
 for h in ['q','r']:
  assert mul(t,mul(h,(0,0)))==(0,0)
  assert mul(t,h)==t
 assert all(mul('q',x)==mul('r',x) for x in [(1,0),(0,0)])
 assert mul((0,1),'q')==mul((0,1),'r')
 bdy=Counter();period=0
 for i,h,j in product(range(2),['r','q'],range(2)):
  coefficient=(-1)**(i+j+(h=='r'))
  period+=coefficient*z((i,0),h,[t,(0,1)][j])
  for face,entry in enumerate([(h,j),(i,j),(i,j),(i,h)]):
   bdy[face,entry]+=coefficient*(-1)**face
 assert not any(bdy.values()) and period==1
 squares.append(dict(first_right=t,period=period,distinct_certified_faces=len(bdy)))
print(json.dumps(dict(at=datetime.now(timezone.utc).isoformat(),associativity=7**3,cocycle=7**4,mutant_failures=len(bad),mutant_example=bad[0],cycles=squares,scope='The face labels use exactly the four proved equality families. The code checks the combinatorics after that categorical derivation.'),indent=2))

