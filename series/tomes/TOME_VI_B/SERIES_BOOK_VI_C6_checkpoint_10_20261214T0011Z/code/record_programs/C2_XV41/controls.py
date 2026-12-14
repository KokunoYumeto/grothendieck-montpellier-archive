"""Finite controls for change of tests, including wrong orders. No set-theory assertion is computed."""
import itertools as it
from collections import Counter
def lattice(top,le,join,meet):
 objs=range(top+1);ar=set((x,y) for x in objs for y in objs if le(x,y));ids={(a,a)for a in objs}
 non=sorted(ar-ids)
 lift=lambda i,p:not(le(i[0],p[0]) and le(i[1],p[1])) or le(i[1],p[0])
 left=lambda S:{i for i in ar if all(lift(i,p)for p in S)}
 right=lambda S:{p for p in ar if all(lift(i,p)for i in S)}
 def factor(F,G,p):
  return next((z for z in objs if (p[0],z)in F and (z,p[1])in G),None)
 def pairs():
  done=set()
  for t in it.product([0,1],repeat=len(non)):
   g=frozenset(right([i for i,b in zip(non,t)if b]));f=left(g)
   if g in done:continue
   done.add(g)
   R={p:(factor(f,g,p),p[1])for p in ar}
   if all(r[0]!=None for r in R.values()):
    # In a poset the middle object in an orthogonal factorization is unique.
    assert all(all(le(a,b)for a,b in zip(R[i],R[j])) for i,j in it.product(ar,repeat=2)if all(le(a,b)for a,b in zip(i,j)))
    yield f,g,R
 systems=list(pairs());stats=Counter()
 for (C,R,r),(T,F,s) in it.product(systems,repeat=2):
  W={p for p in ar if factor(T,R,p)!=None}
  if any(len([(i,j)for i,j in [(a,b),(b,c),(a,c)]if (i,j)in W])==2 for a,b in ar for x,c in ar if b==x):continue
  if C&W!=T or F&W!=R:continue
  stats['models']+=1
  assert {p for p in ar if s[p]in R}==W
  def intrinsic(weak,op,order):
   return {f for f in ar if all((op(f[1],x),op(f[1],y))in W for x,y in weak if order(f[0],x))}
  P=intrinsic(W,join,le)
  assert P==intrinsic(R,join,le)
  assert P=={f for f in ar if all((join(f[1],r[x,y][0]),join(f[1],y)) in W for x,y in ar if le(f[0],x))}
  Q={f for f in ar if all((meet(f[0],x),meet(f[0],y))in W for x,y in W if le(y,f[1]))}
  L={f for f in ar if all((x,join(x,f[1]))in W for x in objs if le(f[0],x))}
  U={f for f in ar if all((meet(x,f[0]),x)in W for x in objs if le(x,f[1]))}
  assert L <= P&W and U <= Q&W
  stats['strict left']+=int(L!=P&W)
  stats['strict right']+=int(U!=Q&W)
  if C<=P:assert L==W&P
  if F<=Q:assert U==W&Q
  stats['bad restriction']+=int(any((meet(x,b),meet(y,b))not in W for x,y in W for b in objs if le(b,y)))
  stats['bad extension']+=int(any((join(x,b),join(y,b))not in W for x,y in W for b in objs if le(x,b)))
  stats['wrong cell order']+=int(P!=intrinsic(T,join,le))
 print(top+1,len(ar),len(systems),sorted(stats.items()))
 return stats
lattice(3,lambda a,b:a<=b,max,min)
c=lattice(3,lambda a,b:(a|b)==b,lambda a,b:a|b,lambda a,b:a&b)
assert min(c[k] for k in ['bad restriction','bad extension','strict left','strict right','wrong cell order'])>0
# Cohomology of the double cone as a nerve. A 2-cocycle on the pair
# relative to the first cone assigns x(g) to (g,new sink).
# Its coboundary on (g,h,sink) is x(h)-x(hg)+x(g).
for n in range(2,8):
 for m in [2,3,4]:
  chars=[a for a in range(m)if (a*n)%m==0]
  solutions=[x for x in it.product(range(m),repeat=n) if x[0]==0 and all((x[g]+x[h]-x[(g+h)%n])%m==0 for g in range(n)for h in range(n))]
  assert [x[1]for x in solutions]==chars
  assert all(len(set((x[g],(x[1]*g)%m)))==1 for x in solutions for g in range(n))
  if n==m:assert any(x[1] for x in solutions)
  if (n,m)==(2,3):assert not any(x[1] for x in solutions)
print('Relative nerve: 18 cyclic coefficient pairs, both outcomes.')
