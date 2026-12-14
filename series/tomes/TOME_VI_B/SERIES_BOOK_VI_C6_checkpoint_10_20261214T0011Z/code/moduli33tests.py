"""Grow trees by placing the last leaf. Test twist quotients also over finite cyclic groups."""
from collections import Counter,defaultdict
from itertools import product,combinations
import subprocess,sys,hashlib
from pathlib import Path
H=Path('/tmp/SERIES_BOOK_VI')
D=H/'strataF33'
for f in ['checks33.py','tmp/code/F_checks.py']:
 v=subprocess.check_output([sys.executable,f],cwd=D)
 assert v.strip() in (D/'TESTS.txt').read_bytes()
 print(f,'exact match after trimming outside whitespace',hashlib.sha256(v).hexdigest())
def edge(x,y):return min(x,y),max(x,y)
def extend(tree,i):
 v=sorted(set(sum(tree,())))
 for x in v:
  if x<0:yield tree+(edge(i,x),)
 w=min(v)-1
 for a,b in tree:
  yield tuple(u for u in tree if u!=(a,b))+((w,i),(w,a),(w,b))
def splits(tree):
 g=defaultdict(list)
 for a,b in tree:g[a].append(b);g[b].append(a)
 assert all(len(g[v])>=3 if v<0 else len(g[v])==1 for v in g)
 def side(p,v):return (1<<v) if v>=0 else sum(side(v,w) for w in g[v] if w!=p)
 return tuple(sorted(a if not a&1 else b for x,y in tree if x<0 and y<0 for a,b in [(side(x,y),side(y,x))]))
def project(edges,n):
 a=[s&((1<<n)-1) for s in edges]
 return tuple(e if 2<=e.bit_count()<=n-2 else 0 for e in a)
def test(d,seen):
 # Recode each distinct surviving seam by the index of its first appearance plus one.
 d=tuple(d.index(v)+1 if v else 0 for v in d)
 if d in seen:return seen[d]
 c=Counter()
 for subset in product([0,1],repeat=len(set(d)-{0})):
  T={v for v,b in zip(sorted(set(d)-{0}),subset) if b}
  chosen=[i for i,q in enumerate(d) if not q or q in T]
  rank=sum(d.count(v)-1 for v in set(d)-{0}-T)
  for m in (2,3):
   # Form the kernel in modular coordinates. Its image off W enumerates its quotient by K_W.
   K={x for x in product(range(m),repeat=len(d)) if all(sum(x[i] for i,y in enumerate(d) if y==q)%m==0 for q in set(d)-{0})}
   image={tuple(t for i,t in enumerate(x) if i not in chosen) for x in K}
   assert len(image)==m**rank
   if len(d)==2 and d==(1,1) and not T:
    assert len(image)>1 and len(image)<m*m
  c[rank]+=1
 seen[d]=c
 return c
ts=[((-1,0),(-1,1),(-1,2))]
cache={}
for N in range(3,9):
 if N>3:ts=[v for t in ts for v in extend(t,N-1)]
 sig=[splits(t) for t in ts]
 assert len(set(sig))==len(sig)
 print('leaf insertion',N,len(ts),sorted(Counter(map(len,sig)).items()))
 for n in range(3,N):
  ranks=Counter()
  for edges in sig:ranks.update(test(project(edges,n),cache))
  assert set(ranks)==set(range(1 if n==3 else N-n+1))
  print(n,sorted(ranks.items()))
  if N<=7:assert ('retained '+str(n)+' rank counts '+str(dict(sorted(ranks.items())))) in (D/'TESTS.txt').read_text()
  if N==5 and n==4:
   assert ranks=={0:44,1:3}
   pairs=[(s,t) for s in sig for t in sig if set(s)>=set(t)]
   assert len(pairs)==81
   red=lambda a:set(project(a,n))-{0}
   assert all(red(s)>=red(t) for s,t in pairs)
   assert any(red(s)!=red(t) for s,t in pairs)
   fibres=defaultdict(Counter)
   for s in sig:fibres[tuple(sorted(red(s)))][len(s)]+=1
   assert fibres[()]=={0:1,1:4}
   assert all(x=={1:2,2:5} for k,x in fibres.items() if k)
   print('ordered incidences',len(pairs),'fibres',dict(fibres))
print('kernel types tested over Z/2 and Z/3',len(cache))

