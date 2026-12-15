"""Finite structural tests. No numerical model of singular-cofinality behaviour is asserted."""
from itertools import product
from datetime import datetime,timezone
from collections import Counter
import sys
print(datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
functions=list(product(range(2),repeat=2))
identity=(0,1)
def comp(f,g):return tuple(f[x] for x in g)
def trans(maps,i,j):
    a=identity
    for q in maps[i:j]:a=comp(q,a)
    return a
c=Counter()
# Four pairs of maps, without assuming any map is an injection.
for arrows in product(functions,repeat=8):
    c['chains']+=1
    u,v=arrows[::2],arrows[1::2]
    x=[comp(v[i],u[i]) for i in range(4)]
    z=[comp(u[i+1],v[i]) for i in range(3)]
    for a in range(4):
        for b in range(a+1,4):
            X=trans(x,a,b);Z=trans(z,a,b)
            c['pairs']+=1
            assert comp(u[b],comp(trans(x,a+1,b),v[a]))==Z
            assert comp(u[b],X)==comp(Z,u[a])
            assert comp(v[b],Z)==comp(trans(x,a+1,b+1),v[a])
# One old pair and one new pair with a limit step in between.
# Omitting the long equation leaves incompatible pairs of transitions.
for u0,v0,ul,vl,x1l,z0l in product(functions,repeat=6):
    long_equation=comp(ul,comp(x1l,v0))==z0l
    u_natural=comp(ul,comp(x1l,comp(v0,u0)))==comp(z0l,u0)
    v_natural=comp(vl,z0l)==comp(comp(vl,ul),comp(x1l,v0))
    if long_equation:
        assert u_natural and v_natural
        c['limit_comparisons']+=1
    elif not (u_natural and v_natural):c['control_no_limit_equation']+=1
assert c['control_no_limit_equation']>0
# Subset witnesses. Exhaust all families of subsets of size at most k containing
# every singleton and check that bounding singleton lists is exactly cofinality.
for n in range(2,6):
 for k in range(1,min(3,n)):
    D=[a for a in range(1<<n) if a.bit_count()<=k]
    S=[a for a in D if a.bit_count()==1]
    rest=[a for a in D if a not in S]
    for flags in product([0,1],repeat=len(rest)):
        B=S+[a for a,t in zip(rest,flags) if t]
        cofinal=all(any(t&b==t for b in B) for t in D)
        witnesses=all(any(all(s&b for s in S if s&t) for b in B) for t in D)
        assert cofinal==witnesses
        c['families']+=1
        c['cofinal_families']+=int(cofinal)
assert 0<c['cofinal_families']<c['families']
print(dict(c))
print('PASS. Finite compatibility and singleton tests only.')
