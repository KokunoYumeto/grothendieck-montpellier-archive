# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 17: prop-ch17-zp: the values gamma_{p,i}=min_{j>=i} v_p(p^j/j!) and the minimizer formula, for p<=7 and i<600.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch17_gamma.py    Needs: none (Python 3)
# gamma_{p,i} = min_{j>=i} v_p(p^j/j!) ; test closed forms
def vp_fact(j,p):
    s=0; q=p
    while q<=j: s+=j//q; q*=p
    return s
def g(j,p): return j-vp_fact(j,p)
def gam(i,p,J=4000): return min(g(j,p) for j in range(i,J))
bad=0
for p in (2,3,5,7):
    for i in range(1,600):
        G=gam(i,p)
        # candidate: min over r of g(ceil(i/p^r)*p^r)
        cands=[]; r=0
        while p**r<=4*i+p:
            m=-(-i//p**r)*p**r; cands.append(g(m,p)); r+=1
        C=min(cands)
        # second candidate: digit formula ((p-2)j+s_p(j))/(p-1)
        if C!=G: bad+=1; print('mismatch',p,i,G,C)
    print(p,[gam(i,p) for i in range(1,30)])
print('mismatches',bad)
