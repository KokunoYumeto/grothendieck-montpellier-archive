"""Independent test from the *odd* walking-retraction construction.
11 December 2026 UTC. GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution),
SERIES_BOOK_VI_C2, TOME_VI_B, blind31. No external source code imported.
Each unit of distance is a forward arrow, including a composite, or inverse of a mark.
"""
import itertools as it, collections, json
from pathlib import Path
def closure(vertices,edges):
 r=set(edges)|{(a,a) for a in vertices}
 for c in vertices:
  r.update(it.product([a for a in vertices if (a,c) in r],[b for b in vertices if (c,b) in r]))
 return r
def poset(rel):
 return not any(a!=b and (b,a) in rel for a,b in rel)
def fence(n):
 x=lambda j:j
 y=lambda j:n+1+j if j<n else n
 gen={(z(j),z(k)) for z in (x,y) for j in range(1,n+1,2) for k in (j-1,j+1) if 0<=k<=n}
 gen.update((j,y(j)) for j in range(n+1))
 gen.update((n,y(j)) for j in range(n+1))
 return closure(range(2*n+1),gen),x,y

def walking_retraction():
 # Actual set-functions, 0 a singleton, 1 a pair. Inclusion chooses its first element.
 identity=lambda i:tuple(range(i+1))
 i=(0,1,(0,));r=(1,0,(0,0))
 R={i,r,(0,0,identity(0)),(1,1,identity(1))}
 def comp(l,h):
  a,b,t=l;c,d,u=h
  assert b==c
  return (a,d,tuple(u[j] for j in t))
 while True:
  added={comp(l,h) for l,h in it.product(R,repeat=2) if l[1]==h[0]}
  if added<=R:break
  R.update(added)
 assert len(R)==5 and comp(i,r)==(0,0,(0,)) and comp(r,i)!=(1,1,(0,1))
 iso={l for l in R if any(h[0]==l[1] and h[1]==l[0] and
       comp(l,h)[2]==identity(l[0]) and comp(h,l)[2]==identity(l[1]) for h in R)}
 assert iso=={(0,0,(0,)),(1,1,(0,1))}
 return R,i,r,iso,comp

def dist(arrows,W,a,b):
 graph=collections.defaultdict(set)
 for u,v,t in arrows:
  graph[u].add(v)
  if t in W:graph[v].add(u)
 queue=collections.deque([(a,0)]);seen={a}
 while queue:
  v,d=queue.popleft()
  if v==b:return d
  for z in graph[v]-seen:
   seen.add(z);queue.append((z,d+1))
 return None

def check(n):
 Q,x,y=fence(n);assert poset(Q)
 assert {j for j in range(n+1) if (x(n),x(j)) in Q}=={n,n-1}
 assert not any((y(j),x(k)) in Q for j in range(n) for k in range(n+1))
 assert {(j,k) for j,k in Q if j<=n and k<=n and j!=k}=={
    (j,k) for j in range(1,n+1,2) for k in (j-1,j+1) if 0<=k<=n}
 R,i,r,iso,comp=walking_retraction()
 X=lambda j:(0,x(j));Y=lambda j:(1,y(j))
 objs=[u(j) for u in (X,Y) for j in range(n+1)]
 A={(a,b,t) for a,b,t in it.product(objs,objs,R)
        if (a[1],b[1]) in Q and (a[0],b[0])==t[:2]}
 def glue(g,h):
  a,b,l=g;c,d,k=h
  assert b==c
  result=(a,d,comp(l,k))
  assert result in A
  return result
 nxt=collections.defaultdict(set)
 for g in A:nxt[g[0]].add(g)
 pairs=0;triples=0
 for g in A:
  for h in nxt[g[1]]:
   pairs+=1
   m=glue(g,h)
   for k in nxt[h[1]]:
    triples+=1
    assert glue(m,k)==glue(g,glue(h,k))
 s=lambda j:(X(j),Y(j),i)
 c=lambda j:(Y(n),Y(j),(1,1,(0,1)))
 assert all(s(j) in A and c(j) in A and c(j)[2] in iso for j in range(n+1))
 assert (Y(n),X(n),r) in A
 assert glue(s(n),(Y(n),X(n),r))==(X(n),X(n),(0,0,(0,)))
 for j in range(1,n+1,2):
  for k in (j-1,j+1):
   if k>n:continue
   a=X(j),X(k),(0,0,(0,));b=Y(j),Y(k),(1,1,(0,1))
   assert a in A and b in A and a[2] in iso and b[2] in iso
   assert glue(a,s(k))==glue(s(j),b)
   assert glue(c(j),b)==c(k)
 def ht(a):return n if a[0] else a[1]
 assert max(ht(a)-ht(b) for a,b,t in A)==1
 assert max(ht(b)-ht(a) for a,b,t in A if t in iso)==(0 if n==1 else 1)
 f=dist(A,iso,X(0),X(n));b=dist(A,iso,X(n),X(0))
 assert f==min(3,n) and b==n
 # Negative control. Erroneously allowing inverses of all arrows over i destroys the bound.
 bad=dist(A,iso|{i},X(n),X(0))
 assert bad==min(2,n) and (n==1 or bad<b)
 return dict(n=n,Q_elements=2*n+1,objects=len(objs),arrows=len(A),
             marked=sum(1 for a,b,t in A if t in iso),pairs=pairs,triples=triples,
             forward=f,reverse=b,reverse_if_i_maps_inverted=bad)
if __name__=='__main__':
 good=[check(n) for n in range(1,20,2)]
 bad=[]
 for n in range(2,20,2):
  Q,x,y=fence(n)
  assert not poset(Q) and (x(n),y(n-1)) in Q and (y(n-1),x(n)) in Q
  bad.append(n)
 out={'odd':good,'even_not_posets':bad,
    'total_arrows':sum(g['arrows'] for g in good),'total_pairs':sum(g['pairs'] for g in good),
    'total_triples':sum(g['triples'] for g in good)}
 Path(__file__).with_name('odd.json').write_text(json.dumps(out,indent=2)+'\n')
 print('Tested',len(good),'odd cases. Full subcategories in R x Q including all composites.')
 print('arrows, pairs, triples:',out['total_arrows'],out['total_pairs'],out['total_triples'])
 print('n, forward, reverse, erroneous reverse if all i maps inverted')
 for g in good:print(*(g[k] for k in ('n','forward','reverse','reverse_if_i_maps_inverted')))
 print('Rejected even identification as non-antisymmetric in',len(bad),'cases.')
