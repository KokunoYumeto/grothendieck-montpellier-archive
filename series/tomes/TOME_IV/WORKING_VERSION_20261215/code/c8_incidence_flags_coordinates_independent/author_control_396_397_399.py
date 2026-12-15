#!/usr/bin/env python3
"""New exact control using only the author's fixed definition-based utilities."""
from pathlib import Path
from itertools import combinations
from datetime import datetime,timezone
from collections import Counter
import json
from author_control_391_395 import graph_data,triangles,symmetry,closure,compose,grid_images,dot

def chains(types,configs):
 out=[()]
 for t in types:
  out=[c+(x,) for c in out for x in configs[t] if not c or c[-1]<x]
 return out

def main():
 started=datetime.now(timezone.utc).isoformat();results={};orders={-1:6,0:72,1:720,2:51840}
 for kind,gamma,q in [('triangle',-1,0),('grid',0,1),('kneser',1,2),('cubic',2,4)]:
  labels,adj,gens,vec=graph_data(kind);n=len(labels);full=closure(gens,n);ts=triangles(adj);sig=[symmetry(t,adj) for t in ts]
  configs={-1:[frozenset(t) for t in ts]}
  if gamma>=0:configs[0]=grid_images(ts,sig,adj)
  if gamma==1:configs[1]=[frozenset(range(n))]
  if gamma==2:
   base=frozenset(i for i,x in enumerate(labels) if x.startswith('L'))
   configs[1]=sorted({frozenset(g[x] for x in base) for g in full},key=lambda s:tuple(sorted(s)))
   assert len(configs[1])==36
   configs[2]=[frozenset(range(n))]
  counts={};stabs={}
  for beta,sets in configs.items():
   x=sets[0];pw=sum(all(g[v]==v for v in x) for g in full);sw=sum(frozenset(g[v] for v in x)==x for g in full)
   counts[str(beta)]={'images':len(sets),'labelled_embeddings':orders[beta]*len(sets)}
   stabs[str(beta)]={'pointwise':pw,'setwise':sw}
   assert len(full)//pw==orders[beta]*len(sets)
   assert len(full)//sw==len(sets)
  flags=[]
  lower=list(range(-1,gamma))
  for mask in range(1<<len(lower)):
   types=[lower[i] for i in range(len(lower)) if mask>>i&1]+[gamma]
   flags_all=chains(types,configs);representative=min(flags_all,key=lambda c:tuple(tuple(sorted(s)) for s in c))
   stab=sum(all(frozenset(g[v] for v in x)==x for x in representative) for g in full)
   assert len(full)//stab==len(flags_all)
   flags.append({'types':types,'count':len(flags_all),'stabilizer':stab,'representative':[sorted(x) for x in representative]})
  binary=[]
  if q:
   for a in range(n):
    ls=[i for i,t in enumerate(ts) if a in t];pairs=[tuple(sorted(set(ts[i])-{a})) for i in ls];m=len(ls)
    Y=[x for x in range(n) if x!=a and x not in adj[a]]
    phi={y:tuple(0 if z[0] in adj[y] else 1 for z in pairs) for y in Y}
    assert all(sum(x in adj[y] for x in pair)==1 for y in Y for pair in pairs)
    kernel=[];u_kernel=[];images=set();perms=[]
    for mask in range(1<<m):
     p=tuple(range(n));parity=mask.bit_count()%2;u=mask^(((1<<m)-1) if parity else 0)
     for i in range(m):
      if mask>>i&1:p=compose(sig[ls[i]],p)
     perms.append(p);images.add(u)
     if p==tuple(range(n)):kernel.append(mask)
     if u==0:u_kernel.append(mask)
     for y in Y:
      assert phi[p[y]]==tuple(v^((u>>i)&1) for i,v in enumerate(phi[y]))
    fibres=Counter(phi.values())
    expected_kernel=([0,(1<<m)-1] if q==4 else [0])
    assert kernel==expected_kernel
    assert u_kernel==([0] if q==1 else [0,(1<<m)-1])
    assert sorted(fibres.values())==([2]*4 if q==2 else [1]*(4*q))
    assert len(set(perms))=={1:4,2:8,4:16}[q]
    binary.append({'point':a,'I_size':m,'graph_kernel':kernel,'coordinate_kernel':u_kernel,'phi_image_size':len(fibres),'phi_fibre_sizes':sorted(fibres.values()),'graph_image_order':len(set(perms)),'coordinate_image_order':len(images),'parities':sorted({sum(v)%2 for v in phi.values()})})
  rec={'parameter':q,'vertices':n,'full_group_order':len(full),'counts':counts,'stabilizers':stabs,'strict_flag_types':flags,'binary_every_point':binary}
  if gamma==2:
   T=frozenset(labels.index(x) for x in ('L12','L34','L56'));roots=[]
   for i,j in combinations(range(6),2):
    x=[0]*7;x[i+1]=1;x[j+1]=-1;roots += [tuple(x),tuple(-v for v in x)]
   for abc in combinations(range(6),3):
    x=[1]+[0]*6
    for a in abc:x[a+1]=-1
    roots += [tuple(x),tuple(-v for v in x)]
   r0=(2,-1,-1,-1,-1,-1,-1);roots += [r0,tuple(-v for v in r0)]
   R=[r for r in roots if all(dot(r,vec[i])==0 for i in T)];assert len(R)==24
   vi={v:i for i,v in enumerate(vec)}
   rg=[tuple(vi[tuple(x[j]+dot(x,r)*r[j] for j in range(7))] for x in vec) for r in R]
   K=closure(rg,n);pw={g for g in full if all(g[t]==t for t in T)}
   assert K==pw and len(K)==192
   rec['D4']={'orthogonal_roots':R,'root_group_order':192,'triangle_setwise_order':sum(frozenset(g[t] for t in T)==T for g in full),'pointwise_group_equals_root_group':True}
  results[kind]=rec
 out={'started_utc':started,'completed_utc':datetime.now(timezone.utc).isoformat(),'dependencies':'Own author_control_391_395.py fixed before all matching code; no other code imported.','results':results}
 path=Path(__file__).with_suffix('.json');path.write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps({'started_utc':started,'completed_utc':out['completed_utc'],'certificate':str(path),'summary':{k:{'counts':v['counts'],'flag_stabilizers':[(f['types'],f['stabilizer']) for f in v['strict_flag_types']]} for k,v in results.items()}},indent=2))
if __name__=='__main__':main()
