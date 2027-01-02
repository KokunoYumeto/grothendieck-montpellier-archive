# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: the small-prime coefficient checks of the ordinary-theta appendix (degrees 5 to 13), by direct path enumeration.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_small_prime_coefficients.py    Needs: none (Python 3)
# Direct coefficient extraction for det(a_{r-j} x_{2r-j}) over Z/l (Ch. 9 appendix, degrees 5-13); fresh code.
import sys
from collections import defaultdict
def coeff(l,alpha,zero=()):
    m=(l-1)//2
    cls=lambda d: min(d%l,(-d)%l)
    need=list(alpha); used=[False]*l; acc=defaultdict(int); paths=[0]
    expo=[0]*(m+1)
    def rec(r):
        if r==l:
            paths[0]+=1; acc[tuple(expo[1:])]+=1; return
        for k in range(l):
            if need[k]==0: continue
            j=(2*r-k)%l
            if used[j]: continue
            d=cls(r-j)
            if d in zero: continue
            need[k]-=1; used[j]=True; expo[d]+=1
            rec(r+1)
            need[k]+=1; used[j]=False; expo[d]-=1
    rec(0)
    par={e:c%2 for e,c in acc.items() if c%2}
    return paths[0],par
def mono(l,spec):
    a=[0]*l
    for i,e in spec.items(): a[i%l]+=e
    return a
def show(par):
    out=[]
    for e in sorted(par):
        out.append("*".join(f"a{d+1}^{x}" for d,x in enumerate(e) if x) or "1")
    return " + ".join(out) if out else "0"
def P(*terms,m):
    # terms: dicts {d:exp}
    s=set()
    for t in terms:
        e=tuple(t.get(d,0) for d in range(1,m+1)); s^={e}
    return {e:1 for e in s}
ok=True
# l=5
n,c=coeff(5,mono(5,{2:2,4:2,3:1})); r=c==P({1:2},m=2); ok&=r; print("l=5 [Q5]D:",show(c),r)
# l=7
n,c=coeff(7,mono(7,{2:2,6:2,3:1,4:1,5:1})); r=c==P({1:2},{2:4},m=3); ok&=r; print("l=7 [Q7]D:",show(c),r)
n,c=coeff(7,mono(7,{0:7})); r=c==P({1:2,2:2,3:2},m=3); ok&=r; print("l=7 [x0^7]D:",show(c),r)
# l=11
Q=mono(11,{2:2,10:2,3:1,4:1,5:1,6:1,7:1,8:1,9:1}); R=mono(11,{3:2,4:2,5:1,6:1,7:1,8:2,9:2}); T=mono(11,{5:5,6:1,7:5})
for name,mon,exp,npaths in [("Q",Q,P({1:2},{2:6},{3:4,4:2},{2:2,4:2,5:2},{2:2,3:2,4:4},{1:4,4:4},m=5),11528),
                            ("R",R,P({2:4},{3:2,4:4},{3:6,5:2},{1:2,2:2,5:2},m=5),3432),
                            ("T",T,P({1:2,2:2,3:2,4:2},m=5),11)]:
    n,c=coeff(11,mon); r=(c==exp and n==npaths); ok&=r; print(f"l=11 [{name}]D: paths {n} (text {npaths}); {show(c)}; match {r}")
# l=13
Q=mono(13,{0:2,1:2,4:3,7:3,10:3}); R=mono(13,{3:5,4:1,7:1,10:1,11:5}); T=mono(13,{6:6,7:1,8:6})
n,c=coeff(13,Q); print("l=13 [Q]D unrestricted: paths",n,"(text 3770);",show(c)); ok&=(n==3770)
n,c=coeff(13,Q,zero=(2,)); r=(c==P({1:8},{1:2,4:4,5:6},m=6) and n==476); ok&=r; print("l=13 [Q]D at a2=0: paths",n,"(text 476);",show(c),r)
n,c=coeff(13,R); r=(c==P({4:4,5:2,6:4},{2:2,3:2,4:2,5:2,6:2},m=6) and n==312); ok&=r; print("l=13 [R]D: paths",n,"(text 312);",show(c),r)
n,c=coeff(13,T); r=(c==P({1:2,2:2,3:2,4:2,5:2},m=6) and n==13); ok&=r; print("l=13 [T]D: paths",n,"(text 13);",show(c),r)
# coefficient of the coordinate product is 1
for l in (5,7,11,13):
    n,c=coeff(l,[1]*l); r=(c=={(0,)*((l-1)//2):1}); ok&=r; print(f"l={l} [prod x_i]D = {show(c)}",r)
# support tables: every nonempty support's orbit under multiplication by units has a representative row whose coefficient restricted to S is a single nonzero monomial
def restrict(par,S,m):
    return {e:1 for e in par if all(e[d-1]==0 or d in S for d in range(1,m+1))}
def orbit_reps_ok(l,coeffs):
    m=(l-1)//2; seen=set(); allok=True; norb=0
    for mask in range(1,1<<m):
        S=frozenset(d for d in range(1,m+1) if mask>>(d-1)&1)
        if S in seen: continue
        norb+=1
        orb=set()
        for u in range(1,l):
            orb.add(frozenset(min((u*d)%l,(-u*d)%l) for d in S))
        seen|=orb
        # some member of the orbit, some coefficient, restricted is a single monomial in S
        found=False
        for T_ in orb:
            for name,par in coeffs:
                if name=="Qa2=0" and 2 in T_: continue
                rr=restrict(par,T_,m)
                if len(rr)==1: found=True;break
            if found: break
        allok&=found
    return norb,allok
c11=[(nm,coeff(11,mn)[1]) for nm,mn in (("Q",mono(11,{2:2,10:2,3:1,4:1,5:1,6:1,7:1,8:1,9:1})),("R",mono(11,{3:2,4:2,5:1,6:1,7:1,8:2,9:2})),("T",mono(11,{5:5,6:1,7:5})))]
print("l=11 support orbits (count, each has a single-monomial coefficient):",orbit_reps_ok(11,c11))
c13=[("Qa2=0",coeff(13,mono(13,{0:2,1:2,4:3,7:3,10:3}),zero=(2,))[1]),("R",coeff(13,mono(13,{3:5,4:1,7:1,10:1,11:5}))[1]),("T",coeff(13,mono(13,{6:6,7:1,8:6}))[1])]
# for l=13 the Q identity is valid only on supports with a2=0, handled by restrict (S without 2 kills a2 terms anyway)
print("l=13 support orbits (count, each has a single-monomial coefficient):",orbit_reps_ok(13,c13))
print("ALL:",ok)
