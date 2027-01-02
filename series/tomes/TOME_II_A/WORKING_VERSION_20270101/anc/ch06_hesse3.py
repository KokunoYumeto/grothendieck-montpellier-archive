# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 6: prop-p2-small-direct-four: the coordinate change M, the identity F_t(MX)=3(1-t)F_{h(t)}(X), and the plane cubic.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch06_hesse3.py    Needs: sympy
import sympy as sp
t,D,x,y,z,X,Y,Z=sp.symbols('t D x y z X Y Z')
def inv(a1,a2,a3,a4,a6):
    b2=a1**2+4*a2; b4=2*a4+a1*a3; b6=a3**2+4*a6
    b8=a1**2*a6+4*a2*a6-a1*a3*a4+a2*a3**2-a4**2
    c4=b2**2-24*b4; c6=-b2**3+36*b2*b4-216*b6
    Dl=-b2**2*b8-8*b4**3-27*b6**2+9*b2*b4*b6
    return sp.factor(c4),sp.factor(c6),sp.factor(Dl)
print("E_{t,D}:",inv(3*t,0,t**3-D,0,0))
c4,c6,Dl=inv(3*t,0,t**3-1,0,0)
print("E_t: A_E=",sp.factor(-c4/48)," B_E=",sp.factor(-c6/864))
zeta=sp.Rational(-1,2)+sp.sqrt(3)*sp.I/2; c=zeta-zeta**2
M=sp.Matrix([[1,1,1],[1,zeta,zeta**2],[1,zeta**2,zeta]])
print("det M + 3c =",sp.simplify(M.det()+3*c), " c^2 =",sp.simplify(c**2))
F=lambda tt,v: v[0]**3+v[1]**3+v[2]**3-3*tt*v[0]*v[1]*v[2]
V=M*sp.Matrix([X,Y,Z]); h=(t+2)/(t-1)
print("F_t(MX)-3(1-t)F_h(X):",sp.simplify(sp.expand(F(t,V)-3*(1-t)*F(h,[X,Y,Z]))))
# plane cubic: X=z, Y=x-y, Z=x+y+t z  -> x=(Y+Z-tX)/2, y=(Z-Y-tX)/2, z=X
sub={x:(Y+Z-t*X)/2, y:(Z-Y-t*X)/2, z:X}
lhs=sp.expand(F(t,[x,y,z]).subs(sub))
rhs=sp.expand((3*Z*Y**2-(4*(t**3-1)*X**3-9*t**2*X**2*Z+6*t*X*Z**2-Z**3)))
print("plane cubic ratio:",sp.simplify(lhs/rhs))
# affine: a=4(t^3-1)/3, u=aX/Z, w=aY/Z
a=4*(t**3-1)/3; u,w=sp.symbols('u w')
eq=sp.expand((3*Z*Y**2-(4*(t**3-1)*X**3-9*t**2*X**2*Z+6*t*X*Z**2-Z**3)).subs({X:u*Z/a,Y:w*Z/a}).subs(Z,1))
# solve for w^2 form: 3 w^2/a^2 = cubic(u)/... 
cub=sp.expand(sp.solve(eq,w**2)[0]) if False else None
poly=sp.Poly(sp.expand(eq*a**2/3),w)
# eq*a^2/3 = w^2 - G(u)
G=sp.expand(w**2-eq*a**2/3)
G=sp.simplify(G); print("w^2 = ",sp.factor(G))
Gp=sp.Poly(sp.expand(G),u); co=Gp.all_coeffs(); print("leading:",sp.simplify(co[0]))
lead=sp.simplify(co[0]); b2_=sp.simplify(co[1]/lead); b1_=sp.simplify(co[2]/lead); b0_=sp.simplify(co[3]/lead)
# monic after leading 1? shift u -> s - b2/3
s=sp.symbols('s')
Gs=sp.expand(G.subs(u,s-b2_/3))
Ps=sp.Poly(Gs,s); cs=Ps.all_coeffs()
print("short coeffs (s^3,s^2,s,1):",[sp.factor(sp.simplify(q)) for q in cs])
print("A_H claim diff:",sp.simplify(cs[2]+t*(t**3+8)/3)," B_H claim diff:",sp.simplify(cs[3]-2*(t**6-20*t**3-8)/27))
