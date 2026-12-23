# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: the exclusion of the trigonal case of degree three: the substitution, the expansion at Q' and the coefficient equations over F_2.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_trigonal.py    Needs: sympy
import sympy as sp
x,y,z,t,u,a,b,c,r,z0=sp.symbols('x y z t u a b c r z0')
G=[x,y,z,t,u,a,b,c,r,z0]
def m2(e,gens=G):
    P=sp.Poly(sp.expand(e),*gens)
    return sp.Poly(sp.Add(*[(cf%2)*sp.Mul(*[g**k for g,k in zip(gens,mo)]) for mo,cf in P.terms()]),*gens)
def iszero(e): return m2(e).is_zero
f=u*x**5+a*x**3+b*x**2+c*x
Gc=y**2+(1+t*x)*y+f
e=b+c**2+c*t
# 1. substitution y = z x^3 + 1 + (c+t)x + e x^2
ysub=z*x**3+1+(c+t)*x+e*x**2
lhs=sp.expand(Gc.subs(y,ysub))
target=z**2*x**3+u*x**2+(e**2+t*z)*x+z+a+t*e
q,rem=sp.div(sp.Poly(lhs,x,y,z,t,u,a,b,c,domain='ZZ'),sp.Poly(x**3,x,y,z,t,u,a,b,c,domain='ZZ'))
print("1. G(x, ysub) = x^3 * (cubic) mod 2:", iszero(rem.as_expr()), iszero(q.as_expr()-target))
# 2. expansion at Q'=(0,1): solve y = 1 + y1 x + y2 x^2 + O(x^3)
y1,y2=sp.symbols('y1 y2')
ser=sp.expand(Gc.subs(y,1+y1*x+y2*x**2))
P2=sp.Poly(ser,x)
c1=P2.coeff_monomial(x); c2=P2.coeff_monomial(x**2)
print("2. coefficient equations:",m2(c1,[x,y1,y2,t,u,a,b,c]).as_expr(),"|",m2(c2,[x,y1,y2,t,u,a,b,c]).as_expr())
s1=c+t  # claimed y1
print("   y1=c+t solves x^1:",iszero(c1.subs(y1,s1)), "; y2=b+c^2+ct solves x^2:", iszero(c2.subs({y1:s1,y2:b+c**2+c*t})))
# 3. totally ramified: z0^2 x^3 + u x^2 + (e^2+t z0) x + z0 + a + t e = z0^2 (x-r)^3
cub=z0**2*x**3+u*x**2+(e**2+t*z0)*x+z0+a+t*e
tot=z0**2*(x-r)**3
d=sp.Poly(sp.expand(cub-tot),x)
cx2=d.coeff_monomial(x**2); cx1=d.coeff_monomial(x); cx0=d.coeff_monomial(1)
print("3. x^2 coefficient:", m2(cx2).as_expr(), " (r=u/z0^2 makes it zero)")
# substitute r = u/z0^2 and clear denominators
cx1s=sp.together(cx1.subs(r,u/z0**2)); cx0s=sp.together(cx0.subs(r,u/z0**2))
n1=sp.numer(cx1s); n0=sp.numer(cx0s)
P=t*z**3+e**2*z**2+u**2; Q5=z**5+(a+t*e)*z**4+u**3
print("   x^1 numerator ~ P(z0):", m2(n1).as_expr(), "| P(z0)*z0^2 :", m2(sp.expand(P.subs(z,z0)*z0**2)).as_expr()==m2(n1).as_expr() or m2(sp.expand(P.subs(z,z0)*z0)).as_expr()==m2(n1).as_expr())
print("   x^0 numerator:", m2(n0).as_expr())
print("   Q5(z0)*z0^?:", [ (k, m2(sp.expand(Q5.subs(z,z0)*z0**k - n0)).is_zero) for k in range(0,3)])
for k in range(0,4):
    if m2(sp.expand(P.subs(z,z0)*z0**k - n1)).is_zero: print("   x^1 numerator = P(z0) z0^%d"%k)
# 4. P^2 + u Q5 = z^4 R
Dd=e**4+u*a+u*t*e; A=t*e**2+u
R=t**2*z**2+u*z+Dd
print("4. P^2+uQ5 = z^4 R:", iszero(P**2+u*Q5-z**4*R))
R1=t**2*Dd+u*A; R0=u**2*t**3+A*Dd; R2=A**2+u*t**5
print("5. t^3 P + (t^2 z + A) R = R1 z + R0:", iszero(t**3*P+(t**2*z+A)*R-(R1*z+R0)))
print("6. t^2 R0 + A R1 = u R2:", iszero(t**2*R0+A*R1-u*R2))
S=u**2+a**2*t**4+u*t**5+a*t**7+e*t**8
print("7. u^2 S = R1^2 + u t^5 R1 + e^4 t^2 R2:", iszero(u**2*S-(R1**2+u*t**5*R1+e**4*t**2*R2)))
fp=sp.diff(f,x)
expr=sp.expand(t**8*(fp.subs(x,1/t)**2+t**2*f.subs(x,1/t)))
print("8. S = t^8(f'(1/t)^2 + t^2 f(1/t)):", iszero(sp.expand(S-expr)))
e0=e.subs(t,0)
print("   t=0 case: P = (e z + u)^2:", iszero(P.subs(t,0)-(e0*z+u)**2))
