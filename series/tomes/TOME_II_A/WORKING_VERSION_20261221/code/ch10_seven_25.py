# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: identity (25) and the residual point of the triple obstruction in degree seven.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_seven_25.py    Needs: sympy
# Identity (25) of the norm-seven triple-obstruction lemma, and the residual point at Z=0.
import sympy as sp
y0,w,beta,t,ri,r,p,X=sp.symbols('y0 w beta t ri r p X')
gens=[y0,w,beta,t,ri,r,p,X]
z=(r**2+1)*ri**3; a=z**2; b=z**2+z+1
F=lambda x: a*x**5+b*x**3
rels=[y0**2+y0+F(p), w**2+w+F(t), beta**2+beta+z+1, t**2+t+r**2, r*ri+1]
def iszero(e):
    _,rem=sp.reduced(sp.expand(e),rels,*gens,order='lex',modulus=2)
    return sp.Poly(rem,*gens,modulus=2).is_zero
D=r**2; u=z*(t+r); v=z*t**2+t+ri**2
G=lambda x: z*x**2+(z+1)*x+beta
H=lambda x: u*x**2+v*x+w
cg=z*D+t; c=D*cg; d1=a*p**4+b*p**2
Z=H(p)+t**2*G(p)+D*d1+t*cg
E=t*G(p)+H(p)+(t+1)*cg
Z0=w+t**2*beta+t*cg; E0=w+t*beta+(t+1)*cg
A4=a*D; A2s=a*D*(D+1)+1; A1s=a*D**2
print("Z = A4 p^4 + A2* p^2 + A1* p + Z0 :", iszero(Z+A4*p**4+A2s*p**2+A1s*p+Z0))
print("E^2 + a p D^2 = Z + E0^2 + Z0 :", iszero(E**2+a*p*D**2+Z+E0**2+Z0))
# at Z=0: residual factor of (22) is A3^2 X + a c^2 with A3 = c*cg/D = cg^2
print("A3|_{Z=0} = cg^2 :", iszero(c*cg*ri**2+cg**2))
print("root X = aD^2/cg^2 : A3^2*(aD^2/cg^2) + a c^2 = 0  <=>  cg^4 a D^2 + a c^2 cg^2 = 0 :", iszero(cg**4*a*D**2+a*c**2*cg**2))
