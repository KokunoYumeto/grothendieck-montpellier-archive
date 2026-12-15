"""Independent incidence control by edge families rather than induced vertex subsets."""
from itertools import combinations, chain,product
from collections import Counter
import json

def families(E):
    for i in range(1,len(E)+1):yield from combinations(E,i)
def d(F):return 2*len(set(chain.from_iterable(F)))-3*len(F)
def test(E):
    tight=set()
    for F in families(E):
        p=d(F)
        if p<=0:return None
        if p<=3 and len(F)>=2:tight.update(F)
    return tuple(sorted(set(E)-tight))
def columns(W):
    return [{(e[i],i):1 for i in (1,2)}|{(e[0],i):-1 for i in (1,2)} for e in W]
def lower(C):
    left=set(range(len(C)))
    while left:
        row,c=next((r,j) for j in left for r in C[j] if sum(r in C[k] for k in left)==1)
        assert abs(C[c][row])==1
        left.remove(c)
def count(n):
    a=b=c=m=0
    for k in range((2*n-1)//3+1):
        for E in combinations(list(combinations(range(n),3)),k):
            a+=1
            W=test(E)
            if W is None:continue
            b+=1
            if W:
                c+=1;m+=len(W)
                lower(columns(W))
    return [a,b,c,m]
def sharp(i,j):
    k=3-i-j
    P=[(0,1),(1,2),(2,4),(0,3),(3,4)]
    V=[(v,0) for v in range(5)]
    E=[tuple(sorted([V[a],V[b],(-1 if k==0 else a if k==1 else 5,t+1)])) for t,(a,b) in enumerate(P)]
    assert set(test(E))==set(E) and len(set(chain.from_iterable(E)))==10
    assert all((e[i],e[j])==(V[a],V[b]) for e,(a,b) in zip(E,P))

    for z in product(range(-2,3),repeat=5):
        if sum(z)!=1:continue
        if all(sum(c*((e[i]==v)-(e[j]==v)) for e,c in zip(E,z))==0 for v in V):
            assert z==(1,1,1,-1,-1)
            return z
    raise AssertionError
result=[count(n) for n in range(1,8)]
assert list(map(sum,zip(*result)))==[61078,31178,1515,3485]
bad=[tuple(map(int,s)) for s in ['135','146','236','245']]
assert test(bad) is None
assert all(v%2==0 for v in Counter(x for u in columns(bad) for x in u).values())
print(json.dumps(dict(rows=result,sharp=[sharp(i,j)for i,j in combinations(range(3),2)],bad_control='binary kernel at zero predimension')))

