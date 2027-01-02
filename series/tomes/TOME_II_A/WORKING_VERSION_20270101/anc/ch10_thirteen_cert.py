# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: the generic parameters in degree thirteen: reduced denominators, R1, R2, B_z, the pullback B and the gcd.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_thirteen_cert.py    Needs: python-flint
# Norm-thirteen generic-parameter certificate (Ch. 10, lem uniform-thirteen-generic-parameters), recomputed with python-flint.
import flint, time, sys
T0=time.time()
def log(*a): print(*a,"  [%.1fs]"%(time.time()-T0)); sys.stdout.flush()
ctx=flint.nmod_mpoly_ctx.get(('z','L'),modulus=2)
z,L=ctx.gens(); ONE=z**0
dl=z+1
class Fr:  # numerator / (z+1)^e
    __slots__=('n','e')
    def __init__(s,n,e=0): s.n=n; s.e=e
    def __add__(s,o):
        e=max(s.e,o.e); return Fr(s.n*dl**(e-s.e)+o.n*dl**(e-o.e),e)
    def __mul__(s,o): return Fr(s.n*o.n,s.e+o.e)
    def __pow__(s,k):
        y=Fr(ONE)
        for _ in range(k): y=y*s
        return y
    def reduce(s):
        n=s.n; e=s.e
        while e>0:
            q,rm=divmod(n,dl)
            if not rm.is_zero(): break
            n=q; e-=1
        return Fr(n,e)
C=lambda x: Fr(x)
a=C(z**2); delta=C(dl); LL=C(L)
e=Fr(ONE,2); j=a*LL+delta*delta; k=delta**4
A=a*a*LL**7+(a*a+C(ONE))*LL**3+(a+C(ONE))*LL+a
H=a*a*LL**6+(a*a+C(ONE))*LL*LL+(a+C(ONE))
J=a*a*LL**4+a*a+C(ONE)
B2=J*e*e+a*a*e**4*j*j
B1=C(ONE)+H*e+a*a*e**4*k
P2=(B2*B2*j*j+B1*B1+LL*A*B2).reduce()
P1=(B2*B2*k+LL*A*B1+A*A*e).reduce()
Tt=(B1**3+j*j*B1*B2*B2+k*B2**3).reduce()
Ar=A.reduce()
print("reduced denominators (powers of z+1) of P1,P2,A,T:",P1.e,P2.e,Ar.e,Tt.e,"  (text: 12,16,0,18)")
R1=P1.n.resultant(P2.n,'L'); R2=Ar.n.resultant(Tt.n,'L')
def to_upoly(mp):
    d=mp.degrees(); assert d[1]==0
    cs=[0]*(d[0]+1)
    for mono,cf in mp.terms(): cs[mono[0]]=int(cf)%2
    return flint.nmod_poly(cs,2)
u1,u2=to_upoly(R1),to_upoly(R2)
log("deg R1, R2:",u1.degree(),u2.degree(),"  (text: 224,198)")
x=flint.nmod_poly([0,1],2)
def radical(g):
    c,fl=g.factor_squarefree(); out=flint.nmod_poly([1],2)
    for f,_ in fl: out=out*f
    return out
Bz=radical(x*(x+1)*u1*u2)
print("deg B_z:",Bz.degree(),"  (text: 137)")
# homogeneous pullback z=(r^2+1)/r^3, r=xi^2+xi
n=Bz.degree(); cs=[int(c) for c in Bz.coeffs()]
r=x*x+x; num=r*r+1; den=r**3
Bp=flint.nmod_poly([0],2)
for i,c in enumerate(cs):
    if c: Bp=Bp+num**i*den**(n-i)
for f in (x,x+1,x*x+x+1):
    while True:
        q,rm=divmod(Bp,f)
        if not rm.is_zero(): break
        Bp=q
print("deg B (pullback, H4 factors removed):",Bp.degree(),"  (text: 816)")
m_=Bp.degree(); bc=[int(c) for c in Bp.coeffs()]
B0=flint.nmod_poly([bc[i] if i%3==0 else 0 for i in range(m_+1)],2)
B1_=flint.nmod_poly([bc[i] if i%3==1 else 0 for i in range(m_+1)],2)
B2_=flint.nmod_poly([bc[i] if i%3==2 else 0 for i in range(m_+1)],2)
g=Bp
for q in (Bp(x+1),flint.nmod_poly(list(reversed(bc)),2),B0+B2_,B1_+B2_): g=g.gcd(q)
D12=flint.nmod_poly([1,0,0,1,0,0,1,0,0,1,0,0,1],2); H4=x**4+x
rhs=D12**5+H4**12
print("gcd (56) =",g)
print("equals D12^5+H4^12:",g==rhs,"; equals sum_{i=0}^{20} V^{3i}:",rhs==flint.nmod_poly([1 if i%3==0 else 0 for i in range(61)],2))
log("done")
