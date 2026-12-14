"""Strict pullback and under-comma tests for endpoints, split presheaves and fork.
11 December 2026 UTC. GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution),
SERIES_BOOK_VI_C2, TOME_VI_B, blind31. Python standard library only.
"""
import collections,itertools as it,json
from pathlib import Path
from odd import closure,poset
def obj(L):return {a for a,b in L if a==b}
def sub(P,A):return {(a,b) for a,b in P if a in A and b in A}
def init(P):return {a for a in obj(P) if all((a,b) in P for b in obj(P))}
def under(P,p,b,B):
 return sub(P,{a for a in obj(P) if (b,p[a]) in B})
def fibre(P,p,b):return sub(P,{a for a in obj(P) if p[a]==b})
def pull(P,p,T,t):
 return {((x,y),(u,v)) for x,u in P for y,v in T if p[x]==t[y] and p[u]==t[v]}
def fun(F,A,B):return set(F)==obj(A) and all((F[a],F[b]) in B for a,b in A)
def posets(n):
 L=list(it.combinations(range(n),2))
 for x in it.product((-1,0,1),repeat=len(L)):
  r={v if u==1 else v[::-1] for u,v in zip(x,L) if u}
  r.update((i,i) for i in range(n))
  if closure(range(n),r)==r and poset(r):yield r
def fibres_over_fork():
 S=closure(range(2),[(0,1)]);ident={0:0,1:1}
 E=closure('abc',[('a','b'),('a','c')]);p={'a':0,'b':0,'c':1}
 r={0:'a',1:'c'}
 assert fun(p,E,S) and fun(r,S,E) and all(p[r[b]]==b for b in ident)
 assert all((r[p[b]],b) in E for b in p)
 assert not any((s,t) in E and p[t]==1 for s in ['b'] for t in p)
 # Point 1 to interval: fine equivalence, with contractible undercategories.
 B1={(1,1)}
 for j in ident:
  assert init(under(B1,ident,j,S)) and init(under(S,ident,j,S))
 # Intrinsicity fails for *both* endpoint changes of base, using the opposite point.
 for j in ident:
  assert init(fibre(S,ident,j)) and not fibre({(1-j,1-j)},ident,j)
 # Strict product with the smooth object point 0, before/after replacing point 1.
 B0={(0,0)}
 assert not pull(B0,ident,B1,ident)
 assert init(pull(B0,ident,S,ident))=={(0,0)}
 # Left extension of a point from j under presheaf convention at 0 and 1.
 lan={j:[len(obj(under({(j,j)},ident,i,S))) for i in ident] for j in ident}
 assert lan=={0:[1,0],1:[1,1]}
 # Pullback of {1} -> S along the fork, fiber categories written as posets.
 lhs=pull(B1,ident,E,p);rhs=pull(S,ident,E,p)
 assert init(lhs) and init(rhs)
 commas={j:[len(obj(under(A,{a:a[1] for a in obj(A)},j,E))) for A in (lhs,rhs)] for j in p}
 assert commas=={'a':[1,3],'b':[0,1],'c':[1,1]}
 # Test every monotone map to [1] from every labelled poset up to size four.
 tests=collections.Counter();pull_verts=0;pull_edges=0
 for n in range(5):
  for T in posets(n):
   for vals in it.product(range(2),repeat=n):
    t=dict(enumerate(vals))
    if not fun(t,T,S): continue
    tests[n]+=1
    P=pull(E,p,T,t)
    proj={a:a[1] for a in obj(P)}
    sect={j:(r[t[j]],j) for j in t}
    assert fun(proj,P,T) and fun(sect,T,P)
    assert all(proj[sect[j]]==j for j in t)
    assert all((sect[proj[a]],a) in P for a in obj(P))
    # The components are vertical and automatically natural in a poset.
    assert all(proj[sect[proj[a]]]==proj[a] for a in obj(P))
    pull_verts+=len(obj(P));pull_edges+=len(P)
 assert tests[0]==1 and tests[1]==2
 return dict(under_comma_sizes=commas,extension_profile=lan,tests=dict(tests),total_tests=sum(tests.values()),pullback_vertices=pull_verts,pullback_arrows=pull_edges)
def finite_presheaves():
 # Enumerate presheaves of finite sets 1->0 up to three elements per end.
 # Its category of elements is exactly the split fibration. Components are over A_0.
 def objs():
  for a,b in it.product(range(4),repeat=2):
   for h in it.product(range(a),repeat=b):yield a,b,h
 def maps(a,b):return it.product(range(b),repeat=a)
 count=0;weak=0;bad_at_one=0
 for (a,b,h),(u,v,k) in it.product(objs(),repeat=2):
  for g,f in it.product(maps(a,u),maps(b,v)):
   if any(g[h[j]]!=k[f[j]] for j in range(b)):continue
   count+=1
   if len(set(g))==a==u:
    weak+=1
    if len(set(f))!=b or b!=v:bad_at_one+=1
 assert bad_at_one>0
 return dict(presheaf_objects=len(list(objs())),actual_maps=count,total_weak_maps=weak,failures_of_total_preservation_at_1=bad_at_one)
def cartesian_symmetry():
 # Thin category with a and b isomorphic and both mapping to c.
 A=closure('abc',{('a','b'),('b','a'),('a','c')})
 p={'a':0,'b':0,'c':1};sw={'a':'b','b':'a','c':'c'}
 assert fun(sw,A,A) and all(sw[sw[i]]==i and p[sw[i]]==p[i] for i in p)
 lifts=[x for x in p if p[x]==0 and (x,'c') in A and all((y,x) in A for y in p if p[y]==0 and (y,'c') in A)]
 assert len(lifts)==2 and all(sw[x]!=x for x in lifts) and sw['c']=='c'
 return dict(cartesian_lifts=len(lifts),swap_fixed_lifts=0)
if __name__=='__main__':
 out={**fibres_over_fork(),**finite_presheaves(),**cartesian_symmetry()}
 print(json.dumps(out,indent=2))
 Path(__file__).with_name('intervals.json').write_text(json.dumps(out,indent=2)+'\n')
