"""Independent exact calculations for the r14 nonauthor audit."""
from pathlib import Path
N = 30
def mul(a,b):
    c=[0]*(N+1)
    for i,x in enumerate(a):
        for j,y in enumerate(b[:N+1-i]):c[i+j]+=x*y
    return c
def power(a,k):
    c=[1]+[0]*N
    for _ in range(k):c=mul(c,a)
    return c
def inv(a):
    assert a[0]==1
    b=[1]+[0]*N
    for n in range(1,N+1):b[n]=-sum(a[i]*b[n-i] for i in range(1,n+1))
    return b
def sigma(n,k):return sum(d**k for d in range(1,n+1) if n%d==0)
E4=[1]+[240*sigma(n,3) for n in range(1,N+1)]
E6=[1]+[-504*sigma(n,5) for n in range(1,N+1)]
euler=[1]+[0]*N
for r in range(1,N+1):
    factor=[1]+[0]*N;factor[r]=-1;euler=mul(euler,factor)
den=power(euler,24)
Delta=[0]+den[:-1]
A=mul(power(E4,3),Delta);B=mul(Delta,Delta)
assert A[1:5]==[1,696,162252,12831808]
assert B[1:5]==[0,1,-48,1080]
assert A[4]+2**23-696*A[2]==20736000
assert B[4]-A[2]==384
assert 1080**2-4*(696*384-20736000)==24**2*144169
gens=[Delta,mul(E4,Delta),mul(E6,Delta),mul(mul(E4,E6),Delta)]
res=[g[p]%p for p,g in zip([13,17,19,23],gens)]
assert res==[8,7,6,5]
Jshift=mul(power(E4,3),inv(den))
cres=[Jshift[p+1]%p for p in [13,17,19,23]]
assert all(cres)
assert pow(11,14,29)==28
def mm(a,b):return [[sum(a[i][k]*b[k][j] for k in range(2))%29 for j in range(2)]for i in range(2)]
M=[[26,3],[14,21]];R=[[1,0],[0,1]]
for _ in range(840):R=mm(R,M)
assert R==[[1,0],[0,1]]
count=1+sum(sum((y*y-x*x*x-1)%5==0 for y in range(5))for x in range(5))
assert count==6
out='''Independent nonauthor audit r14: all assertions below passed.
Weight24 basis coefficients and T2 matrix derived from Euler/Eisenstein series.
T2 discriminant =24^2*144169.
Ordinary generator residues at13,17,19,23: '''+str(res)+'''.
J coefficient residues at the same primes: '''+str(cres)+'''.
11^14=-1 mod29; the displayed U29 matrix has M^840=identity.
The good-reduction p5 auxiliary-lemma witness has six points over F5.
The proof of the modular statements still uses the stated primary theorems;
these finite checks verify only their explicit numerical data.
'''
Path(__file__).resolve().parents[1].joinpath('audit/R14_ARITHMETIC_INDEPENDENT.txt').write_text(out)
print(out)
