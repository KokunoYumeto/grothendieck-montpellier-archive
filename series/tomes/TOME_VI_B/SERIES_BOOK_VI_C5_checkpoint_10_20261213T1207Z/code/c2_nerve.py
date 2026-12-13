"""Second computation using explicit typed arrows and sparse unit cancellations with a final SymPy Smith form."""
from itertools import product
from collections import Counter,defaultdict
from pathlib import Path
import json, sympy as sp
from sympy.matrices.normalforms import smith_normal_form
S=Path('b/records/C2_32/replay')
T=[json.loads(x)for x in (S/'quadratic.out').read_text().splitlines()]
def nerve(m):
 A={i:[]for i in (1,2)}
 for i,j in product(A,A):
  for f in product(list(product(range(i),range(m))),repeat=j):
   if f!=tuple((k,0)for k in range(i)):A[i].append((i,f))
 def mul(a,b):
  i,f=a;_,g=b
  return (i,tuple((f[k][0],(f[k][1]+h)%m) for k,h in g))
 V=list(A);dim=[len(V)];r=[]
 for d in range(1,5):
  old={w:i for i,w in enumerate(V)}
  V=[(a,)for v in V for a in A[v]]if d==1 else [w+(a,)for w in V for a in A[len(w[-1][1])]]
  piv={}
  for w in V:
   if d==1:faces=[w[0][0],len(w[0][1])]
   else:faces=[w[1:],w[:-1]]+[w[:j]+(mul(w[j],w[j+1]),)+w[j+2:]for j in range(d-1)]
   v=0
   for x in faces:
    if x in old:v^=1<<old[x]
   while v:
    i=v.bit_length()
    if i not in piv:piv[i]=v;break
    v^=piv[i]
  r.append(len(piv));dim.append(len(V))
 assert dim==T[m-1]['dim'] and r==T[m-1]['rank']
 print('Nerve',m,dim,r,flush=True)
def invariants(cols):
 # Eliminate any unit without Euclidean division. Revisit retained columns until no further units can be split.
 P={};order={};free=[]
 while True:
  n=len(P);free=[]
  for y in cols:
   c=Counter(y)
   while (i:=min((i for i,x in c.items() if x and i in P),key=order.get,default=None))is not None:
    k=c[i]
    for j,v in P[i].items():c[j]-=k*v
   u=next((i for i,x in c.items() if abs(x)==1),None)
   if u is not None:order[u]=len(P);P[u]={i:c[u]*x for i,x in c.items() if x}
   elif any(c.values()):free.append({i:x for i,x in c.items()if x})
  if len(P)==n:break
  cols=free
 if not free:return len(P),[]
 rows=sorted(set().union(*free))
 D=smith_normal_form(sp.Matrix([[c.get(i,0)for c in free]for i in rows]),domain=sp.ZZ)
 a=[abs(int(x)) for x in D.diagonal() if x]
 return len(P)+len(a),[x for x in a if x>1]
def check(z):
 b=tuple(z['base']);A=list(product(*[range(i)for i in b]));O=A[0];L={};r=[];ns=[];tors=[];old=[]
 for d in range(5):
  cols=[];V=[]
  for p in reversed(range(d+1)):
   q=d-p;G=list(product(A,A))if p else A
   for w in product(G[1:],repeat=q):
    if p and all(x==y for x,y in w):continue
    V.append((p,w));c=Counter()
    def ins(i,t,s):
     if (i,t)in L:c[L[i,t]]+=s
    if p==1:
     for j in range(2):ins(0,tuple(x[j]for x in w),1-2*j)
    elif p>1:
     ins(p-1,w,1);ins(p-1,tuple((y,x)for x,y in w),(-1)**p)
    def plus(x,y):return tuple((a+d)%e for a,d,e in zip(x,y,b))
    if q:
     ins(p,w[1:],(-1)**p);ins(p,w[:-1],(-1)**d)
     for j in range(q-1):
      a,h=w[j:j+2];u=tuple(map(plus,a,h))if p else plus(a,h)
      ins(p,w[:j]+(u,)+w[j+2:],(-1)**(p+j+1))
    cols.append({i:k for i,k in c.items()if k})
  if d:
   for c in cols:
    y=Counter()
    for i,v in c.items():
     for j,x in old[i].items():y[j]+=v*x
    assert not any(y.values())
   a,f=invariants(cols);r.append(a);tors.append(f)
  L={t:i for i,t in enumerate(V)};ns.append(len(L));old=cols
 assert ns==z['sizes'] and r==z['rank'] and tors==z['torsion']
 print(b,ns,r,tors,flush=True)
for m in (1,2):nerve(m)
for z in T[3:]:check(z)
