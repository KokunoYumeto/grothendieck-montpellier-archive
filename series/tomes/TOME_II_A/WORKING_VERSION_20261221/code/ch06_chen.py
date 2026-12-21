# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 6: lem-p2-small-marked-eight: the sextic Phi_E as a norm, a_E^3-b_E^2=(c^3-d^2)Phi_E^4, and the determinant of Chen's coordinate change.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch06_chen.py    Needs: sympy
import sympy as sp
t,A,B,th,c,d=sp.symbols('t A B theta c d')
q=t**2-sp.Rational(2,3)*th*t-(2*th**2+A)/9
cub=th**3+A*th+B
Phi=sp.resultant(cub,sp.expand(q),th)   # = prod q_theta (monic cubic) 
Phi=sp.expand(Phi.subs({A:-27*c,B:-54*d}))
claim=t**6-15*c*t**4-40*d*t**3-45*c**2*t**2-24*c*d*t+27*c**3-32*d**2
print("Phi matches:",sp.expand(Phi-claim)==0)
aE=(c*t**8+8*d*t**7+28*c**2*t**6+56*c*d*t**5+(-42*c**3+112*d**2)*t**4+56*c**2*d*t**3
    +(252*c**4-224*c*d**2)*t**2+(264*c**3*d-256*d**3)*t+81*c**5-80*c**2*d**2)
bE=(d*t**12+12*c**2*t**11+66*c*d*t**10+(44*c**3+176*d**2)*t**9+495*c**2*d*t**8+792*c**4*t**7
    +924*c**3*d*t**6+(-2376*c**5+3168*c**2*d**2)*t**5+(-5841*c**4*d+6336*c*d**3)*t**4
    +(-1188*c**6-4224*c**3*d**2+5632*d**4)*t**3+(-4158*c**5*d+4224*c**2*d**3)*t**2
    +(-2916*c**7+4464*c**4*d**2-1536*c*d**4)*t-1215*c**6*d+2240*c**3*d**3-1024*d**5)
print("a^3-b^2 = (c^3-d^2)Phi^4:",sp.expand(aE**3-bE**2-(c**3-d**2)*claim**4)==0)
Dc=-4*A**3-27*B**2; gam=-(3*th**2+A)
print("coef identity:",sp.rem(sp.expand((6*A*th**2-9*B*th+4*A**2)*gam-Dc),cub,th))
