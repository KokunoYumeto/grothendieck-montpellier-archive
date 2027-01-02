# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 6: prop-p2-small-trivial-two: the same identities at three sample parameters.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch06_leg2.py    Needs: sympy
import sympy as sp
for aval in [sp.Rational(1,3), sp.Rational(2,7), sp.Rational(5,11)]:
    a=aval; lam=a**2; b=sp.sqrt(1-lam); I=sp.I
    A2=-(1+lam); A4=lam
    def add(P,Q):
        x1,y1=P; x2,y2=Q
        if sp.simplify(x1-x2)==0: l=(3*x1**2+2*A2*x1+A4)/(2*y1)
        else: l=(y2-y1)/(x2-x1)
        x3=l**2-A2-x1-x2; y3=-(l*(x3-x1)+y1)
        return (sp.nsimplify(sp.radsimp(sp.simplify(x3))),sp.nsimplify(sp.radsimp(sp.simplify(y3))))
    Q=(1+b,b*(1+b)); print(a,"2Q =",add(Q,Q))
