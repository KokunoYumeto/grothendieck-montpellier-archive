# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: thm-p3a-theta-ordinary-through-23: for every p in {5,...,23} and every nonempty support, a weight vector with a unique optimal assignment (exact integer costs).
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_prime_hasse_assignments.py    Needs: numpy, scipy
import random, json, sys, time
import numpy as np
from scipy.optimize import linear_sum_assignment
BIG=10**7
def solve(C):
    r,c=linear_sum_assignment(C)
    return int(round(C[r,c].sum())), list(c)
def certify(p,mask,rng,tries=4000):
    m=(p-1)//2
    S={0}
    for d in range(1,m+1):
        if mask>>(d-1)&1: S|={d%p,(-d)%p}
    allowed=np.array([[((j-i)%p) in S for j in range(p)] for i in range(p)])
    for _ in range(tries):
        w=[rng.randint(0,60) for _ in range(p)]
        C=np.full((p,p),BIG,dtype=np.int64)
        for i in range(p):
            for j in range(p):
                if allowed[i,j]: C[i,j]=w[(2*i-j)%p]
        best,s=solve(C)
        if best>=sum(w): continue
        if any(not allowed[i,s[i]] for i in range(p)): continue
        uniq=True
        for i in range(p):
            C2=C.copy(); C2[i,s[i]]=BIG
            b2,s2=solve(C2)
            if b2<=best: uniq=False;break
        if uniq: return {"w":[int(x) for x in w],"s":[int(x) for x in s],"cost":int(best),"id":int(sum(w))}
    return None
rng=random.Random(20261221)
out={}
for p in [5,7,11,13,17,19,23]:
    m=(p-1)//2; t=time.time(); fails=[]; certs={}
    for mask in range(1,2**m):
        c=certify(p,mask,rng)
        if c is None: fails.append(mask)
        else: certs[mask]=c
    out[p]=certs
    print(f"p={p}: supports {2**m-1}, certified {len(certs)}, failed {fails[:10]} ({time.time()-t:.1f}s)",flush=True)
json.dump({str(p):{str(k):v for k,v in c.items()} for p,c in out.items()},open('prime_hasse_certs.json','w'))

def orbits(p):
    m=(p-1)//2; seen=set(); n=0
    for mask in range(1,2**m):
        if mask in seen: continue
        n+=1
        for u in range(1,p):
            S=[d for d in range(1,m+1) if mask>>(d-1)&1]
            img=0
            for d in S:
                e=(u*d)%p; e=min(e,p-e); img|=1<<(e-1)
            seen.add(img)
    return n
print("unit orbits:",[orbits(p) for p in [5,7,11,13,17,19,23]])
