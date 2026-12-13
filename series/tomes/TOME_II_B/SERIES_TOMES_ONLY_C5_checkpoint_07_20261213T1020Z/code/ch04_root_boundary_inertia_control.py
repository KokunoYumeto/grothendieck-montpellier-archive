"""Exact exterior-algebra test of the S2 boundary index drop; no numerical eigenvalues."""
from collections import defaultdict
from datetime import datetime,timezone
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
import hashlib,json

def sign_wedge(a,b):
 if a&b:return 0
 parity=sum((b&((1<<i)-1)).bit_count() for i in range(a.bit_length()) if (a>>i)&1)%2
 return -1 if parity else 1

def product(a,b):
 c=defaultdict(int)
 for u,x in a.items():
  for v,y in b.items():
   s=sign_wedge(u,v)
   if s:c[u|v]+=s*x*y
 return {u:x for u,x in c.items() if x}

def power(a,k):
 b={0:1}
 for _ in range(k):b=product(b,a)
 return b

def basis(n,k):return [sum(1<<i for i in c) for c in combinations(range(n),k)]

def j_basis(mask):
 result=0;s=1
 for i in range(mask.bit_length()):
  if (mask>>i)&1:
   v=1<<(i^1);s*=(-1 if i%2 else 1)*sign_wedge(result,v);result|=v
 return result,s

def form(omega,n,k,bs=None):
 bs=basis(n,k) if bs is None else bs;idx={m:i for i,m in enumerate(bs)}
 entries=defaultdict(int);full=(1<<n)-1;degree_sign=(-1)**(k*(k-1)//2)
 for col,b in enumerate(bs):
  jb,sj=j_basis(b)
  for t,c in omega.items():
   if t&jb:continue
   a=full^(t|jb)
   if a not in idx:continue
   entries[idx[a],col]+=degree_sign*c*sj*sign_wedge(t,a)*sign_wedge(t|a,jb)
 entries={ij:x for ij,x in entries.items() if x}
 assert all(entries.get((j,i),0)==x for (i,j),x in entries.items())
 return bs,entries

def block_inertia(matrix):
 a=[[Fraction(x) for x in row] for row in matrix];pos=neg=zero=0
 while a:
  n=len(a);i=next((i for i in range(n) if a[i][i]),None)
  if i is not None:
   order=[i]+[j for j in range(n) if j!=i];a=[[a[u][v] for v in order] for u in order]
   pivot=a[0][0];pos+=pivot>0;neg+=pivot<0
   a=[[a[u][v]-a[u][0]*a[0][v]/pivot for v in range(1,n)] for u in range(1,n)]
  else:
   pair=next(((i,j) for i in range(n) for j in range(i+1,n) if a[i][j]),None)
   if pair is None:zero+=n;break
   i,j=pair;order=[i,j]+[v for v in range(n) if v not in pair];a=[[a[u][v] for v in order] for u in order]
   pivot=a[0][1];pos+=1;neg+=1
   a=[[a[u][v]-(a[u][0]*a[1][v]+a[u][1]*a[0][v])/pivot for v in range(2,n)] for u in range(2,n)]
 return pos,neg,zero

def inertia(bs,entries):
 graph=[set() for _ in bs]
 for (i,j),x in entries.items():
  if x and i!=j:graph[i].add(j);graph[j].add(i)
 unseen=set(range(len(bs)));answer=[0,0,0];sizes=[]
 while unseen:
  todo=[unseen.pop()];component=[]
  while todo:
   u=todo.pop();component.append(u)
   for v in graph[u]&unseen:unseen.remove(v);todo.append(v)
  matrix=[[entries.get((i,j),0) for j in component] for i in component]
  val=block_inertia(matrix);answer=[a+b for a,b in zip(answer,val)];sizes.append(len(component))
 assert sum(answer)==len(bs)
 return {'positive':answer[0],'negative':answer[1],'radical':answer[2],
         'dimension':len(bs),'blocks':len(sizes),'largest_block':max(sizes,default=0)}

def main():
 root=Path(__file__).resolve().parents[1]
 out=root/'records/CH04_ROOT_BOUNDARY_INERTIA_CONTROL.json';assert not out.exists()
 d=6;n=2*d;k=4
 pairs=[3<<(2*i) for i in range(d)];h={p:1 for p in pairs};eta={pairs[0]:1}
 limit=product(h,eta);hh=power(h,2)
 regular={p:100*limit.get(p,0)+x for p,x in hh.items()}
 adverse={p:100*limit.get(p,0)-x for p,x in hh.items()}
 forms={}
 for name,omega in [('limit_h_eta',limit),('interior_h_eta_plus_h_over100',regular),('outside_h_eta_minus_h_over100',adverse)]:
  forms[name]=inertia(*form(omega,n,k));print(name,forms[name],flush=True)
 u1=basis(n,2);d1=[b for b in u1 if b&pairs[0]]
 e1=inertia(*form(power(h,4),n,2,d1))
 e2=inertia(*form(product(power(h,5),eta),n,0))
 # h is injective through exterior degree5. The coordinate eta wedge map has
 # distinct nonzero images precisely for basis masks disjoint from eta.
 rank_eta_degree2=len({b|pairs[0] for b in u1 if not b&pairs[0]})
 rank_eta_degree0=1
 expected_before=comb(n,2)-1;expected_after=rank_eta_degree2-rank_eta_degree0
 delta=expected_before-expected_after
 assert len(d1)==21 and e1['radical']==1 and e2['dimension']==1
 assert e1['negative']==e2['negative']==0
 assert e1['positive']+e2['positive']==delta==21
 assert forms['interior_h_eta_plus_h_over100']['negative']==expected_before==65
 assert forms['limit_h_eta']['negative']==expected_after==44
 assert forms['outside_h_eta_minus_h_over100']['negative']!=expected_before
 # Explicit two-by-two pivot control for the inertia algorithm.
 assert block_inertia([[0,1],[1,0]])==(1,1,0)
 assert block_inertia([[1,1],[1,1]])==(1,0,1)
 result={'recorded_utc':datetime.now(timezone.utc).isoformat(),
  'model':'TOME_II_B; root; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no human verification',
  'case':'Quaternionic dimension6, exterior degree4, F=h, eta=u0 wedge ju0, empty strict suffix, lambda=h.',
  'definitions':'Exterior masks; j(u_i)=ju_i and j(ju_i)=-u_i; coefficient of the ordered volume; S2 degree sign.',
  'method':'Exact integer exterior multiplication; connected matrix blocks; rational congruence with1x1 or2x2 pivots. No floating-point spectrum and no worker rank formula used to compute inertia.',
  'forms':forms,'E1_on_D1':e1,'E2_on_D2':e2,
  'rank_eta_degree2':rank_eta_degree2,'predicted_regular_negative':expected_before,
  'predicted_limit_negative':expected_after,'predicted_drop':delta,
  'sum_positive_flag_indices':e1['positive']+e2['positive'],
  'adverse_control':'The negative regularization leaves the permitted cone and fails the permitted negative-index count.',
  'scope':'Finite exact adversarial control of the boundary mechanism, not a proof of general S2.',
  'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
 with out.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
 print(json.dumps(result,indent=2))

if __name__=='__main__':main()
