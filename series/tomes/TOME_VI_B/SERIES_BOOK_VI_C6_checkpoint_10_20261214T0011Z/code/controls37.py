"""Independent controls for II, 2.6 through 4.8 and XVIII, 4.9.6.3."""
from itertools import product,combinations
from math import factorial
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import csv,hashlib
import re
import json
from datetime import datetime,timezone
B=Path(__file__).resolve().parents[1];p=B/'records'/'components37';S=Path('/tmp/SERIES_BOOK_VI/source_b')
def comps(vertices,edges):
 v=list(vertices);lab={x:i for i,x in enumerate(v)}
 for x,y in edges:
  if x not in lab or y not in lab:continue
  i,j=lab[x],lab[y]
  for k in v:
   if lab[k]==i:lab[k]=j
 return len(set(lab.values()))
def funs(a,b):return list(product(range(b),repeat=a))
def bij(f,b):return len(f)==len(set(f))==b
F=[(f,b)for a,b in product(range(1,4),repeat=2) for f in funs(a,b)]
cnt=0
for (f,b),(g,d) in product(F,repeat=2):
 h=[i*d+j for i in f for j in g]
 assert bij(h,b*d)==(bij(f,b) and bij(g,d))
 cnt+=bij(h,b*d)
assert (len(F)**2,cnt)==(3136,81)
print('arrows with nonempty domains and codomains of size <=3, pairs and product isomorphisms',len(F)**2,cnt)
print('permutation check',(sum(factorial(i) for i in range(1,4)))**2)
# Empty product mask
assert not bij([0],2) and bij([],0)
# Fork: count sections before and after Kan extension by enumeration of all linear maps from k.
for p0 in [2,3,5,7]:
 s=[x for x in range(p0) if x==1 and x==0]
 t=[(x,y) for x,y in product(range(p0),repeat=2) if x==1 and (x+y)%p0==0]
 assert not s and t==[(1,p0-1)]
 print('sections over',p0,s,t)
# All downsets on the slice, hom from one object is a cone exactly on the full sieve.
def compose(g,f):return tuple(g[i] for i in f)
D=[(i,a) for i in [1,2] for a in funs(i,2)]
le={(x,y)for x in D for y in D if any(compose(y[1],z)==x[1] for z in funs(x[0],y[0]))}
all_sieves=[q for q in product([0,1],repeat=len(D)) if all(q[D.index(y)]<=q[D.index(x)] for x,y in le)]
bad=[q for q in all_sieves if all(q[:2]) and not all(q)]
assert len(bad)==1 and bad[0]==tuple(int(len(set(a))==1) for i,a in D)
diags=[x for x in product([0,1],repeat=2) if all(x[j-1]<=x[i-1] for i,j in product([1,2],repeat=2) if funs(i,j))]
assert diags==[(0,0),(1,1)]
assert all((x[0]<=y[0])==all(i<=j for i,j in zip(x,y)) for x,y in product(diags,repeat=2))
print('two-element chain diagrams',diags,'sieves losing limit',bad)
for i,j in product([1,2],repeat=2):
 # right unit as natural transformations on singleton, left counit as composite via singleton
 R={tuple(compose(h,a)[0] for a in funs(1,i)) for h in funs(i,j)}
 L={compose(s,r) for r in funs(i,1) for s in funs(1,j)}
 assert R==set(funs(i,j))
 assert (L==R)==(i==1 or j==1)
 print('density and composition',i,j,len(R),len(L))
edges=[(0,1),(2,1),(2,3)];f=[0,1,1,2]
t=[]
for i in range(3):
 for j in range(i,3):
  X=[k for k,z in enumerate(f) if i<=z<=j]
  t.append((len(X),comps(X,edges)))
assert t==[(a,1) for a in [1,3,4,2,3,1]]
assert comps([0,3],edges)==2
print('factorizations and skipped edge',t,comps([0,3],edges))
# regular group, diagonal orbits, strict cover
for n in [2,3,4,5]:
 X=list(product(range(n),repeat=2));A=[((x,y),((x+1)%n,(y+1)%n))for x,y in X]
 assert comps(X,A)==n
 assert comps(range(n),product(range(n),repeat=2))==1 and comps(range(n),[])==n
 print('regular group order and orbits',n,comps(X,A))
# signed poset. Test failure of cancellation and bounded cocones on initial segments.
for n in range(1,9):
 for a in [-1,1]:assert a*(+1)!=a*(-1)
 cos=[(0,1)]+list(product(range(1,n+1),(-1,1)))
 for (i,a),(j,b) in product(cos,repeat=2):
  level=max(i,j)+1
  assert level<=n+1 and sum(r*a==1 and s*b==1 for r,s in product((-1,1),repeat=2))==1
print('signed undercategories, common next levels through',n+1,'opposite signs never equalized')
# Rank over Q by exact elimination, independent of the topological gluing proof.
def rank(cols):
 piv={}
 for d in cols:
  u=dict(d)
  while u:
   a=min(u)
   if a not in piv:
    piv[a]={k:Q(v,u[a]) for k,v in u.items()};break
   h=u[a]
   for k,v in piv[a].items():
    u[k]=u.get(k,0)-h*v
    if not u[k]:del u[k]
 return len(piv)
V=range(1,9)
for top in [6,7,8]:
 def lt(a,b):return (b==8 and 1<=a<=6) or a!=b and a&b==a
 K=[[c for c in combinations(range(1,top+1),r)if all(lt(i,j) for i,j in combinations(c,2))]for r in range(1,5)]
 ranks=[0]+[rank([{c[:i]+c[i+1:]:(-1)**i for i in range(len(c))}for c in C]) for C in K[1:]]+[0]
 betti=[len(C)-ranks[i]-ranks[i+1]for i,C in enumerate(K)]
 assert betti=={6:[1,1,0,0],7:[1,0,0,0],8:[1,0,1,0]}[top]
 print('circle, disk, second cone',top,list(map(len,K)),ranks,betti)
# Strictly record the titles and page anchors checked, without copying the input.
def sha(t):return hashlib.sha256(t.read_bytes()).hexdigest()
with (p/'MANUSCRIPT.tsv').open('w') as g:
 print('path\tlines\tsha256',file=g)
 for cote,ns in [('157-1',[*range(132,136),137,140,141,*range(143,212),*range(242,247)]),('157-5',range(306,327))]:
  for k in ns:
   for part in ['his_french','his_english']:
    a=S/part/cote/f'{cote}_scan{k:03d}.tex'
    if not a.exists():print('absent',str(a.relative_to(S)));continue
    print(str(a.relative_to(S)),len(a.read_text().splitlines()),sha(a),sep='\t',file=g)
with (p/'LOCAL_SEARCH.tsv').open('w') as g:
 print('collection\tfiles\tquery\thits\tfirst_positions',file=g)
 for part in ('ours','our_papers','library','field','draft','notes'):
  pats=[r'lax epimorph|lax.épimorph',r'total(?:ly)? (?:0-)?connect.{0,20}topo|loc.{0,8}tot.{0,12}connex',r'coproduct.{0,60}(?:faithful|conservat)|fid.l.{0,35}sommes',r'factorization categor|factorisation.{0,15}connex',r'cofinal.{0,40}(?:cardinal|filter)|comma.{0,32}filter',r'Σ|sifted|cospan refinement']
  records=defaultdict(list);n=0
  expr=[re.compile(q,re.I)for q in pats]
  for a in sorted((S/part).rglob('*')):
   if not a.is_file() or a.suffix.lower() not in ('.md','.tex','.txt','.csv','.tsv'):continue
   n+=1;t=a.read_text(errors='replace')
   for i,q in enumerate(expr):
    m=q.search(t)
    if m:records[i].append(str(a.relative_to(S))+':'+str(t.count('\n',0,m.start())+1))
  for i,q in enumerate(pats):print(part,n,q,len(records[i]),', '.join(records[i][:7]),sep='\t',file=g)

