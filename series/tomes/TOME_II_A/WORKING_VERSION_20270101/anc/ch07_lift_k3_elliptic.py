# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 7: lem-p4-lift-k3, lem-p4-lift-elliptic: the K3 quadrics, the involution, Jacobian minors, fixed loci, the elliptic curve and the 2-adic torsion section.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch07_lift_k3_elliptic.py    Needs: sympy
# Exact checks for Ch. 7, Section 7.13 (sec-p4-lift): K3 quadrics, involution, Jacobian minors,
# fixed points, elliptic curve, 2-adic torsion section. Run: python -I -B this_file
import sympy as sp
x1,x2,x3,y1,y2,y3=sp.symbols('x1 x2 x3 y1 y2 y3')
X=[x1,x2,x3]; Y=[y1,y2,y3]
Q=[X[i]**2+X[(i+1)%3]*X[(i+2)%3]+Y[i]**2-X[i]*Y[i] for i in range(3)]
tau={Y[i]:X[i]-Y[i] for i in range(3)}
print("tau preserves quadrics:",all(sp.expand(q.subs(tau,simultaneous=True)-q)==0 for q in Q))
J=sp.Matrix([[sp.diff(q,v) for v in X+Y] for q in Q])
J2=J.applyfunc(lambda e: sp.Poly(e,*X,*Y,modulus=2).as_expr())
print("left block mod 2:",J2[:, :3].tolist()); print("right block mod 2:",J2[:,3:].tolist())
# case x1=0: columns dx2,dy2,dy3
M=J2.subs({x1:0}).extract([0,1,2],[1,4,5]); print("det (x1=0; dx2,dy2,dy3) mod 2:",sp.factor(sp.Poly(M.det(),*X,*Y,modulus=2).as_expr()))
M=J2.subs({x1:0,x2:0,y1:0,y2:0}).extract([0,1,2],[0,1,5]); print("det (x1=x2=y1=y2=0; dx1,dx2,dy3) mod 2:",sp.Poly(M.det(),*X,*Y,modulus=2).as_expr())
# generic-fibre fixed points: x=2y (eigenvalue 1) or x=0 (eigenvalue -1)
s=[sp.expand(q.subs({X[i]:2*Y[i] for i in range(3)})) for q in Q]; print("x=2y substituted:",s)
# product argument: 64 (y1y2y3)^2 = -27 (y1y2y3)^2 -> 91 (y1y2y3)^2 = 0
print("x=0 substituted:",[sp.expand(q.subs({X[i]:0 for i in range(3)})) for q in Q])
# elliptic curve y^2+xy=x^3+1
a1,a2,a3,a4,a6=1,0,0,0,1
b2=a1**2+4*a2; b4=2*a4+a1*a3; b6=a3**2+4*a6; b8=a1**2*a6+4*a2*a6-a1*a3*a4+a2*a3**2-a4**2
D=-b2**2*b8-8*b4**3-27*b6**2+9*b2*b4*b6; print("b2,b4,b6,b8,Delta:",b2,b4,b6,b8,D)
# Hensel lift of the odd root of u^3+u^2+64 modulo 2^128
N=2**128; u=1
for k in range(1,200):
    f=u**3+u**2+64; fp=3*u*u+2*u
    u=(u-f*pow(fp,-1,N))%N
print("f(u) mod 2^128 == 0:",(u**3+u**2+64)%N==0, " u odd:",u%2==1)
Xp,Yp,Zp=2*u,-u,8
print("on curve mod 2^128:",(Yp**2*Zp+Xp*Yp*Zp-Xp**3-Zp**3)%N==0)
# 2-torsion: affine (u/4,-u/8); inverse (x,-y-x) fixes it: -(-u/8)-u/4 = -u/8
xa=sp.Rational(1,4); ya=-sp.Rational(1,8)  # coefficients of u
print("inverse fixes P:",sp.simplify(-ya-xa-ya)==0)
print("reduction [2u:-u:8] mod 2 is [0:1:0]:",(Xp%2,(-u)%2,Zp%2))
