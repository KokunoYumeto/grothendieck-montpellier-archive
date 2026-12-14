"""Finite consistency checks for the obstruction, not proofs of the infinite claims."""
import math, itertools
from sympy import Matrix,ZZ
from sympy.matrices.normalforms import smith_normal_form
from datetime import datetime,timezone
print(datetime.now(timezone.utc).isoformat())
for central in [True,False]:
 ntests=0
 for p,d in itertools.product([2,3,5,7,11,13],range(1,10)):
  # successive roots of a commutator (or control, of a primitive generator x)
  # columns x,y,c1,..,cd. Rank d presentation for their abelianization.
  relations=[]
  for i in range(d):
   rel=[0]*(d+2);rel[2+i]=p
   if i:rel[1+i]=-1
   elif not central:rel[0]=-1
   relations.append(rel)
  diag=[abs(e) for e in smith_normal_form(Matrix(relations),domain=ZZ).diagonal()]
  assert diag==[1]*(d-1)+[p**d if central else 1]
  ntests+=1
 print('roots of',('commutator' if central else 'one free generator, control'),ntests,'Smith checks pass')
def grid(h,w,a,b):
 edges=set();verts=set()
 for x in range(0,w*a+1,a):
  for y in range(h*b):
   edges.add(((x,y),(x,y+1)))
 for y in range(0,h*b+1,b):
  for x in range(w*a):
   edges.add(((x,y),(x+1,y)))
 for s,t in edges:verts.update((s,t))
 return verts,edges
def tree_edges(vertices,edges,initial=()):
 parent={x:x for x in vertices}
 def root(x):
  while x!=parent[x]:x=parent[x]
  return x
 tree=set()
 for s,t in itertools.chain(initial,sorted(edges)):
  if root(s)!=root(t):
   parent[root(s)]=root(t)
   tree.add((s,t))
 assert len(tree)==len(vertices)-1
 return tree
cases=0
for a,b,w,h in itertools.product(range(1,6),repeat=4):
 V,E=grid(h,w,a,b);U,F=grid(h*b,w*a,1,1)
 assert V<=U and E<=F
 T=tree_edges(V,E)
 S=tree_edges(U,F,sorted(T))
 assert S&E==T and E-T<=F-S
 assert len(E-T)==w*h and len(F-S)==a*b*w*h
 cases+=1
print('coarse/fine grid tree extensions',cases,'pass')
