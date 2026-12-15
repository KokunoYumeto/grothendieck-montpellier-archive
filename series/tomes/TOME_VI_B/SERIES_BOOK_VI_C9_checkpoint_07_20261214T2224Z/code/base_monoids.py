"""Exhaust all associative unit-fixed tables up to order five. Propagate each determined side."""
from pathlib import Path
import csv,hashlib,json
from collections import Counter
from itertools import permutations,product
from datetime import datetime,timezone
if not __debug__:raise RuntimeError("Enable assertions")
D=Path(__file__).resolve().parents[1]/'records/residue'
def all_tables(n):
 r=range(n);trips=list(product(range(1,n),repeat=3))
 start=[(i+j if i*j==0 else -1) for i in r for j in r]
 def rec(t):
  while True:
   changes=0
   for a,b,c in trips:
    x=t[a*n+b];y=t[b*n+c]
    if min(x,y)<0:continue
    u=x*n+c;v=a*n+y
    if u==v:continue
    if t[u]>=0 and t[v]>=0:
     if t[u]!=t[v]:return
    elif t[u]!=t[v]:
     t[u]=t[v]=max(t[u],t[v]);changes+=1
   if changes==0:break
  if -1 not in t:
   yield tuple(t);return
  i=t.index(-1)
  for a in r:
   nt=t.copy();nt[i]=a
   yield from rec(nt)
 return rec(start)
def orbit(t,n):
 for word in permutations(range(1,n)):
  p=(0,)+word;rev={a:i for i,a in enumerate(p)}
  yield tuple(rev[t[n*i+j]] for i in p for j in p)
def check(t,n):
 return all(t[i*n]==t[i]==i for i in range(n)) and all(t[t[n*i+j]*n+k]==t[n*i+t[n*j+k]] for i,j,k in product(range(n),repeat=3))
def analyse(t,n):
 m=lambda a,b:t[n*a+b];r=range(n)
 for e in r:
  if m(e,e)!=e:continue
  l={m(x,e) for x in r};right={m(e,x) for x in r}
  g=l&right
  if all(any(m(a,b)==m(b,a)==e for b in g) for a in g):
   if l==g:return e,'left',len(g)
   if right==g:return e,'right',len(g)
 assert n==5
 s=tuple(j if i==0 else i if j==0 else 1+2*((i-1)//2)+(j-1)%2 for i in r for j in r)
 assert min(orbit(s,n))==t
 return None,'rectangular',1
allrows=[];summary=[]
for n in range(1,6):
 found=set();count=0;types=Counter()
 for t in all_tables(n):
  assert t not in found and check(t,n)
  found.add(t)
  if t!=min(orbit(t,n)):continue
  count+=1
  e,side,g=analyse(t,n);types[side]+=1
  allrows.append([n,count,''.join(map(str,t)),len(set(orbit(t,n))),e,side,g])
 assert sum(a[3] for a in allrows if a[0]==n)==len(found)
 summary.append(dict(order=n,labelled=len(found),classes=count,reductions=dict(types)))
 print(n,len(found),count,types,flush=True)
assert [r['classes'] for r in summary]==[1,2,7,35,228]
assert sum(r['reductions'].get('rectangular',0) for r in summary)==1
assert check((0,1,1,0),2)
assert not check((0,1,2,1,0,1,2,2,1),3)
p=D/'BASE_TABLES.tsv'
with p.open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['order','number','row_major_zero_unit','orbit','idempotent','principal_ideal','group_order']);w.writerows(allrows)
(D/'BASE_COUNTS.json').write_text(json.dumps(dict(at=datetime.now(timezone.utc).isoformat(),who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root',sha256=hashlib.sha256(p.read_bytes()).hexdigest(),counts=summary),indent=2)+'\n')

