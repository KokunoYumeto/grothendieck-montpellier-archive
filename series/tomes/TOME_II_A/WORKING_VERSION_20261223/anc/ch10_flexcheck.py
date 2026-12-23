# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: ell(g_2+T(t))=t^3+O(t^4) at all eight finite flexes of the contact cubic.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_flexcheck.py    Needs: none (Python 3)
import sys; sys.path.insert(0,'.')
from ch10_f64 import *
N=12
# power series over F_64 in t, truncated at t^N, stored as lists; Laurent handled by shifting
def smul(a,b):
    r=[0]*N
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if i+j<N and y: r[i+j]^=mul(x,y)
    return r
def sinv(a):
    # a[0]!=0
    r=[0]*N; r[0]=inv(a[0])
    for n in range(1,N):
        s=0
        for k in range(1,n+1): s^=mul(a[k],r[n-k])
        r[n]=mul(s,r[0])
    return r
# z with z+z^2=t^3
z=[0]*N
for _ in range(N):
    z2=smul(z,z); z=[0]*N; z[3]=1
    z=[a^b for a,b in zip(z,z2)]
# x=t/z, y=1/z are Laurent: z=t^3*u, u=1+..., so x=t^-2 u^-1, y=t^-3 u^-1 ; represent Laurent by (series, shift)
u=z[3:]+[0,0,0]
ui=sinv(u)
def lau(series,shift): return (series,shift)
def ladd(A,B):
    (a,sa),(b,sb)=A,B; s=min(sa,sb); r=[0]*N
    for i,x in enumerate(a):
        if i+sa-s<N: r[i+sa-s]^=x
    for i,x in enumerate(b):
        if i+sb-s<N: r[i+sb-s]^=x
    return (r,s)
def lmul(A,B): return (smul(A[0],B[0]),A[1]+B[1])
def lnorm(A):
    a,s=A
    k=next((i for i,x in enumerate(a) if x),None)
    if k is None: return ([0]*N,0)
    return (a[k:]+[0]*k,s+k)
def linv(A):
    a,s=lnorm(A); return (sinv(a),-s)
def const(c): r=[0]*N; r[0]=c; return (r,0)
X=(ui,-2); Y=(ui,-3)
def addpt(c,d):
    m=lmul(ladd(Y,const(d)),linv(ladd(X,const(c))))
    x3=ladd(ladd(lmul(m,m),X),const(c))
    y3=ladd(ladd(lmul(m,ladd(x3,X)),Y),const(1))
    return x3,y3
def show(A,upto=6):
    a,s=lnorm(A); return [(s+i,a[i]) for i in range(N) if a[i] and s+i<=upto]
w2=mul(OMEGA,OMEGA)
flexes=[(c,d) for c in [0,1,OMEGA,w2] for d in range(64) if on((c,d))]
print("finite flexes (x in F_4):",flexes)
for (c,d) in flexes:
    x3,y3=addpt(c,d)
    ell=ladd(ladd(y3,lmul(const(mul(c,c)),x3)),const(mul(d,d)))
    Zf=ladd(x3,const(c))
    print((c,d),"ell(g2+T(t)) leading terms:",show(ell,5)," Z leading:",show(Zf,2))
# also a nonflex check of the t^2 coefficient c^4+c
for (c,d) in [(3,None)]:
    pass
