# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 6: lem-p2-small-three-isogeny, prop-p2-small-unipotent-27: the 3-isogenous curve, its differential, c_4 and Delta.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch06_isog3.py    Needs: sympy
import sympy as sp
x,y,a1,a3=sp.symbols('x y a1 a3')
X=x+a1*a3/x+a3**2/x**2
Y=y-a3*(a1*x+2*a3)*y/x**3-a3*(a1*x+a3)**2/x**3
E1=Y**2+a1*X*Y+a3*Y-(X**3-5*a1*a3*X-a3*(a1**3+7*a3))
num=sp.numer(sp.together(E1))
src=y**2+a1*x*y+a3*y-x**3
print("E1 identity:",sp.rem(sp.Poly(sp.expand(num),y),sp.Poly(src,y)).is_zero)
d=sp.simplify((2*Y+a1*X+a3)-(2*y+a1*x+a3)*sp.diff(X,x))
print("differential:",sp.rem(sp.Poly(sp.expand(sp.numer(sp.together(d))),y),sp.Poly(src,y)).is_zero)
def inv(a1,a2,a3,a4,a6):
    b2=a1**2+4*a2; b4=2*a4+a1*a3; b6=a3**2+4*a6
    b8=a1**2*a6+4*a2*a6-a1*a3*a4+a2*a3**2-a4**2
    c4=b2**2-24*b4; Dl=-b2**2*b8-8*b4**3-27*b6**2+9*b2*b4*b6
    return sp.factor(c4),sp.factor(Dl)
print(inv(a1,0,a3,-5*a1*a3,-a3*(a1**3+7*a3)))
