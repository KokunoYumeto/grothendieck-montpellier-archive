# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: the generic fibres in degree thirteen: g automorphism, the order at P, the octic for Z (51) and the norm (52).
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_thirteen_interp.py    Needs: sympy
# Norm-thirteen interpolation (Ch. 10, lem uniform-thirteen-generic-fibres): identities (51), (52), the gP conditions.
import sympy as sp, time
y0,beta,z,p,x,l,c,q,s=sp.symbols('y0 beta z p x l c q s')
gens=[y0,beta,z,p,x,l,c,q,s]
a=z**2; b=z**2+z+1; dl=z+1
F_=lambda X: a*X**5+b*X**3
rels=[y0**2+y0+F_(p), beta**2+beta+dl]
def iszero(e):
    _,rem=sp.reduced(sp.expand(e),rels,*gens,order='lex',modulus=2)
    return sp.Poly(rem,*gens,modulus=2).is_zero
T0=time.time()
Gx=lambda X: z*X**2+dl*X+beta
print("g automorphism, g^2 = iota:",iszero(Gx(x)**2+Gx(x)+F_(x+1)+F_(x)),iszero(Gx(x)+Gx(x+1)+1))
d1=a*p**4+b*p**2; d2=d1**2+b*p
G=Gx(p); F=G+d1
Z=dl+F+d2
A1=dl*d1; A2=Z*d1+dl*d2; A3=Z*(F+dl)+dl**2
X=x+p
def sec(Xv,Yv,l_,c_,q_): return (l_*Xv+c_)*Yv+c_*d1*Xv+(l_*d1+c_*d2)*Xv**2+q_*Xv**3
fP=lambda Xv,Yv: sec(Xv,Yv,Z,dl,A3)
# local expansion of y+y0 at P (Hasse derivatives: e1=d1, e2=d2, e3=b)
ser=d1*s+d2*s**2+b*s**3
chk=sp.Poly(sp.expand((y0+ser)**2+(y0+ser)+F_(p+s)),s)
print("expansion at P correct to s^3:",all(iszero(chk.coeff_monomial(s**i)) for i in range(4)))
loc=sp.Poly(sp.expand(fP(s,ser)),s)
print("order >= 3 at P:",iszero(loc.coeff_monomial(s)),iszero(loc.coeff_monomial(s**2)))
# at gP: x = p+1, y = y0 + G(p); local parameter s' = x-(p+1); y+y0 = G + F'(p+1) s' + ...
d1g=a*(p+1)**4+b*(p+1)**2
serg=G+d1g*s
locg=sp.Poly(sp.expand(sec(1+s,serg,l,c,q)),s)
qf=(l+c)*F+c*d2
print("value at gP determines q=(l+c)F+c d2:",iszero(locg.coeff_monomial(1).subs(q,qf)))
der=sp.expand(locg.coeff_monomial(s).subs(q,qf))
# compare with dl*l + Z*c up to a constant factor
print("derivative at gP after q is delta*l+Z*c:",iszero(der+dl*l+Z*c))
print("f_P value and derivative at gP vanish:",iszero(locg.coeff_monomial(1).subs({l:Z,c:dl,q:A3})),iszero(locg.coeff_monomial(s).subs({l:Z,c:dl,q:A3})))
print("A3 = (Z+delta)F + delta d2 (consistency with q):",iszero(A3+qf.subs({l:Z,c:dl})))
print("F^2 = Z + a p (51):",iszero(F**2+Z+a*p))
print("Z = a^2p^8+(a^2+1)p^4+(a+1)p^2+ap+beta+delta (51):",iszero(Z+a**2*p**8+(a**2+1)*p**4+(a+1)*p**2+a*p+beta+dl))
print("  [%.1fs]"%(time.time()-T0))
Qf=A1*X+A2*X**2+A3*X**3
norm=(Z*X+dl)**2*(F_(x)+F_(p))+(Z*X+dl)*Qf+Qf**2
rhs=X**3*(X+1)**2*(a*Z**2*X**2+(A3**2+a*p*Z**2)*X+dl*Z**2+a*dl**2)
print("norm identity (52):",iszero(norm+rhs))
print("  [%.1fs]"%(time.time()-T0))
