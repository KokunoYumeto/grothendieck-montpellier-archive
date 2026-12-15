"""Checks of finite indexing, presentation and ladder calculations, not of cardinal arithmetic."""
import itertools,json,hashlib
from pathlib import Path
from datetime import datetime,timezone
D=Path(__file__).parent
checks={}
def test_injections(n):
 X=tuple(range(n))
 A=[p for m in range(n+1) for p in itertools.permutations(X,m)]
 arrows={(a,b):tuple(b.index(x) for x in a) for a in A for b in A if set(a)<=set(b)}
 # Injective targets force a unique factorization for nested images
 for (a,b),u in arrows.items():assert tuple(b[i] for i in u)==a
 for a,b in itertools.product(A,repeat=2):
  c=tuple(sorted(set(a)|set(b)))
  assert (a,c) in arrows and (b,c) in arrows
 obj=[(a,i) for a in A for i in range(len(a))]
 assert {a[i] for a,i in obj}==set(X)
 for (a,i),(b,j) in itertools.product(obj,repeat=2):
  c=tuple(sorted(set(a)|set(b)))
  assert (arrows[a,c][i]==arrows[b,c][j])==(a[i]==b[j])
 image={(len(a),len(b),u) for (a,b),u in arrows.items()}
 if n>=2:assert len(A)>n+1 and len(image)<len(arrows)
 # A nonmonic target permits two choices for a map over the singleton
 assert {t for t in (0,1) if (0,0)[t]==0}=={0,1}
 return [len(A),len(arrows),len(image),n]
checks['injections']=[test_injections(n) for n in range(1,5)]
# Small model of a delayed relation. Both generators represent the same final element.
A={0,1,2,3}
q={0:0,1:1,2:1,3:0}
valid=[(u,v) for u,v in itertools.product(A,repeat=2) if q[u^v]==0]
assert len(valid)==8 and (1,2) in valid and (0,2) not in valid
assert len([p for p in valid if p[0]==p[1]])==4
checks['relation']={'immediate':4,'after_transition':len(valid)}
# Finite form of the cofinality obstruction via singleton subsets of an n-set.
# Each stage with all singleton subsets and a bound for any r of them contains each r-subset.
def subs(n,r):return set(itertools.combinations(range(n),r))
for n in range(2,9):
 for r in range(1,n+1):
  Dn=set.union(*(subs(n,i) for i in range(r+1)))
  for s in subs(n,r):
   assert {t for t in Dn if set(s)<=set(t)}=={s}
checks['cofinality_singletons']=sum(range(2,9))
# Finite samples from the two blocks of omega+omega, omitting the eventual common
# collapse to a point. For identity transitions u and v may be coded by a common
# involution in each block. Arbitrary choices over the point pass adjacent tests
# within each block, while every cross-block equation needs equal involutions.
stats=[]
for n in (2,3,5):
 blocks=[(b,k) for b in range(2) for k in range(n)]
 good=0;bad=0
 for flips in itertools.product((0,1),repeat=2):
  def u(a,x):return x^flips[a[0]]
  def v(a,x):return x^flips[a[0]]
  for a in blocks:
   for x in (0,1):assert v(a,u(a,x))==x
  mixed=[]
  for a,b in itertools.combinations(blocks,2):
   ok=all(u(b,v(a,x))==x for x in range(2))
   if a[0]==b[0]:assert ok
   else:mixed.append(ok)
  if all(mixed):good+=1
  else:bad+=1
 assert (good,bad)==(2,2)
 stats.append([n,good,bad])
checks['ladder_mixed_equations']=stats
checks['sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
checks['utc']=datetime.now(timezone.utc).isoformat()
(D/'tests.json').write_text(json.dumps(checks,indent=2)+'\n')
print(checks)
