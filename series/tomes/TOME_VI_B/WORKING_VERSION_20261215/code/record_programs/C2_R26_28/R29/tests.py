"""Check the direct and the repeated pullback on cochains for circle coverings."""
from math import gcd
def times(M,N):
 return tuple(tuple(sum(M[i][k]*N[k][j] for k in (0,1)) for j in (0,1)) for i in (0,1))
def add(M,N):
 return tuple(tuple(M[i][j]+N[i][j] for j in (0,1)) for i in (0,1))
I=((1,0),(0,1))
O=((0,0),(0,0))
T=((1,2),(0,1))
def norm(M,m):
 result=O
 term=I
 for _ in range(m):
  result=add(result,term)
  term=times(term,M)
 return result,term
for m in range(1,33):
 S,Tm=norm(T,m)
 assert S==((m,m*(m-1)),(0,m))
 assert Tm==((1,2*m),(0,1))
 assert times(S,((0,2),(0,0)))==((0,2*m),(0,0))
 assert (2*m)//gcd(S[0][0],2*m)==2
 for n in range(1,17):
  U,Tmn=norm(Tm,n)
  V,Tmn2=norm(T,m*n)
  assert times(U,S)==V and Tmn==Tmn2
print('32 finite pullbacks, cochain maps and torsion orders passed')
print('512 composite pullbacks agree on cochains')
