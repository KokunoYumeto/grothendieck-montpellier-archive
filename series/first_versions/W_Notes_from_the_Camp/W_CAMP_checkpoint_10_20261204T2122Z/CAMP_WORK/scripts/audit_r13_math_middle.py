"""Independent exact tests for concrete remaining risks in the r13 proof."""
from math import comb
from pathlib import Path
def product_series(den_power,num_power,shift,N=26):
 a=[0]*(N+1);a[shift]=1
 for m in range(1,N+1):
  b=[0]*(N+1)
  for j,x in enumerate(a):
   if x:
    for k in range((N-j)//m+1):b[j+k*m]+=x*comb(den_power+k-1,k)
  a=b
 for m in range(13,N+1,13):
  b=a[:]
  for k in range(1,min(num_power,N//m)+1):
   c=(-1)**k*comb(num_power,k)
   for j in range(N-k*m+1):b[j+k*m]+=c*a[j]
  a=b
 return a
C=[];D=[]
for i in [1,2]:
 a=product_series(2*i,2*i,i);C.append([a[13],a[26]-2*a[13]])
 a=product_series(2*i+1,2*i,7+i);D.append([a[13],a[26]-2*a[13]])
assert C==[[1165,124852],[19208,18352997]],C
assert D==[[108,142337],[190,2962700]],D
def determinant(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]
assert determinant(C)==18983084289 and determinant(D)==292927570
assert all(determinant(a)%13==0 and determinant(a)%169!=0 for a in [C,D])
# The bounds are periodic in the output index; a14-step increase in the
# summed input index increases the lower bound by12, so one period suffices.
for S in range(3,17):
 for T in range(4,18):
  assert (13*S-T-15)//14+(13*T-46)//14 >= 1+(13*S-33)//14
 for T in range(3,17):
  assert (13*S-T-29)//14+(13*T-33)//14 >= 1+(13*S-46)//14
for T in range(4,18):assert (10-T)//14+(13*T-33)//14>=1
for j in range(1,15):
 for r in range(1,15):
  assert (13*r-9)//14+(13*j-r-1)//14 >= (13*j-2)//14
  assert (13*r-2)//14+(13*j-r-8)//14 >= (13*j-9)//14
p=[1]+[0]*799
for n in range(1,800):
 for r in range(1,n+1):
  a=r*(3*r-1)//2;b=r*(3*r+1)//2
  if a>n:break
  p[n]+=(-1)**(r-1)*p[n-a]
  if b<=n:p[n]+=(-1)**(r-1)*p[n-b]
coins=[1]+[0]*243
for m in range(1,244):
 for n in range(m,244):coins[n]+=coins[n-m]
assert p[243]==coins[243]==133978259344888
assert p[243]%343==245 and p[243]%49==0
data=[]
for n in [11,35,59]:
 first=p[(13*n+1)//24]%13;second=p[(25*13*n+1)//24]%13
 residue=(-39*n)%5;chi=0 if residue==0 else (1 if residue in [1,4] else -1)
 assert second==(10-chi*pow(25,-1,13))*first%13
 data.append((n,first,second,chi))
assert data==[(11,11,4,1),(35,9,12,0),(59,3,7,1)]
out=f'''Independent r13 arithmetic/proof-bound audit (read_middle).
C={C}; det={determinant(C)}; v13(det)=1.
D={D}; det={determinant(D)}; v13(det)=1.
Both matrices derived afresh from exact q-products through q^26.
All individual-vector floor bounds, both exterior-minor steps and the exceptional output pair bound pass over a complete residue period. Increasing the summed input by14 increases the lower bound by12; increasing the output by14 increases both sides by13. Thus these checks establish all indices, not a finite numerical approximation.
p(243)={p[243]}, checked by pentagonal recursion and independently by the coin-product recurrence; residue mod343 is245, valuation at7 is2.
Partition example rows (N,P(13N),P(325N),Legendre symbol), reduced mod13: {data}.
Full18-page Garvan–Shomanov2504.10824v1 read independently; the Newman pole theorem and Atkin–O’Brien modular-equation estimates remain the explicitly cited classical inputs.
'''
(Path(__file__).resolve().parents[1]/'audit'/'R13_ARITHMETIC_INDEPENDENT.txt').write_text(out)
print(out)
