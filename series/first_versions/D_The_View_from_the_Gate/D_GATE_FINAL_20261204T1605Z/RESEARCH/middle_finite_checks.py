"""Independent exact finite checks written from the mathematical definitions.
GPT-6 Astra Pro /root/read_middle, 2026-12-04. No proof-assistant certificate.
"""
from itertools import product, permutations
from collections import Counter, deque
from pathlib import Path
import json

def matmul(A,B,p,n):
 return tuple(sum(A[i*n+k]*B[k*n+j] for k in range(n))%p for i in range(n) for j in range(n))
def identity(n):return tuple(int(i==j) for i in range(n) for j in range(n))
def closure(gens,p,n):
 I=identity(n); seen={I}; q=[I]
 for a in q:
  for b in gens:
   c=matmul(a,b,p,n)
   if c not in seen:seen.add(c);q.append(c)
 return q

def obstruction256():
 n=5;I=identity(5)
 def matrix(a,b,c,d,e,f,g,h):
  M=list(I)
  for i,j,v in [(0,1,a),(1,2,a),(2,3,b),(3,4,b),(0,2,c),(0,3,d),(0,4,e),(1,3,f),(1,4,g),(2,4,h)]:M[i*5+j]=v
  return tuple(M)
 allH=[matrix(*v) for v in product(range(2),repeat=8)];ix={a:i for i,a in enumerate(allH)};e=ix[I]
 tab=[[ix[matmul(a,b,2,5)] for b in allH] for a in allH]
 inv=[next(j for j in range(256) if tab[i][j]==e) for i in range(256)]
 def comm(a,b):return tab[tab[tab[a][b]][inv[a]]][inv[b]]
 def powr(a,r):
  ans=e
  for _ in range(r):ans=tab[ans][a]
  return ans
 def generate(gs):
  s={e};q=[e]
  for a in q:
   for b in gs:
    c=tab[a][b]
    if c not in s:s.add(c);q.append(c)
  return s
 def invariant(a,b):
  K=allH[comm(a,b)]
  assert K[1*5+3]==1
  return (K[4]+K[3]*K[9])%2
 X=ix[matrix(1,0,0,0,0,0,0,0)];Y=[ix[matrix(0,1,0,0,0,0,t,0)] for t in (0,1)]
 assert [len(generate([X,y])) for y in Y]==[256,256]
 assert [invariant(X,y) for y in Y]==[0,1]
 pairs=[(i,j) for i,a in enumerate(allH) for j,b in enumerate(allH) if (a[1]*b[13]+b[1]*a[13])%2==1]
 assert len(pairs)==24576
 # H/Phi(H)=F2^2: explicit generation of every candidate makes this check self-contained.
 assert all(len(generate([a,b]))==256 for a,b in pairs)
 count=Counter(invariant(a,b) for a,b in pairs)
 # Test every odd power in each peripheral coordinate, and all signed permutations.
 pp={i:[powr(i,r) for r in (1,3,5,7)] for i in range(256)}
 tests=0
 for a,b in pairs:
  z=inv[tab[a][b]];T=[a,b,z];v=invariant(a,b)
  for perm in permutations(range(3)):
   inversions=sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
   U=[T[k] if inversions%2==0 else inv[T[k]] for k in perm]
   assert invariant(U[0],U[1])==v;tests+=1
  for i,j in [(0,1),(1,2),(0,2)]:
   for ai in pp[T[i]]:
    for bj in pp[T[j]]:
     U=T.copy();U[i]=ai;U[j]=bj
     if (i,j)==(0,1):U[2]=inv[tab[U[0]][U[1]]]
     if (i,j)==(1,2):U[0]=inv[tab[U[1]][U[2]]]
     if (i,j)==(0,2):U[1]=tab[inv[U[0]]][inv[U[2]]]
     assert invariant(U[0],U[1])==v;tests+=1
 return dict(order=256,generating_pairs=len(pairs),invariant_counts=dict(count),operation_tests=tests,witness_values=[0,1])

def poly25():
 p=5
 def aff(A,b):return tuple(list(A[0])+[b[0]]+list(A[1])+[b[1]]+list(A[2])+[b[2]]+[0,0,0,1])
 gens=[aff([[-1,1,1],[0,1,0],[0,0,1]],[1,0,0]),aff([[0,1,0],[1,0,0],[0,0,1]],[0,0,0]),aff([[1,0,0],[0,0,1],[0,1,0]],[0,0,0])]
 gens=[tuple(x%p for x in a) for a in gens];G=closure(gens,p,4)
 def action(g,v):
  w=tuple(v)+(1,)
  return tuple(sum(g[i*4+j]*w[j] for j in range(4))%p for i in range(3))
 origin=(0,0,0);baseL={(t,0,0) for t in range(p)};baseP={(u,v,0) for u,v in product(range(p),repeat=2)}
 V={action(g,origin) for g in G};E={frozenset(action(g,v) for v in baseL) for g in G};F={frozenset(action(g,v) for v in baseP) for g in G}
 flags=[(v,e,f) for e in E for v in V if v in e for f in F if e<=f]
 assert (len(V),len(E),len(F),len(G),len(flags))==(25,75,25,300,300)
 assert all(len(V&e)==2 and sum(e<=f for f in F)==2 for e in E)
 assert all(sum(v in e and e<=f for e in E)==2 for v in V for f in F if v in f)
 es=[e for e in E if origin in e];fs=[f for f in F if origin in f]
 adj={('e',i):{('f',j) for j,f in enumerate(fs) if e<=f} for i,e in enumerate(es)}
 adj.update({('f',j):{('e',i) for i,e in enumerate(es) if e<=f} for j,f in enumerate(fs)})
 remaining=set(adj);sizes=[]
 while remaining:
  s=remaining.pop();comp={s};q=[s]
  for v in q:
   for w in adj[v]-comp:comp.add(w);remaining.discard(w);q.append(w)
  sizes.append(len(comp))
 assert sorted(sizes)==[6,6]
 stab=sum(action(g,origin)==origin for g in G);P=closure(gens[1:],p,4)
 assert(stab,len(P))==(12,6)
 return dict(vertices=len(V),lines=len(E),planes=len(F),group=len(G),flags=len(flags),vertex_stabilizer=stab,parabolic=len(P),residue_components=sorted(sizes))

if __name__=='__main__':
 out={'256_obstruction':obstruction256(),'25_vertex_model':poly25()}
 path=Path(__file__).with_name('middle_finite_checks.json');path.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
