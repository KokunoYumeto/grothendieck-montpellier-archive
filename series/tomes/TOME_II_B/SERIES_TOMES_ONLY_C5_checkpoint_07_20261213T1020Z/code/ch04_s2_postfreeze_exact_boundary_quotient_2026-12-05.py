"""Exact boundary case with a nontrivial annihilator quotient.
The factors have disjoint quaternionic rank-two supports.
"""
from pathlib import Path
base=Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
src=(base/'code/ch04_s2_statement_first_exact_controls_2026-12-05.py').read_text()
exec(compile(src.split('\nd=4;')[0],'<own exact exterior definitions>','exec'))
import sympy as sp

def inertia(M):
 A=[[sp.Rational(x)for x in row]for row in M.tolist()]
 pos=neg=zero=0
 while A:
  m=len(A);pivot=next((i for i in range(m)if A[i][i]!=0),None)
  if pivot is None:
   pair=next(((i,j)for i in range(m)for j in range(i+1,m)if A[i][j]!=0),None)
   if pair is None:zero+=m;break
   i,j=pair
   # Replace basis vector i by e_i+e_j, a nonsingular congruence.
   for q in range(m):A[i][q]+=A[j][q]
   for q in range(m):A[q][i]+=A[q][j]
   pivot=i
  if pivot:
   A[0],A[pivot]=A[pivot],A[0]
   for row in A:row[0],row[pivot]=row[pivot],row[0]
  a=A[0][0]
  if a>0:pos+=1
  else:neg+=1
  A=[[A[i][j]-A[i][0]*A[0][j]/a for j in range(1,m)]for i in range(1,m)]
 return [pos,neg,zero]

d=5;top=tuple(range(2*d));p=[{(2*i,2*i+1):1}for i in range(d)];h=add(*p)
theta1=add(p[0],p[1]);theta2=add(p[2],p[3])
Theta=mul(theta1,theta2)
ls=[add(*(scale(a,b)for a,b in zip(v,p)))for v in ([-3,4,-3,4,1],[4,-3,4,-3,2],[-1,3,-2,5,3])]
bases={k:list(combinations(range(10),k))for k in range(11)}
records=[]
for k in range(4):
 C=mul(*ls[:3-k]);lam=ls[min(3-k,2)]
 bs=bases[k];raddeg=k+4
 A=Matrix.zeros(len(bases[raddeg]),len(bs));ar={I:i for i,I in enumerate(bases[raddeg])}
 for col,I in enumerate(bs):
  for K,a in mul(Theta,{I:1}).items():A[ar[K],col]=a
 Q=Matrix([[(-1)**(k*(k-1)//2)*mul(Theta,C,{I:1},j({J:1})).get(top,0)for J in bs]for I in bs])
 # Primitive image lives in degree 2s+2(n-k)+2+k=2d-k+2.
 targetdeg=12-k
 if targetdeg>10:F=Matrix.zeros(0,len(bs))
 else:
  F=Matrix.zeros(len(bases[targetdeg]),len(bs));ri={I:i for i,I in enumerate(bases[targetdeg])}
  for col,I in enumerate(bs):
   for K,a in mul(Theta,C,lam,{I:1}).items():F[ri[K],col]=a
 Ns=F.nullspace();N=Matrix.hstack(*Ns) if Ns else Matrix.zeros(len(bs),0)
 H=N.T*Q*N
 r={'d':d,'s':2,'k':k,'degree_k_dimension':len(bs),'annihilator_dimension':len(bs)-A.rank(),'mixed_gram_rank':Q.rank(),'primitive_dimension':N.cols,'primitive_inertia_exact':inertia(H),'P2_h':int(mul(Theta,h,h,h).get(top,0)),'P2_lambda_1':int(mul(Theta,ls[0],ls[0],ls[0]).get(top,0))}
 records.append(r);print(json.dumps(r),flush=True)
(base/'records/ch04_s2_postfreeze_exact_boundary_quotient_2026-12-05.json').write_text(json.dumps(records,indent=2)+'\n')
