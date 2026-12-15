"""Direct normalized chain arithmetic for the orientation of the central extension."""
from collections import Counter
from itertools import product
from datetime import datetime,timezone
from pathlib import Path
import json
if not __debug__: raise RuntimeError("Do not disable assertions")
def cell(i,j):return (i,j),0
unit=(None,0);T=(None,1)
def c(a,b):
 return 0 if a is None or b is None else a[1]*b[0]
def comp(y,x):
 b,n=y;a,m=x
 return (a if b is None else b if a is None else (b[0],a[1])),n+m-c(b,a)
def add(z,k,*w):
 if unit not in w:z[w]+=k
def faces(z):
 out=Counter()
 for w,k in z.items():
  add(out,k,*w[1:]);add(out,(-1)**len(w)*k,*w[:-1])
  for h in range(1,len(w)):add(out,k*(-1)**h,*w[:h-1],comp(w[h],w[h-1]),*w[h+1:])
 return out
def period(z):
 return sum(k*c(b[0],a[0])*(d[1]-c(d[0],b[0])) for (a,b,d),k in z.items())
W=cell(0,0);U=(W[0],-1)
D=Counter()
for i,j in product([0,1],repeat=2):add(D,(-1)**(i+j),cell(i,0),cell(0,j))
assert faces(D)==Counter({(W,):1,(U,):-1})
add(D,1,U,T)
assert faces(D)==Counter({(T,):1})
Z=Counter()
for w,k in D.items():
 for h in range(3):add(Z,(-1)**h*k,*w[:h],T,*w[h:])
assert not any(faces(Z).values()) and period(Z)==1
bad=Z.copy();add(bad,-2,cell(1,0),cell(0,1),T)
assert any(faces(bad).values()) and period(bad)==-1
arr=[unit,T,(None,-1)]+[((i,j),n) for i,j in product([0,1],repeat=2) for n in range(-1,2)]
for x,y,z in product(arr,repeat=3):
 assert comp(comp(x,y),z)==comp(x,comp(y,z))
 assert comp(x,T)==comp(T,x)
 assert y[1]-comp(y,x)[1]+x[1]==c(y[0],x[0])
data=dict(verified=datetime.now(timezone.utc).isoformat(),role="GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root",triples=len(arr)**3,chain_support=sum(k!=0 for k in Z.values()),boundary_support=sum(k!=0 for k in faces(Z).values()),period=period(Z),control_period=period(bad),control_boundary_support=sum(k!=0 for k in faces(bad).values()),scope='Integer bar computation, not a proof of the homotopy type; central associativity illustrated on a finite range only.')
(Path(__file__).resolve().parents[1]/'records/strict_answer/CENTRAL_INSERT.json').write_text(json.dumps(data,indent=2)+'\n')
print(data)

