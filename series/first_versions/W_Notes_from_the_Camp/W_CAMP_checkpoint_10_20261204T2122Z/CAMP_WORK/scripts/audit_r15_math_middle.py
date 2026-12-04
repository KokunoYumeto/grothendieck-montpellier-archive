"""Independent integer arithmetic and cutoffs for r15."""
from pathlib import Path
from math import isqrt,ceil,gcd
N=243
p=[1]+[0]*N
for n in range(1,N+1):
    r=1
    while r*(3*r-1)//2<=n:
        g=r*(3*r-1)//2;h=r*(3*r+1)//2;s=(-1)**(r+1)
        p[n]+=s*p[n-g]
        if h<=n:p[n]+=s*p[n-h]
        r+=1
sig=[0]*(N+1)
for d in range(1,N+1):
    for r in range(d,N+1,d):sig[r]+=d
q=[1]+[0]*N
for n in range(1,N+1):
    s=sum(sig[r]*q[n-r] for r in range(1,n+1))
    assert s%n==0
    q[n]=s//n
assert p==q
assert [p[n]for n in [0,5,7,10,15,20,30,50]]==[1,7,15,42,176,627,5604,204226]
assert p[243]==133978259344888
for n in range(500):
    explicit=sum(r*(3*r-1)//2<=n for r in range(1,100))+sum(r*(3*r+1)//2<=n for r in range(1,100))
    formula=(1+isqrt(1+24*n))//6+(-1+isqrt(1+24*n))//6
    assert explicit==formula
assert gcd(65520,691)==1 and 2049+24==3*691
assert 200**2%256==64 and 200**2%251==91
pprime=13;m=2;n=((pprime+1)*(m+1))//(pprime-1);mprime=m+ceil(n/(pprime+1))
assert(n,mprime)==(3,3)
text='''Independent nonauthor audit r15: passed.
Pentagonal and logarithmic-derivative integer recurrences agree at every index0–243.
Every displayed partition value and the exact p243 value agree.
Pentagonal support floor formula checked directly for0–499, alongside its exact quadratic-root derivation.
The691 Sturm certificate has invertible65520 and the correct n2 arithmetic.
The8-bit modular multiplication counterexample and the p13 precision parameters n3,mprime3 check.
The infinite congruence relies on Sturm; the finite arithmetic is not claimed to prove it by sampling.
'''
Path(__file__).resolve().parents[1].joinpath('audit/R15_ARITHMETIC_INDEPENDENT.txt').write_text(text)
print(text)
