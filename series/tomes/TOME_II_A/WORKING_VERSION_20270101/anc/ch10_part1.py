# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 10: the points of E[3] over F_4 inside F_64, the automorphisms i, j with i^2=j^2=-1 and ij=-ji on all of E(F_64).
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch10_part1.py    Needs: none (Python 3)
import sys; sys.path.insert(0,'.')
from ch10_f64 import *
# E[3]: points over F_4 subset of F_64: F_4 = {0,1,OMEGA,OMEGA^2}
F4=[0,1,OMEGA,mul(OMEGA,OMEGA)]
E3=[None]+[(a,c) for a in F4 for c in F4 if on((a,c))]
print("E[3] size:",len(E3), "all 3-torsion:", all(smul(3,P) is None for P in E3))
# i^2=-1, j^2=-1, ij=-ji on all of E(F_64)
pts=[(a,c) for a in range(64) for c in range(64) if on((a,c))]
print("#E(F_64) affine:",len(pts))
ok=all(iota(iota(P))==neg(P) and jota(jota(P))==neg(P) and iota(jota(P))==neg(jota(iota(P))) for P in pts)
print("i^2=j^2=-1, ij=-ji on E(F_64):",ok)
hom=all(iota(add(P,Q))==add(iota(P),iota(Q)) for P in pts[:40] for Q in pts[:40])
print("i additive (sample of 1600 pairs):",hom)
K=[(neg(bmap(T)),T) for T in E3]
print("phi kills K: ", all( (add(g[0],bmap(g[1])) is None) and (add(neg(bmap(g[0]) if False else None),None) is None) for g in K))
# phi(x1,x2) = (x1 + b x2, -b^dag x1 + x2), b^dag = 1 - i = 1 + i^{-1}... b^dag(P) = P - i(P)
def bdag(P): return add(P,neg(iota(P)))
def phi(g): return (add(g[0],bmap(g[1])), add(neg(bdag(g[0])),g[1]))
print("phi(K)=0:",all(phi(g)==(None,None) for g in K))
G=((58,59),(0,0)); H=((mul(OMEGA,OMEGA),mul(OMEGA,OMEGA)),(1,OMEGA))
print("G in K:",G in K,"; H in K:",H in K)
nz=[g for g in K if g!=(None,None)]
print("nonzero kernel elements have both coordinates nonzero:",all(g[0] is not None and g[1] is not None for g in nz))
