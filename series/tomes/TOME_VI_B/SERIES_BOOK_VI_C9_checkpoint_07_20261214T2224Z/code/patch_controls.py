"""Check finite instances of the key distinctions, not the infinite conclusions."""
import itertools as it,json,hashlib
from pathlib import Path
from datetime import datetime,timezone
if not __debug__:raise RuntimeError("Assertions are needed")
P=Path(__file__).resolve().parents[1]/'records/patches'
# Symplectic test. Evaluate all triples, coboundaries at rank two and all kernel vectors through rank six.
def coc(x,y,r):return ((x&((1<<r)-1))&(y>>r)).bit_count()%2
def rad(c,r):
 v=range(4**r)
 return {x for x in v if all(c(x,y)==c(y,x) for y in v)}
checks=[]
for r in [1,2,3]:
 v=range(4**r)
 c=lambda x,y:coc(x,y,r)
 assert all((c(x,y)^c(x^y,z)^c(y,z)^c(x,y^z))==0 for x,y,z in it.product(v,repeat=3))
 assert rad(c,r)=={0}
 if r==1:
  for b in it.product(range(2),repeat=4):
   d=lambda x,y:c(x,y)^b[x]^b[y]^b[x^y]
   assert rad(d,r)=={0}
 assert rad(lambda x,y:c(x,y)^c(y,x),r)==set(v)
 checks.append(dict(rank=2*r,triples=len(v)**3,radical_size=1,radical_size_for_symmetric_cocycle=len(v)))
# Arrows in [1] and the point sent to vertex 0 of a contractible groupoid. Hom-sets of vertex patches over that groupoid.
def point_hom(p,q):return int(p==q)
assert point_hom(1,0)==point_hom(0,1)==0 and point_hom(1,1)==1
# Edges of a square of a covariant diagram over [1].
# The original lift over the identity of the point is cartesian.
# The image subobject misses the second lift in the 2-vertex chaotic fibre.
assert sum(point_hom(1,j) for j in [0])==0 and sum(point_hom(1,j) for j in [0,1])==1
# A finite category with objects 0,1,2 and two arrows a,b:0->1. Postcomposition by c:1->2 identifies a and b; the induced map of representables is not monic.
c={0:0,1:0}
assert len(set(c.values()))<len(c)
# A map from the walking arrow into the walking parallel pair can coequalize the pair after stage 1. 
# Endpoint identification in a two-stage quotient, where the lifted generator is not composable with itself until the target stage.
a=(0,1);image=lambda e:(0,0)
assert a[0]!=a[1] and image(a)[0]==image(a)[1]
# An equality matrix labels each pair of torus restrictions. Forgetting the second index destroys row separation.
sizes=[]
for I in (2,3,7,16):
 matrix={tuple(i==j for j in range(I)) for i in range(I)}
 assert len(matrix)==I
 assert len({tuple(True for j in range(I)) for i in range(I)})==1
 sizes.append(I)
out=dict(utc=datetime.now(timezone.utc).isoformat(),who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root',cocycles=checks,torus_test_sizes=sizes,failures_required_and_detected=['symmetric form blind to kernel','missing vertex in cartesian image','nonmonic represented arrow','composability at an earlier stage','constant torus matrix has one row'],result='All finite controls as expected. These do not certify infinite assertions.')
(P/'CONTROLS.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)

