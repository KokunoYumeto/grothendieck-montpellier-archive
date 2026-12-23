# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 6: prop-p2-native-hesse-twelve: the 3-torsion of the Hesse family, its discriminant and c_4, and the cubic resolvent.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch06_hesse.py    Needs: sympy
import sympy as sp
t,z,x=sp.symbols('t z x')
zeta=sp.Rational(-1,2)+sp.sqrt(3)*sp.I/2
eta=2*zeta+1
A=-27*t*(t**3+8); B=54*(t**6-20*t**3-8)
f=x**3+A*x+B
pts=[(-9*t**2, 12*eta*(t**3-1)),(-9*t**2,-12*eta*(t**3-1))]
for j in range(3):
    zj=zeta**j; zmj=zeta**(-j)
    X=3*t**2+12*(t*zj+zmj); Y=36*(t**2*zj+t*zmj+1)
    pts+= [(X,Y),(X,-Y)]
ok_curve=[sp.simplify(sp.expand(Y**2-f.subs(x,X)))==0 for X,Y in pts]
psi3=3*x**4+6*A*x**2+12*B*x-A**2
ok_div=[sp.simplify(sp.expand(psi3.subs(x,X)))==0 for X,Y in pts]
print("on curve:",ok_curve); print("3-division:",ok_div)
Delta=sp.factor(-16*(4*A**3+27*B**2)); print("Delta =",Delta)
print("c4 =",sp.factor(-48*A))
q=sp.factor(sp.expand(sp.cancel((psi3/3).subs(x,z+3*t**2))))
print("psi3/3 at x=z+3t^2:",q)
print("cubic check:",sp.factor(sp.expand(sp.cancel(sp.expand((psi3/3).subs(x,z+3*t**2))/(z+12*t**2)))))
