#!/usr/bin/env python3
"""Independent 3x5 checks. Imports only general exact helpers from my own 3x4 checker."""
from __future__ import annotations
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from functools import lru_cache
from math import gcd,lcm,comb
from pathlib import Path
import argparse,json,importlib.util
import numpy as np
_spec=importlib.util.spec_from_file_location('own34',Path(__file__).with_name('three_by_four_independent_check.py'))
_helper=importlib.util.module_from_spec(_spec);_spec.loader.exec_module(_helper)
primitive=_helper.primitive
rref=_helper.rref
nullspace=_helper.nullspace
transpose=_helper.transpose
mm=_helper.mm
solve_equations=_helper.solve_equations
put=_helper.put
N=5;D=8;NC=N**N
ROWS=list(product(range(3),repeat=3))
COLS=list(product(range(N),repeat=N))
ACTORS=[(s,t) for s in ROWS for t in COLS]
INDEX={x:i for i,x in enumerate(ACTORS)}
IDENTITY=INDEX[(tuple(range(3)),tuple(range(N)))]
BAND={i for i,(s,t) in enumerate(ACTORS) if len(set(s))==len(set(t))==1}
aug=_helper.aug
RA=[aug(s) for s in ROWS];CA=[aug(t) for t in COLS]

def op_matrix(idx):
 r,t=RA[idx//NC],CA[idx%NC]
 c=[[0]*D for _ in range(D)]
 for j in range(N-1):
  for i in range(2):
   for h in range(N-1):c[2*j+i][2*h+i]+=t[h][j]
   for h in range(2):c[2*j+i][2*j+h]-=r[h][i]
 return c
OPS=np.array([op_matrix(i) for i in range(len(ACTORS))],dtype=np.int64)

@lru_cache(None)
def mul(a,b):
 s,t=ACTORS[a];u,v=ACTORS[b]
 return INDEX[(tuple(s[u[i]] for i in range(3)),tuple(v[t[j]] for j in range(N)))]

def form_transform(form,p,q):
 ap=aug(tuple(p.index(i) for i in range(3)))
 aq=transpose(aug(tuple(q.index(i) for i in range(N))))
 return rref([sum(mm(mm(aq,[f[2*j:2*j+2] for j in range(N-1)]),ap),[]) for f in form],D)

def hull(form):
 f=np.array([primitive(x) for x in form],dtype=np.int64)
 return [int(i) for i in np.flatnonzero(np.all(OPS@f.T==0,axis=(1,2)))]

def balanced(actors,known_form=None):
 basis=()
 target=D-len(known_form) if known_form is not None else D
 if target==0:return known_form
 for a in actors:
  if not np.any(OPS[a]):continue
  basis=rref(list(basis)+OPS[a].tolist(),D)
  if len(basis)==target:break
 result=rref(nullspace(basis,D),D)
 if known_form is not None and len(basis)==target:assert result==known_form
 return result

def alpha(f,a,b):
 j=ACTORS[a][1][0];i=ACTORS[b][0][0]
 return f[2*(j-1)+i-1] if i and j else 0

def obstruction(a,forms):
 seen={};powers=[];x=IDENTITY
 while x not in seen:
  seen[x]=len(powers);powers.append(x);x=mul(x,a)
 start=seen[x];period=len(powers)-start
 def pw(n):
  return powers[n] if n<len(powers) else powers[start+(n-start)%period]
 n=((start+period-1)//period)*period;e=pw(n);g=pw(n+1);group=[e]
 for _ in range(1,period):group.append(mul(group[-1],g))
 assert mul(group[-1],g)==e
 residues=[int(sum(alpha(f,h,g) for h in group))%period for f in forms]
 return dict(period=period,identity=e,generator=g,residues=residues)

def egcd(a,b):
 if b==0:return (abs(a),1 if a>=0 else -1,0)
 g,x,y=egcd(b,a%b)
 return g,y,x-(a//b)*y

def integral_basis(form):
 if len(form)==1:return [primitive(form[0])]
 assert len(form)==2
 f,g=form;B=[[1,0],[0,1]]
 for j in range(D):
  x=f[j]*B[0][0]+g[j]*B[1][0]
  y=f[j]*B[0][1]+g[j]*B[1][1]
  den=lcm(x.denominator,y.denominator);a=int(x*den);b=int(y*den)
  if not a and not b:continue
  t,u,v=egcd(a,b);index=den//gcd(den,t)
  T=[[u*index,b//t],[v*index,-a//t]]
  B=mm(B,T)
 out=[[f[j]*B[0][i]+g[j]*B[1][i] for j in range(D)] for i in range(2)]
 assert all(x.denominator==1 for row in out for x in row)
 out=[[int(x) for x in row] for row in out]
 assert gcd(*(abs(out[0][i]*out[1][j]-out[0][j]*out[1][i]) for i,j in combinations(range(D),2)))==1
 return out

def rank_one_forms(form):
 if len(form)==1:
  f=form[0]
  return [primitive(f)] if all(f[2*j]*f[2*k+1]-f[2*j+1]*f[2*k]==0 for j,k in combinations(range(N-1),2)) else []
 import sympy as sp
 f,g=form;z=sp.Symbol('z');ps=[]
 for j,k in combinations(range(N-1),2):
  def ent(i):return sp.Rational(f[i].numerator,f[i].denominator)+z*sp.Rational(g[i].numerator,g[i].denominator)
  ps.append(sp.Poly(ent(2*j)*ent(2*k+1)-ent(2*j+1)*ent(2*k),z,domain=sp.QQ))
 nz=[p for p in ps if not p.is_zero]
 if not nz:return [primitive(f),primitive(g)]
 c=nz[0]
 for p in nz[1:]:c=sp.gcd(c,p)
 out=[primitive([x+Q(int(r.p),int(r.q))*y for x,y in zip(f,g)]) for r in sp.polys.polytools.ground_roots(c)]
 if all(g[2*j]*g[2*k+1]-g[2*j+1]*g[2*k]==0 for j,k in combinations(range(N-1),2)):out.append(primitive(g))
 return out

def column_classes(form):
 points=[tuple(Q(0) for _ in range(2*len(form)))]
 points += [tuple(x for f in form for x in f[2*j:2*j+2]) for j in range(N-1)]
 groups={}
 for j,p in enumerate(points):groups.setdefault(p,[]).append(j)
 return list(groups.values())

def cup_equations(allowed,forms):
 xs=[a for a in allowed if a not in BAND and a!=IDENTITY]
 where={a:i for i,a in enumerate(xs)};aset=set(allowed)
 prods=[(i,i) for i in range(len(forms))]+list(combinations(range(len(forms)),2))
 eq=[]
 for a,b in product(xs,repeat=2):
  c=mul(a,b)
  if c not in aset:continue
  ia,ib=where[a],where[b];ta=CA[a%NC];sb=RA[b//NC]
  da=ACTORS[a][0][0];db=ACTORS[b][1][0]
  for j in range(N-1):
   for i in range(2):
    row={}
    for h in range(N-1):put(row,D*ib+2*h+i,ta[h][j])
    if c in where:put(row,D*where[c]+2*j+i,-1)
    for h in range(2):put(row,D*ia+2*j+h,sb[h][i])
    vals=[(forms[r][2*j+da-1] if da else 0)*(forms[s][2*(db-1)+i] if db else 0) for r,s in prods]
    if c in BAND:
     cr,cc=ACTORS[c][0][0],ACTORS[c][1][0]
     vals=[x-(forms[r][2*j+cr-1] if cr else 0)*(forms[s][2*(cc-1)+i] if cc else 0) for x,(r,s) in zip(vals,prods)]
    eq.append((row,vals))
 return xs,prods,eq

def inspect(name,f,do_cups=True):
 h=hull(f);assert balanced(h,f)==f
 rec={'name':name,'dimension':len(f),'hull_order':len(h),'hull_actors':h}
 if len(f)>2:return rec
 ib=integral_basis(f);one=rank_one_forms(f);classes=column_classes(f)
 rec.update(integral_basis=ib,rank_one_forms=one,rank_one_span_dimension=len(one),column_classes=classes)
 if len(classes)<5 or len(one)==len(f):
  rec['disposition']='column_quotient' if len(classes)<5 else 'rank_one_basis'
  return rec
 obs={a:obstruction(a,ib) for a in h};allowed=[a for a in h if not any(obs[a]['residues'])]
 rem=balanced(allowed,f)
 rec.update(allowed_actors=allowed,allowed_order=len(allowed),
            forbidden={str(a):v for a,v in obs.items() if any(v['residues'])},
            remaining_balanced_basis=[[str(y) for y in x] for x in rem])
 if len(rem)>len(f):rec['disposition']='excluded_by_dimension';return rec
 if do_cups:
  xs,pr,eq=cup_equations(allowed,ib);sol=solve_equations(eq,D*len(xs),len(pr))
  rec.update(cup_outside_actors=xs,cup_products=pr,admissible_equations=len(eq),cup_primitives=sol)
  rec['disposition']='cup_primitives' if sol is not None else 'remaining_hull'
 return rec

def main():
 p=argparse.ArgumentParser()
 p.add_argument('--definitions',type=Path,required=True)
 p.add_argument('--output',type=Path,required=True)
 p.add_argument('--stage',choices=['geometry','cups','exceptions'],default='cups')
 args=p.parse_args()
 if args.stage=='exceptions':
  inp=json.loads((args.definitions/'three_by_five_exceptional_definitions.json').read_text())['hulls']
  out={'exceptional_hulls':[]}
  for x in inp:
   f=rref(x['forms'],D);rec=inspect(x['name'],f)
   supplied=[INDEX[(tuple(s),tuple(t))] for s,t in x['actors']]
   assert set(supplied)==set(rec['hull_actors'])
   for i,a in enumerate(supplied):
    for j,b in enumerate(supplied):assert supplied[x['multiplication'][i][j]]==mul(a,b)
   rec['neutral_actor_index_to_global_index']=supplied
   out['exceptional_hulls'].append(rec)
   print(x['name'],'dim',len(f),'hull',rec['hull_order'],'allowed',rec.get('allowed_order'),'disposition',rec.get('disposition'),flush=True)
   args.output.write_text(json.dumps(out,separators=(',',':'))+'\n')
 else:
  inp=json.loads((args.definitions/'three_by_five_neutral_spaces.json').read_text())['candidate_form_spaces']
  out={'spaces':[],'actor_count':len(ACTORS)}
  for x in inp:
   f=rref([[Q(c) for c in row] for row in x['row_major_forms']],D)
   rec=inspect(x['name'],f,args.stage=='cups')
   out['spaces'].append(rec)
   print(x['name'],'dim',len(f),'hull',rec['hull_order'],'allowed',rec.get('allowed_order'),'disposition',rec.get('disposition'),flush=True)
   args.output.write_text(json.dumps(out,separators=(',',':'))+'\n')
 print('Saved',args.output,flush=True)
if __name__=='__main__':main()

