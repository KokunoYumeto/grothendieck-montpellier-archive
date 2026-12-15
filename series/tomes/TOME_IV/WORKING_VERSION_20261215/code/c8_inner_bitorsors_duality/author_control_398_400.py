#!/usr/bin/env python3
"""Independent exact control: partial sections and six-set matchings only."""
from itertools import combinations,permutations
from collections import deque
from pathlib import Path
from datetime import datetime,timezone
import json

def compose(p,q):return tuple(p[q[i]] for i in range(len(p)))
def group(gens,n):
 ident=tuple(range(n));out={ident};todo=deque([ident])
 while todo:
  p=todo.popleft()
  for q in gens:
   r=compose(q,p)
   if r not in out:out.add(r);todo.append(r)
 return out

def matchings(vertices):
 vertices=tuple(vertices)
 if not vertices:return [frozenset()]
 a=vertices[0];out=[]
 for b in vertices[1:]:
  rest=tuple(x for x in vertices if x not in (a,b))
  out += [m|{frozenset((a,b))} for m in matchings(rest)]
 return out

def sixset():
 A=tuple(range(6));D=list(map(frozenset,combinations(A,2)));M=matchings(A)
 P=[frozenset(c) for c in combinations(range(15),5) if len(set().union(*(M[i] for i in c)))==15]
 assert len(M)==15 and len(P)==6
 f={i:frozenset(j for j,p in enumerate(P) if i in p) for i in range(15)}
 assert set(f.values())==set(D) and all(len(x)==2 for x in f.values())
 for i,j in combinations(range(15),2):
  assert bool(M[i]&M[j])==(not bool(f[i]&f[j]))
 s={d:frozenset(f[i] for i,m in enumerate(M) if d in m) for d in D}
 assert set(s.values())==set(M)
 pidx={p:i for i,p in enumerate(P)};midx={m:i for i,m in enumerate(M)}
 double={a:frozenset(midx[s[d]] for d in D if a in d) for a in A}
 assert set(double.values())==set(P)
 natural_checks=0
 for perm in permutations(A):
  imageD={d:frozenset(perm[a] for a in d) for d in D}
  imageM={i:midx[frozenset(imageD[d] for d in m)] for i,m in enumerate(M)}
  imageP={i:pidx[frozenset(imageM[j] for j in p)] for i,p in enumerate(P)}
  assert all(f[imageM[i]]==frozenset(imageP[j] for j in f[i]) for i in range(15))
  imageM2={i:midx[frozenset(frozenset(imageP[a] for a in d) for d in m)] for i,m in enumerate(M)}
  assert all(double[perm[a]]==frozenset(imageM2[i] for i in double[a]) for a in A)
  natural_checks+=1
 swap=(1,0,2,3,4,5)
 mi={i:midx[frozenset(frozenset(swap[a] for a in d) for d in m)] for i,m in enumerate(M)}
 pi=tuple(pidx[frozenset(mi[j] for j in p)] for p in P)
 assert not any(i==pi[i] for i in range(6))
 def sm(m):return [''.join(str(a+1) for a in sorted(d)) for d in sorted(m,key=lambda d:tuple(sorted(d)))]
 return {'duads':15,'synthemes':15,'pentads':6,'each_syntheme_pentad_fibre':2,'all_bijection_naturality_checks':natural_checks,'pentad_table':[[sm(M[i]) for i in sorted(p)] for p in P],'transposition_on_pentads':pi,'double_pentad_map':{str(a+1):pidx[double[a]] for a in A}}

def partial_sections():
 lab=[(t,a,b) for t in range(3) for a in range(3) for b in range(3)];idx={v:i for i,v in enumerate(lab)}
 def coordinates(v):
  t,a,b=v
  return ({0:a,1:b} if t==0 else {0:a,2:b} if t==1 else {1:a,2:b})
 def adjacent(v,w):
  if v==w:return False
  cv,cw=coordinates(v),coordinates(w);shared=set(cv)&set(cw)
  if v[0]==w[0]:return all(cv[k]!=cw[k] for k in shared)
  return all(cv[k]==cw[k] for k in shared)
 adj=[{j for j,w in enumerate(lab) if adjacent(v,w)} for v in lab]
 X=set(range(9));outside=set(range(9,27))
 fam=[]
 for sign in (1,-1):
  gs=[]
  for t in range(3):
   phi=lambda a,sg=sign,tr=t:(sg*a+tr)%3
   inv=lambda b,sg=sign,tr=t:(sg*(b-tr))%3
   p=[]
   for kind,a,b in lab:
    p.append(idx[(0,inv(b),phi(a))] if kind==0 else idx[(2,phi(a),b)] if kind==1 else idx[(1,inv(a),b)])
   p=tuple(p);T={idx[(0,a,phi(a))] for a in range(3)}
   assert {i for i in range(27) if p[i]==i}==T
   assert all({p[j] for j in adj[i]}==adj[p[i]] for i in range(27))
   for v in outside|X-T:
    near=adj[v]&T;assert len(near)==1
    w=next(iter(near));assert adj[v]&adj[w]=={p[v]}
   gs.append(p)
  pi=compose(gs[0],gs[1]);ident=tuple(range(27))
  assert pi==compose(gs[1],gs[2])==compose(gs[2],gs[0])
  assert compose(compose(pi,pi),pi)==ident
  assert compose(compose(gs[0],gs[1]),gs[2])==gs[1]
  fam.append((gs,group(gs,27)))
 GI,GJ=fam[0][1],fam[1][1]
 assert len(GI)==len(GJ)==6 and len(GI&GJ)==1
 assert all(compose(g,h)==compose(h,g) for g in GI for h in GJ)
 fibres=[]
 for c in range(3):
  F={idx[(k,a,c)] for k in (1,2) for a in range(3)};fibres.append(sorted(F))
  assert all({g[x] for g in GI}==F=={h[x] for h in GJ} for x in F)
  assert all(len(adj[x]&F)==3 for x in F)
  assert all(len(adj[x]&(X|F))==6 for x in X|F)
 return {'vertices':27,'family_group_orders':[6,6],'product_order':36,'common_orbits':fibres,'orbits_are_regular_for_both_factors':True,'orbit_graph':'K3,3','envelope_degree':6,'all_six_canonical_involutions_verified':True}

if __name__=='__main__':
 start=datetime.now(timezone.utc).isoformat()
 out={'started_utc':start,'partial_sections':partial_sections(),'six_set_duality':sixset(),'completed_utc':datetime.now(timezone.utc).isoformat()}
 p=Path(__file__).with_suffix('.json');p.write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps({'started_utc':start,'completed_utc':out['completed_utc'],'file':str(p),'summary':{'inner_groups':[6,6],'common_orbits':3,'synthemes':15,'pentads':6,'naturality_checks':720}},indent=2))
