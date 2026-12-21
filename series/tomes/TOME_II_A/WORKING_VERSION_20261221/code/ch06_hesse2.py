# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 6: lem-p2-small-hesse-patterns, lem-p2-small-ternary-cubes, prop-p2-small-scalar-three: c_4, Delta and j of the Hesse family.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch06_hesse2.py    Needs: sympy
import sympy as sp
t=sp.symbols('t')
a1,a2,a3,a4,a6=3*t,0,t**3-1,0,0
b2=a1**2+4*a2; b4=2*a4+a1*a3; b6=a3**2+4*a6
b8=a1**2*a6+4*a2*a6-a1*a3*a4+a2*a3**2-a4**2
c4=sp.factor(b2**2-24*b4); D=sp.factor(-b2**2*b8-8*b4**3-27*b6**2+9*b2*b4*b6)
print(c4, D, sp.factor(c4**3/D))
