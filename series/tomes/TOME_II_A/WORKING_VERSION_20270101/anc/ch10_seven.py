# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: the uniform interpolation in degree seven: the parameter identities, the automorphism, square and commutator identities for g and h (Groebner basis over F_2).
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_seven.py    Needs: sympy
# Norm-seven interpolation certificate (Ch. 10, lem uniform-seven-interpolation), recomputed over F_2.
# Relations with pairwise coprime lex leading terms form a Groebner basis, so reduction gives normal forms.
import sympy as sp, time
y0,w,beta,t,ri,r,p,x,L,C,B2,B3,Y=sp.symbols('y0 w beta t ri r p x L C B2 B3 Y')
gens=[y0,w,beta,t,ri,r,p,x,L,C,B2,B3,Y]
z=(r**2+1)*ri**3                    # from z r^3 + r^2 + 1 = 0, ri = 1/r
a=z**2; b=z**2+z+1
F=lambda X: a*X**5+b*X**3
rels=[y0**2+y0+F(p), w**2+w+F(t), beta**2+beta+z+1, t**2+t+r**2, r*ri+1]
def nf(e):
    _,rem=sp.reduced(sp.expand(e),rels,*gens,order='lex',modulus=2)
    return rem
def iszero(e): return sp.Poly(nf(e),*gens,modulus=2).is_zero
T0=time.time()
D=r**2; Dinv=ri**2
u=z*(t+r); v=z*t**2+t+ri**2
print("u^2=at:",iszero(u**2+a*t))
print("v^2+u=bt:",iszero(v**2+u+b*t))
print("v=at^4+bt^2:",iszero(v+a*t**4+b*t**2))
print("ut^2+vt=1:",iszero(u*t**2+v*t+1))
print("zt^2+(z+1)t+u+v=1:",iszero(z*t**2+(z+1)*t+u+v+1))
G=lambda X: z*X**2+(z+1)*X+beta
H=lambda X: u*X**2+v*X+w
print("g automorphism  G^2+G=F(x+1)+F(x):",iszero(G(x)**2+G(x)+F(x+1)+F(x)))
print("g^2=iota  G(x)+G(x+1)=1:",iszero(G(x)+G(x+1)+1))
print("h automorphism  H^2+H=F(x+t)+F(x):",iszero(H(x)**2+H(x)+F(x+t)+F(x)))
print("h^2=iota  H(x)+H(x+t)=1:",iszero(H(x)+H(x+t)+1))
print("gh=iota hg  H(x)+G(x+t)=G(x)+H(x+1)+1:",iszero(H(x)+G(x+t)+G(x)+H(x+1)+1))
print("  [elapsed %.1fs]"%(time.time()-T0))
# interpolation
cg=z*D+t; c=D*cg
d1=a*p**4+b*p**2
Z=H(p)+t**2*G(p)+D*d1+t*cg
E=t*G(p)+H(p)+(t+1)*cg
A3=(Z*E+c*cg)*Dinv
A2=(Z+c)*G(p)+c*d1+A3
A1=c*d1
X=x+p
def fP(Xv,Yv): return (Z*Xv+c)*Yv+A1*Xv+A2*Xv**2+A3*Xv**3   # Yv = y + y0
Fp=sp.diff(F(x),x).subs(x,p)
print("F'(p)=d1 (char 2):",iszero(Fp+d1))
print("value at P:",iszero(fP(0,0)))
print("derivative at P: c*F'(p)+A1 =0:",iszero(c*Fp+A1))
Yg=G(p); Yh=H(p); Ygh=H(p)+G(p+t)
print("value at gP (X=1):",iszero(fP(1,Yg)))
print("value at hP (X=t):",iszero(fP(t,Yh)))
print("value at ghP (X=t+1):",iszero(fP(t+1,Ygh)))
print("  [elapsed %.1fs]"%(time.time()-T0))
# norm identity: f * iota(f) = (ZX+c)^2 (F(x)+F(p)) + (ZX+c) Q + Q^2
Q=A1*X+A2*X**2+A3*X**3
norm=(Z*X+c)**2*(F(x)+F(p))+(Z*X+c)*Q+Q**2
rhs=X**2*(X+1)*(X+t)*(X+t+1)*(a*Z**2*X**2+(A3**2+a*p*Z**2)*X+(b+a*(D+1))*Z**2+a*c**2)
print("norm identity (22):",iszero(norm+rhs))
print("  [elapsed %.1fs]"%(time.time()-T0))
# general section vanishing on D_P and the elimination (23)
def s(Xv,Yv): return (L*Xv+C)*Yv+C*d1*Xv+B2*Xv**2+B3*Xv**3
Vg=s(1,Yg); Vh=s(t,Yh); Vgh=s(t+1,Ygh)
B2f=(L+C)*G(p)+C*d1+B3
print("V_g=0 <=> B2 formula:",iszero(Vg+B2+B2f))
Eh=Vh.subs(B2,B2f); Egh=Vgh.subs(B2,B2f)
print("E_h = t(D B3+L E+C cg)+(C Z+L D cg):",iszero(Eh+t*(D*B3+L*E+C*cg)+(C*Z+L*D*cg)))
# E_h/t + E_gh/(t+1) = (CZ+LDcg)/D  <=>  D[(t+1)E_h + t E_gh] = t(t+1)(CZ+LDcg)
print("E_h/t+E_gh/(t+1)=(CZ+LDcg)/D:",iszero(D*((t+1)*Eh+t*Egh)+t*(t+1)*(C*Z+L*D*cg)))
print("t(t+1)=D:",iszero(t*(t+1)+D))
print("  [elapsed %.1fs]"%(time.time()-T0))
