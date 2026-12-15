"""Exact controls for the two finite-source counterexamples and their limits.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root
"""
from itertools import product
from collections import deque,Counter
import json

def le(x,y):
    return x==y or (x%2==0 and abs(y-x)==1)
def pointwise(f,g):
    return all(le(x,y) for x,y in zip(f,g))
def test(n):
    J=range(n)
    F=[f for f in product(J,repeat=n)
       if all(le(f[i],f[j]) for i,j in product(J,repeat=2) if le(i,j))]
    start=tuple(J)
    dist={start:0}
    q=deque([start])
    while q:
        u=q.popleft()
        for v in F:
            if v not in dist and (pointwise(u,v) or pointwise(v,u)):
                dist[v]=dist[u]+1
                q.append(v)
    assert len(dist)==len(F) and dist[(0,)*n]==n-1
    return {'vertices':n,'maps':len(F),'layers':sorted(Counter(dist.values()).items()),'id_to_zero':dist[(0,)*n]}
def act(change):
    # A natural component from an identity action to a new object
    # with trivial action must be a fixed point for precomposition.
    return [j for j in range(2) if (j+change)%2==j]
def actionlabels():
    # Natural components on old objects with fixed comparable J values.
    return [(a,b,k) for a,b,k in product(range(2),repeat=3) if (a+k)%2==(k+b)%2]
d={'fences':[test(n) for n in (3,4,5,6)],'old_labels':actionlabels(),'free':act(1),'trivial':act(0)}
assert not d['free'] and len(d['trivial'])==2 and all(a==b for a,b,k in d['old_labels'])
assert d['fences'][-1]['id_to_zero']>4 and d['fences'][-2]['id_to_zero']==4
# In the parallel-arrow category the cycle is [f]-[g]. Every map into
# any thin category coequalizes it. The identity of the source does not.
def cycle(u,v):return [int(k==u)-int(k==v) for k in range(2)]
d['thin_target']=[cycle(i,i) for i in range(2)]
d['parallel_target']=cycle(0,1)
assert not any(map(any,d['thin_target'])) and any(d['parallel_target'])
print(json.dumps(d,indent=2))

