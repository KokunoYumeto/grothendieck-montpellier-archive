#!/usr/bin/env python3
"""Exact arithmetic supporting the worked modular-form examples.

These are finite computations, not a certificate of an infinite congruence.
The floor-inequality checks cover a full period; the displayed positive
increments reduce the infinite index ranges to those finite checks.
"""
from pathlib import Path
from math import comb

P = Path(__file__).resolve().parents[1]

def partitions(n):
    a = [1]+[0]*n
    for m in range(1,n+1):
        j=1
        while j*(3*j-1)//2 <= m:
            sign=1 if j%2 else -1
            a[m]+=sign*a[m-j*(3*j-1)//2]
            v=j*(3*j+1)//2
            if v<=m:a[m]+=sign*a[m-v]
            j+=1
    return a

def eta_product(exponents,n):
    """Coefficients of product_d product_m(1-q^(d*m))^exponents[d]."""
    sigma=[0]*(n+1)
    for d in range(1,n+1):
        for m in range(d,n+1,d):sigma[m]+=d
    logder=[0]*(n+1)
    for d,e in exponents.items():
        for k in range(d,n+1,d):logder[k]-=e*d*sigma[k//d]
    a=[1]+[0]*n
    for m in range(1,n+1):
        total=sum(logder[k]*a[m-k] for k in range(1,m+1))
        assert total%m==0
        a[m]=total//m
    return a

def mult(a,b,n):
    c=[0]*(n+1)
    for i,x in enumerate(a[:n+1]):
        if x:
            for j,y in enumerate(b[:n+1-i]):c[i+j]+=x*y
    return c

def valuation(a,p):
    if not a:return "infinity"
    v=0
    while a%p==0:a//=p;v+=1
    return v

parts=partitions(800)
assert parts[:244]==eta_product({1:-1},243)
lines=["Exact modular arithmetic, 4 December 2026",
       "Partition pentagonal recurrence agrees with logarithmic-derivative recurrence through243.",
       f"p(243)={parts[243]}; v7={valuation(parts[243],7)}; p(243)/49={parts[243]//49}; mod343={parts[243]%343}",
       f"24*243-1={24*243-1}=17*7^3"]

N=200
sigma3=[0]*(N+1)
for d in range(1,N+1):
    for m in range(d,N+1,d):sigma3[m]+=d**3
e4=[1]+[240*sigma3[m] for m in range(1,N+1)]
e4cube=mult(mult(e4,e4,N),e4,N)
jshift=mult(e4cube,eta_product({1:-24},N),N)
tau=[0]+eta_product({1:24},N-1)
assert jshift[1]==744
assert jshift[2:5]==[196884,21493760,864299970]
assert all((jshift[13*n+1]+tau[n])%13==0 for n in range(1,16))
lines += [f"tau(7)={tau[7]}; tau(13)={tau[13]}; residues mod13={tau[7]%13},{tau[13]%13}",
          f"c(13) mod13={jshift[14]%13}; c(91) mod13={jshift[92]%13}",
          "c(13*n)=-tau(n) mod13 verified for1<=n<=15 (finite check only)."]

# g=q*(f(q^13)/f(q))^2, phi=q^7*f(q^169)/f(q).
g=[0]+eta_product({1:-2,13:2},90)
gpower=[[1]+[0]*7]
for r in range(1,8):gpower.append(mult(gpower[-1],g,7))
L=[0]+[parts[13*m-7] for m in range(1,8)]
k=[]
remainder=L[:]
for r in range(1,8):
    kr=remainder[r]
    k.append(kr)
    for m in range(r,8):remainder[m]-=kr*gpower[r][m]
assert remainder==[0]*8
assert [valuation(x,13) for x in k]==[0,1,2,3,4,5,5]
lines += [f"L1=sum k_r*g^r, coefficients={k}",
          f"their13-adic valuations={[valuation(x,13) for x in k]}"]

C=[];D=[]
for r in [1,2]:
    coeff=eta_product({1:-2*r,13:2*r},26-r)
    u1,u2=coeff[13-r],coeff[26-r]
    C.append([u1,u2-2*u1])
    coeff=eta_product({1:-(2*r+1),13:2*r,169:1},26-7-r)
    u1,u2=coeff[13-7-r],coeff[26-7-r]
    D.append([u1,u2-2*u1])
detC=C[0][0]*C[1][1]-C[0][1]*C[1][0]
detD=D[0][0]*D[1][1]-D[0][1]*D[1][0]
assert valuation(detC,13)==1
assert valuation(detD,13)>=1
lines += [f"C leading2x2={C}; det={detC}; v13(det)={valuation(detC,13)}",
          f"D leading2x2={D}; det={detD}; v13(det)={valuation(detD,13)}"]

# S=s+t, T=i+j. Adding14 to S preserves the differences below;
# adding14 to T increases each left side by12.
for S in range(3,17):
    for T in range(4,18):
        assert (13*S-T-15)//14+(13*T-46)//14 >= 1+(13*S-33)//14
    for T in range(3,17):
        assert (13*S-T-29)//14+(13*T-33)//14 >= 1+(13*S-46)//14
for T in range(4,18):
    assert (10-T)//14+(13*T-33)//14>=1
lines += ["All floor bounds in the exterior-square induction pass on complete14-residue ranges.",
          "Infinite reduction: S->S+14 leaves differences fixed; T->T+14 adds12 to the relevant left side.",
          "Exceptional S=T=3 uses D's determinant divisibility; initial mu_12 uses v13(k_12),v13(u_12)>=1."]

# One illustrative Hecke congruence: auxiliary prime5, alpha1.
def symbol5(a):
    a%=5
    return 0 if not a else (1 if a in [1,4] else -1)
def PN(N):
    return parts[(N+1)//24] if N>=-1 and (N+1)%24==0 else 0
values=[]
for n in [11,35,59]:
    denom=PN(13*n)%13
    kval=(PN(25*13*n)*pow(denom,-1,13)+symbol5(-3*13*n)*pow(25,-1,13))%13
    values.append(kval)
    lines.append(f"alpha1,auxiliary5,N={n}: P(13N) mod13={denom}, P(25*13N) mod13={PN(25*13*n)%13}, k={kval}")
assert len(set(values))==1

# Independent spectral examples from the public Atkin texts.
import sympy as sp
matrix=sp.Matrix([[26,3],[14,21]])
assert [int(x)%29 for x in matrix.charpoly().all_coeffs()]==[1,11,11]
assert pow(11,14,29)==28
assert (matrix**840).applyfunc(lambda n:n%29)==sp.eye(2)
A=mult(e4cube,tau,4); B=mult(tau,tau,4)
assert A==[0,1,696,162252,12831808] and B==[0,0,1,-48,1080]
assert A[4]+2**23-696**2==20736000 and B[4]-696==384
T=sp.Matrix([[696,1],[20736000,384]])
assert set(T.eigenvals())=={540+12*sp.sqrt(144169),540-12*sp.sqrt(144169)}
sigma5=[0]*24
for d in range(1,24):
    for m in range(d,24,d):sigma5[m]+=d**5
e6=[1]+[-504*sigma5[m] for m in range(1,24)]
ordinary=[tau[13],mult(e4,tau,17)[17],mult(e6,tau,19)[19],mult(mult(e4,e6,23),tau,23)[23]]
assert ordinary==[-577738,1646527986,1487499860,-73845437470344]
assert [ordinary[i]%p for i,p in enumerate([13,17,19,23])]==[8,7,6,5]
assert [parts[n] for n in [0,5,7,10,15,20,30,50]]==[1,7,15,42,176,627,5604,204226]
assert 65520%691!=0 and (2049+24)==3*691
lines += ["U29 characteristic polynomial, nonsquare11, and matrix period840 checked exactly.",
          "Weight24 T2 matrix and eigenvalues540±12sqrt144169 checked exactly.",
          f"Ordinary coefficients in weights12,16,18,22={ordinary}; unit residues8,7,6,5.",
          "Partition table through50 agrees with the separate exact recurrence; weight12 Sturm example arithmetic checked."]

out="\n".join(lines)+"\n"
(P/"audit/MODULAR_COEFFICIENT_CHECK.txt").write_text(out)
print(out)
