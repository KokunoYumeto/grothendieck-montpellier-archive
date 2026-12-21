# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: the degree-seven parameter certificate in GF(2)[r]: q_0, N(c_g), the pseudo-remainder and the norm denominators r^172 and r^72.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_seven_cert.py    Needs: sympy
# Exact parameter certificate for the norm-seven triple obstruction (Ch. 10), recomputed independently.
# GF(2)[r] polynomials are Python ints (bit i = coefficient of r^i); F_2(r) = reduced fractions;
# K = F_2(r)[t]/(t^2+t+r^2) as pairs (x0,x1) = x0 + x1 t; polynomials in L over K as lists.
import time
T0=time.time()
def deg(a): return a.bit_length()-1
def mul(a,b):
    if a.bit_length()<b.bit_length(): a,b=b,a
    res=0; i=0
    while b:
        if b&1: res^=a<<i
        b>>=1; i+=1
    return res
def divmod2(a,b):
    q=0; db=deg(b)
    while a and deg(a)>=db:
        s=deg(a)-db; q|=1<<s; a^=b<<s
    return q,a
def gcd(a,b):
    while b: a,b=b,divmod2(a,b)[1]
    return a
class Fr:
    __slots__=('n','d')
    def __init__(s,n,d=1):
        if d==0: raise ZeroDivisionError
        if n==0: s.n=0; s.d=1; return
        g=gcd(n,d)
        if g!=1: n=divmod2(n,g)[0]; d=divmod2(d,g)[0]
        s.n=n; s.d=d
    def __add__(s,o): return Fr(mul(s.n,o.d)^mul(o.n,s.d),mul(s.d,o.d))
    __sub__=__add__
    def __mul__(s,o): return Fr(mul(s.n,o.n),mul(s.d,o.d))
    def inv(s): return Fr(s.d,s.n)
    def iszero(s): return s.n==0
    def __eq__(s,o): return s.n==o.n and s.d==o.d
R=lambda *exps: sum(1<<e for e in exps)
ONE=Fr(1); ZERO=Fr(0); r2=Fr(R(2))
class K:
    __slots__=('x0','x1')
    def __init__(s,x0,x1=None): s.x0=x0; s.x1=x1 if x1 is not None else ZERO
    def __add__(s,o): return K(s.x0+o.x0,s.x1+o.x1)
    __sub__=__add__
    def __mul__(s,o):
        p=s.x1*o.x1
        return K(s.x0*o.x0+p*r2, s.x0*o.x1+s.x1*o.x0+p)
    def conj(s): return K(s.x0+s.x1,s.x1)
    def norm(s): return s.x0*s.x0+s.x0*s.x1+s.x1*s.x1*r2
    def iszero(s): return s.x0.iszero() and s.x1.iszero()
    def __eq__(s,o): return s.x0==o.x0 and s.x1==o.x1
def k(x): return K(x)
Kt=K(ZERO,ONE); K1=k(ONE); K0=k(ZERO)
def pw(x,n):
    y=K1
    for _ in range(n): y=y*x
    return y
# parameters
z=Fr(R(2,0),R(3)); a=z*z; b=z*z+z+ONE; D=Fr(R(2))
cg=Kt+k(z*D)
F_t=k(a)*pw(Kt,5)+k(b)*pw(Kt,3)
num_q0=F_t+Kt*Kt*k(z+ONE)+(Kt*Kt+K1)*cg*cg+Kt*cg
q0=num_q0*k((D*D).inv())
q0_claim=K(Fr(R(2,0),R(6)),Fr(R(2,0),R(4)))
print("q0 = ((r^2+1)/r^4) t + (r^2+1)/r^6 :", q0==q0_claim)
print("N(c_g) = (r^3+r+1)/r^2 :", cg.norm()==Fr(R(3,1,0),R(2)))
A4=a*D; A2s=a*D*(D+ONE)+ONE; A1s=a*D*D
# polynomials in L over K: list of K, index = power
def padd(p,q):
    n=max(len(p),len(q)); return [ (p[i] if i<len(p) else K0)+(q[i] if i<len(q) else K0) for i in range(n)]
def pmul(p,q):
    res=[K0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        if x.iszero(): continue
        for j,y in enumerate(q):
            if y.iszero(): continue
            res[i+j]=res[i+j]+x*y
    return res
def pscal(c,p): return [c*x for x in p]
def ptrim(p):
    while len(p)>1 and p[-1].iszero(): p=p[:-1]
    return p
Lp=[K0,K1]
A=[k(A1s),k(A2s),K0,k(A4)]
j=[k(D*D)*q0,k(a*D*D)]
kk=k(D*D)*pw(cg,4)
inner=[cg*cg+k(A2s),K0,k(A4)]                 # c_g^2 + A4 L^2 + A2*
Hh=pscal(cg*cg,inner)
P2=ptrim(padd(padd(pscal(pw(cg,4),pmul(inner,inner)),pscal(k(A4*A4),pmul(j,j))),pscal(k(A4)*pw(cg,4),pmul(Lp,A))))
P1=ptrim(padd([k(A4*A4)*kk],pscal(pw(cg,6),pmul(A,[k(A1s),cg*cg]))))
HA=padd(Hh,pscal(k(A4),j))
T=ptrim(padd(pmul(Hh,pmul(HA,HA)),[kk*k(A4*A4*A4)]))
print("deg P2, P1, T, A in L:",len(P2)-1,len(P1)-1,len(T)-1,len(A)-1)
# pseudo-remainder of P1 by P2: lc^(4-2+1) P1 = Q P2 + R
c2,c1,c0=P2[2],P2[1],P2[0]
Rm=pscal(pw(c2,3),P1)
while len(Rm)-1>=2:
    lead=Rm[-1]; s=len(Rm)-3
    # Rm = c2*Rm - lead*L^s*P2 would change scaling; use exact field division instead and compare
    break
# exact pseudo-division as in the text (no inversion): repeated  Rm <- c2*Rm - lead*L^s*P2, tracking the power used
def prem(Pn,Pd):
    Pn=list(Pn); m=len(Pn)-1; n=len(Pd)-1; lc=Pd[-1]; used=0
    while len(Pn)-1>=n and not all(x.iszero() for x in Pn):
        lead=Pn[-1]; s=len(Pn)-1-n
        Pn=pscal(lc,Pn)
        sub=[K0]*s+pscal(lead,Pd)
        Pn=ptrim(padd(Pn,sub)); used+=1
        if len(Pn)-1<n: break
        # drop the cancelled top coefficient
        while len(Pn)>1 and Pn[-1].iszero(): Pn=Pn[:-1]
    # scale to the standard lc^(m-n+1)
    for _ in range(m-n+1-used): Pn=pscal(lc,Pn)
    return Pn
Rr=prem(P1,P2)
Rr=Rr+[K0]*(2-len(Rr))
R0,R1=Rr[0],Rr[1]
O=c2*R0*R0+c1*R0*R1+c0*R1*R1
print("O nonzero:",not O.iszero(),"  [%.1fs]"%(time.time()-T0))
# determinant of multiplication by T in K[L]/(A/A4), basis 1,L,L^2
mon=[k(A1s*A4.inv()),k(A2s*A4.inv()),K0]      # L^3 = mon[2]L^2+mon[1]L+mon[0] (char 2)
def red(p):
    p=list(p)
    while len(p)>3:
        top=p.pop(); s=len(p)-3
        for i in range(3): p[s+i]=p[s+i]+top*mon[i]
    return p+[K0]*(3-len(p))
cols=[red(pmul(T,[K0]*i+[K1])) for i in range(3)]
M=[[cols[c][rw] for c in range(3)] for rw in range(3)]
det=(M[0][0]*(M[1][1]*M[2][2]+M[1][2]*M[2][1])+M[0][1]*(M[1][0]*M[2][2]+M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]+M[1][1]*M[2][0]))
print("det nonzero:",not det.iszero(),"  [%.1fs]"%(time.time()-T0))
NO=O.norm(); ND=det.norm()
def descr(f):
    d=f.d; pure_r=(d&(d-1))==0
    return "num deg %d, den %s"%(deg(f.n), ("r^%d"%deg(d)) if pure_r else ("deg %d (not a power of r)"%deg(d)))
print("N(O):",descr(NO)); print("N(det):",descr(ND))
facs=[R(1,0),R(3,1,0),R(6,1,0),R(6,3,0),R(6,4,3,1,0),R(9,4,2,1,0),R(12,9,8,7,6,4,0),R(15,12,11,9,7,6,3,1,0),
      R(39,36,35,33,31,29,27,25,23,21,19,18,17,14,12,8,7,6,3,1,0)]
Bp=1
for f in facs: Bp=mul(Bp,f)
print("deg B =",deg(Bp))
# irreducibility of each factor by Rabin's test
def powmod(base,e,m):
    res=1; base=divmod2(base,m)[1]
    while e:
        if e&1: res=divmod2(mul(res,base),m)[1]
        base=divmod2(mul(base,base),m)[1]; e>>=1
    return res
def xpow2k(k_,m):
    x=2
    for _ in range(k_): x=divmod2(mul(x,x),m)[1]
    return x
def primefactors(n):
    ps=[];d=2
    while d*d<=n:
        if n%d==0:
            ps.append(d)
            while n%d==0: n//=d
        d+=1
    if n>1: ps.append(n)
    return ps
def irreducible(f):
    n=deg(f)
    if n<=0: return False
    if xpow2k(n,f)!=divmod2(2,f)[1]: return False
    for q in primefactors(n):
        h=xpow2k(n//q,f)^divmod2(2,f)[1]
        if gcd(h,f)!=1: return False
    return True
print("all listed factors irreducible:",all(irreducible(f) for f in facs), [ (deg(f),irreducible(f)) for f in facs])
print("factors pairwise distinct (B squarefree):",len(set(facs))==len(facs))
def strip(nm,fl):
    used=set()
    for f in fl:
        while True:
            q,rm=divmod2(nm,f)
            if rm: break
            nm=q; used.add(f)
    return nm,used
# remove powers of r from numerators first (should be none, r not a factor)
for name,f in (("N(O)",NO),("N(det)",ND)):
    left,used=strip(f.n,facs)
    print(name,": leftover after removing B-factors =",left,"; B-factors used:",sorted(deg(u) for u in used))
_,u1=strip(NO.n,facs); _,u2=strip(ND.n,facs)
print("union of numerator radicals = B :", u1|u2==set(facs))
print("(r+1) | B and (r^3+r+1) | B :", divmod2(Bp,R(1,0))[1]==0, divmod2(Bp,R(3,1,0))[1]==0)
# final step: B mod (r^3 + w r^2 + w), w = 1/z, coefficients in GF(2)[w]
# represent remainder as 3 polys in w: rem = c2 r^2 + c1 r + c0 ; process B from top degree (Horner)
c=[0,0,0]
for e in range(deg(Bp),-1,-1):
    bit=(Bp>>e)&1
    # multiply current remainder by r: c2 r^3 + c1 r^2 + c0 r ; r^3 = w r^2 + w
    top=c[2]
    c=[mul(top,2)^bit, c[0], c[1]^mul(top,2)]
    # (w is the polynomial variable, represented as int 2)
g=0
for x in c: g=gcd(g,x)
# strip powers of w (they become powers of z in denominators)
while g and not (g&1): g>>=1
print("gcd of remainder coefficients in w (powers of w removed):", bin(g), " expected w^3+w+1 =",bin(R(3,1,0)))
print("  [total %.1fs]"%(time.time()-T0))
