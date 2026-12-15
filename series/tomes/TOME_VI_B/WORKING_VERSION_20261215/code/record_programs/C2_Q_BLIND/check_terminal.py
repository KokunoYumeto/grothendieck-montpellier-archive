"""Probe Cart(3) on the exact terminal cospan used in the counterexample."""
from itertools import product
from collections import Counter
from check_cart import (O, maps, quotient, compose, canonical_pullback,
                        marked, then, representatives, bijective)

G, one = O[2], O[1]
f = maps(G,one)[0]
p,q = canonical_pullback(f,f)
P = p[0]
flip = quotient((P,P,(1,0,3,2)))
assert p[2] == (0,0,1,1) and q[2] == (0,1,0,1)
assert marked(f,f,quotient(p),quotient(q))
# P x_G T -> P -> G on top, T -> G -> 1 below.
# Probe every small T -> G and all candidate corners through four free orbits.
for T in (O[0],G,O[3]):
    count=Counter()
    for k in maps(T,G):
        for S in (*O,(1,0,3,2,5,4,7,6)):
            for u,d in product(maps(S,P),maps(S,T)):
                if compose(u,q)!=compose(d,k):
                    continue
                second=marked(quotient(q),k,u,d)
                outer=marked(f,compose(k,f),compose(u,p),d)
                assert second==outer
                moved=compose(u,flip)
                assert marked(quotient(q),k,moved,d)==second
                assert compose(moved,p)==compose(u,p)
                if S:
                    assert moved!=u
                count['marked' if second else 'unmarked']+=1
                if second and then(u,q)!=then(d,k):
                    count['marked requiring representative correction']+=1
                if not second and len(S)==2*len(T):
                    count['right size but not marked']+=1
    print('PASS terminal cospan, T has',len(T)//2,'free orbits',dict(count))
# Positive and negative controls with same source, same lower map, same verticals.
identity = quotient((P,P,tuple(range(4))))
collapse = quotient((P,P,(0,3,0,3)))   # (x,y) -> (y,y)
k=maps(G,G)[0]
for u in (identity,flip,collapse):
    assert compose(u,q)==compose(q,k)
    assert marked(quotient(q),k,u,quotient(q)) == bijective(u)
    assert marked(f,f,compose(u,p),quotient(q)) == bijective(u)
assert compose(collapse,p)==quotient(q)!=quotient(p)
print('PASS identity and flip preserve markedness, collapse fails on both adjacent and outer squares')
