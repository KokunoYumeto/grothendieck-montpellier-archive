# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: helper module: arithmetic in F_64 (imported by the other ch10_ files).
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_f64.py    Needs: none (Python 3)
# F_64 = F_2[z]/(z^6+z+1), integer encoding sum a_i 2^i
MOD=0b1000011
EXP=[0]*126; LOG=[0]*64
x=1
for i in range(63):
    EXP[i]=x; LOG[x]=i
    x<<=1
    if x&64: x^=MOD
for i in range(63,126): EXP[i]=EXP[i-63]
assert len(set(EXP[:63]))==63
def mul(a,b):
    if a==0 or b==0: return 0
    return EXP[LOG[a]+LOG[b]]
def inv(a):
    assert a
    return EXP[(63-LOG[a])%63]
def div(a,b): return mul(a,inv(b))
def pw(a,n):
    if n==0: return 1
    if a==0: return 0
    return EXP[(LOG[a]*n)%63]
def sqrt(a): return pw(a,32)
# elliptic curve y^2+y=x^3; points (x,y) or None
def on(P): return P is None or mul(P[1],P[1])^P[1]==pw(P[0],3)
def neg(P): return None if P is None else (P[0],P[1]^1)
def add(P,Q):
    if P is None: return Q
    if Q is None: return P
    if P[0]==Q[0]:
        if P[1]==Q[1]^1: return None
        m=mul(P[0],P[0])  # doubling slope x^2 (denominator a3=1)
        x3=mul(m,m)
    else:
        m=div(P[1]^Q[1],P[0]^Q[0])
        x3=mul(m,m)^P[0]^Q[0]
    y3=mul(m,x3^P[0])^P[1]^1
    return (x3,y3)
def smul(n,P):
    R=None; Q=P
    if n<0: n=-n; Q=neg(P)
    while n:
        if n&1: R=add(R,Q)
        Q=add(Q,Q); n>>=1
    return R
OMEGA=58
assert mul(OMEGA,OMEGA)^OMEGA^1==0
def iota(P): return None if P is None else (P[0]^1,P[1]^P[0]^OMEGA)
def jota(P): return None if P is None else (P[0]^OMEGA,P[1]^mul(mul(OMEGA,OMEGA),P[0])^OMEGA)
def bmap(P): return add(P,iota(P))
