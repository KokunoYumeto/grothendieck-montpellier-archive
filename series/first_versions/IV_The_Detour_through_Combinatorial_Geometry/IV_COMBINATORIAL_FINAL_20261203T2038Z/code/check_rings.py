"""Independent exact calculations for Book IV, 3 December 2026.
No external source data or libraries are required. Golden integers are pairs u+vt,
t^2=1-t. The checks regenerate nine matrix models and their unit-ideal tests.
"""
from collections import deque, Counter
from fractions import Fraction
from itertools import combinations
from math import gcd
import json
from pathlib import Path
O=(0,0); I=(1,0)
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def neg(a):return(-a[0],-a[1])
def sub(a,b):return add(a,neg(b))
def mul(a,b):return(a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1])
def sm(xs):
 r=O
 for x in xs:r=add(r,x)
 return r
def matmul(a,b):return tuple(tuple(sm(mul(a[i][k],b[k][j]) for k in range(4)) for j in range(4)) for i in range(4))
ID=tuple(tuple(I if i==j else O for j in range(4)) for i in range(4))
def vec(a,j):return tuple(r[j] for r in a)
def canonical(v):
 a=next(x for x in v if x!=O); u,w=a; n=u*u-u*w-w*w
 inv=(Fraction(u-w,n),Fraction(-w,n))
 return tuple(mul(x,inv) for x in v)
def wedge(u,v):return tuple(sub(mul(u[i],v[j]),mul(u[j],v[i])) for i,j in combinations(range(4),2))
PAIRS=list(combinations(range(4),2))
def triple(p,w):
 W=dict(zip(PAIRS,w));out=[]
 for i,j,k in combinations(range(4),3):out.append(add(sub(mul(p[i],W[j,k]),mul(p[j],W[i,k])),mul(p[k],W[i,j])))
 return out
def unit(fs,golden):
 if not golden:
  assert all(v==0 for u,v in fs)
  return abs(gcd(*(u for u,v in fs)))==1
 vv=list(fs)+[(v,u-v) for u,v in fs]
 return abs(gcd(*(a*d-b*c for (a,b),(c,d) in combinations(vv,2))))==1
def gen(a,b):
 one_b=add(I,b)
 return [(((-1,0),a,a,I),(O,I,O,O),(O,O,I,O),(O,O,O,I)),
 ((O,I,neg(one_b),O),(I,O,one_b,O),(O,O,I,O),(O,O,O,I)),
 ((I,O,O,O),(O,O,I,O),(O,I,O,O),(O,O,O,I))]
def check_model(name,a,b,golden,expected):
 gs=gen(a,b); group={ID:ID}; queue=deque([ID])
 while queue:
  m=queue.popleft()
  for g in gs:
   h=matmul(g,m)
   if h not in group:group[h]=matmul(group[m],g);queue.append(h)
  if len(group)>500:raise RuntimeError('Unexpected infinite group '+name)
 pts={};lines={};planes={}
 for m,iv in group.items():
  p=vec(m,3); w=wedge(vec(m,0),p); n=iv[2]
  pts[p]=p;lines[canonical(w)]=(w,vec(m,0),p);planes[canonical(n)]=n
 P=list(pts);L=list(lines.values());F=list(planes.values())
 tests=Counter(); incid={};bad=[]
 def test(fs,key):
  if any(f!=O for f in fs):
   tests[key]+=1
   if not unit(fs,golden):bad.append((key,fs))
   return False
  return True
 for X,key in [(P,'VV'),([l[0] for l in L],'EE'),(F,'FF')]:
  for x,y in combinations(X,2):
   fs=[sub(a,b) for a,b in zip(x,y)] if key=='VV' else [sub(mul(x[i],y[j]),mul(x[j],y[i])) for i,j in combinations(range(len(x)),2)]
   assert not test(fs,key)
 pl=[[test(triple(p,l[0]),'VE') for l in L] for p in P]
 pf=[[test([sm(mul(x,y) for x,y in zip(p,n))],'VF') for n in F] for p in P]
 lf=[[test([sm(mul(x,y) for x,y in zip(l[j],n)) for j in [1,2]],'EF') for n in F] for l in L]
 flags=[(i,j,k) for i in range(len(P)) for j in range(len(L)) if pl[i][j] for k in range(len(F)) if lf[j][k]]
 assert (len(P),len(L),len(F),len(group))==expected
 assert len(flags)==len(group)
 assert all(sum(pl[i][j] for i in range(len(P)))==2 for j in range(len(L)))
 assert all(sum(lf[j])==2 for j in range(len(L)))
 assert all(sum(pl[i][j] and lf[j][k] for j in range(len(L)))==2 for i in range(len(P)) for k in range(len(F)) if pf[i][k])
 def components(fs):
  remaining=set(fs); count=0
  while remaining:
   count+=1;todo=[remaining.pop()]
   while todo:
    x=todo.pop();near={y for y in remaining if sum(a!=b for a,b in zip(x,y))==1}
    remaining-=near;todo.extend(near)
  return count
 assert components(flags)==1
 vertex_residues=[components([f for f in flags if f[0]==i]) for i in range(len(P))]
 face_residues=[components([f for f in flags if f[2]==k]) for k in range(len(F))]
 assert set(vertex_residues)=={1} and set(face_residues)=={1}
 assert not bad,(name,bad[:1])
 return {'model':name,'vertices':len(P),'lines':len(L),'planes':len(F),'group':len(group),'flags':len(flags),'unit_tests':dict(tests),'total_unit_tests':sum(tests.values()),'flag_graph_connected':True,'vertex_and_face_residues_connected':True,'passed':True}
def main():
 t=(0,1);tp=(-1,-1);m=(-1,0);z=O
 cases=[('tetrahedron',m,m,False,(4,6,4,24)),('cube',z,m,False,(8,12,6,48)),('octahedron',m,z,False,(6,12,8,48)),('icosahedron',m,t,True,(12,30,20,120)),('dodecahedron',t,m,True,(20,30,12,120)),('great icosahedron',m,tp,True,(12,30,20,120)),('great stellated dodecahedron',tp,m,True,(20,30,12,120)),('small stellated dodecahedron',t,tp,True,(12,30,12,120)),('great dodecahedron',tp,t,True,(12,30,12,120))]
 result={'nine_models':[check_model(*c) for c in cases]}
 result['total_unit_tests']=sum(x['total_unit_tests'] for x in result['nine_models']);assert result['total_unit_tests']==9907
 levels=[]
 for N in range(3,62,2):
  roots=sum((u*u-1)%N==0 for u in range(N)); idems=sum((u*u-u)%N==0 for u in range(N)); C=sum((r*r+3*s*s-1)%N==0 for r in range(N) for s in range(N));J=sum(gcd(a,c,N)==1 for a in range(N) for c in range(N))
  assert idems==roots
  assert (C//(3*roots)==1)==(N in [3,5,7])
  levels.append({'N':N,'s':roots,'J2':J,'C':C,'edge_fibre':roots//2,'face_fibre':C//(3*roots)})
 result['odd_levels']=levels
 dest=Path(__file__).resolve().parents[1]/'audit/rings_exact_checks.json';dest.write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps({'models':9,'unit_ideal_tests':result['total_unit_tests'],'odd_levels':len(levels),'status':'PASS','output':str(dest)}))
if __name__=='__main__':main()
