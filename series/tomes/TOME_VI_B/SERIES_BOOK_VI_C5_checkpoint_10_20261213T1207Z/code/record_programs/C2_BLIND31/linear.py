"""A non-thin positive control. F2 matrices are tuples of bit columns.
These are degree-zero complexes inside the full chain complex category."""
from functools import lru_cache
from itertools import product
from collections import Counter
import json

@lru_cache(None)
def matrices(a,b):
    return tuple(product(range(2**b),repeat=a))

@lru_cache(None)
def app(A,x):
    y=0
    for i,c in enumerate(A):
        if (x>>i)&1: y ^= c
    return y

def compose(A,B): return tuple(app(A,x) for x in B)
def weak(A,n): return {app(A,x) for x in range(2**len(A))}==set(range(2**n)) and len(A)==n
def image(A): return {app(A,x) for x in range(2**len(A))}
def kernel(A): return {x for x in range(2**len(A)) if not app(A,x)}
def hoco(d):
    (a,b,c,t),(i,k,l,j)=d
    # All matrices are over F2. The total homotopy-cofibre complex is
    # A --> B + C --> T, with maps (i,k), (l,j).
    left=tuple(i[x] | (k[x]<<b) for x in range(a))
    right=l+j
    return kernel(left)=={0} and image(left)==kernel(right) and len(image(right))==2**t

stats=Counter()
squares=[]
for a,b,c,t in product(range(2),range(2),range(2),range(3)):
    for i,k,l,j in product(matrices(a,b),matrices(a,c),matrices(b,t),matrices(c,t)):
        if compose(l,i)!=compose(j,k): continue
        stats['commutative_squares']+=1
        q=((a,b,c,t),(i,k,l,j))
        if not hoco(q): continue
        stats['homotopy_cocartesian']+=1
        assert weak(i,b)==weak(j,t)
        squares.append(q)

for (X,(i,k,l,j)),(Y,(I,K,L,J)) in product(squares,repeat=2):
    for a,b,c,t in product(*(matrices(x,y) for x,y in zip(X,Y))):
        if compose(b,i)!=compose(I,a) or compose(c,k)!=compose(K,a): continue
        if compose(t,l)!=compose(L,b) or compose(t,j)!=compose(J,c): continue
        stats['cube_maps']+=1
        w,x,y,z=[weak(m,d) for m,d in zip((a,b,c,t),Y)]
        if w and x and y:
            stats['forward_trigger']+=1
            assert z
        if z and x and y:
            stats['initial_trigger']+=1
            assert w
        if w and z:
            stats['branch_trigger']+=1
            assert x and y
        if not all((w,x,y,z)): stats['maps_with_nonweak_component']+=1

# Same strict pushout in zero-degree complexes, both legs F2 -> 0.
# Its derived pushout is F2[1]. The ordinary comparison to 0 misses H1.
bad=((1,0,0,0),((0,),(0,),(),()))
assert not hoco(bad)
stats['noncofibration_negative_control']=1
assert stats['initial_trigger']>0 and stats['maps_with_nonweak_component']>0
print(json.dumps(dict(stats),sort_keys=True,indent=2))
