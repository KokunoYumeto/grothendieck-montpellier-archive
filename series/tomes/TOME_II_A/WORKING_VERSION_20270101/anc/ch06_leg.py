# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 6: prop-p2-small-trivial-two: the 2-torsion and the points P, Q on the Legendre curve.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch06_leg.py    Needs: sympy
import sympy as sp
a,b,I=sp.symbols('a b I')
lam=a**2
def red(e):
    e=sp.expand(sp.together(e)); n,d=sp.fraction(sp.together(e))
    n=sp.expand(n).subs(I**2,-1); n=sp.expand(n).subs(b**2,1-a**2)
    for _ in range(4): n=sp.expand(sp.expand(n).subs({I**2:-1,b**2:1-a**2,I**3:-I,b**3:b*(1-a**2)}))
    d=sp.expand(d)
    for _ in range(4): d=sp.expand(sp.expand(d).subs({I**2:-1,b**2:1-a**2,I**3:-I,b**3:b*(1-a**2)}))
    return sp.simplify(n/d)
# Legendre y^2 = x(x-1)(x-lam) = x^3-(1+lam)x^2+lam x ; a1=a3=0,a2=-(1+lam),a4=lam
A2=-(1+lam); A4=lam
def add(P,Q):
    x1,y1=P; x2,y2=Q
    if sp.simplify(red(x1-x2))==0:
        l=(3*x1**2+2*A2*x1+A4)/(2*y1)
    else: l=(y2-y1)/(x2-x1)
    x3=l**2-A2-x1-x2; y3=-(l*(x3-x1)+y1)
    return (red(x3),red(y3))
P=(a,I*a*(a-1)); Q=(1+b,b*(1+b))
for nm,R in [("P",P),("Q",Q)]:
    print(nm,"on curve:",red(R[1]**2-(R[0]*(R[0]-1)*(R[0]-lam))))
print("2P:",add(P,P)); print("2Q:",add(Q,Q))
Pm_a=(-a,I*(-a)*(-a-1)); P2Q=add(P,(sp.Integer(1),sp.Integer(0)))
print("P(-a) vs P+2Q:",red(Pm_a[0]-P2Q[0]),red(Pm_a[1]-P2Q[1]))
Qm_b=(1-b,-b*(1-b)); Q2P=add(Q,(sp.Integer(0),sp.Integer(0)))
print("Q(-b) vs Q+2P:",red(Qm_b[0]-Q2P[0]),red(Qm_b[1]-Q2P[1]))
Pm_i=(a,-I*a*(a-1)); print("P(-i) = -P:", red(Pm_i[1]+P[1]))
# two-isogeny
x,y,aa,bb=sp.symbols('x y aa bb')
X=x+aa+bb/x; Y=y*(1-bb/x**2)
e=sp.expand(sp.numer(sp.together(Y**2-X*(X**2-2*aa*X+aa**2-4*bb))))
print("2-isogeny identity:",sp.rem(sp.Poly(e,y),sp.Poly(y**2-x*(x**2+aa*x+bb),y)).is_zero)
