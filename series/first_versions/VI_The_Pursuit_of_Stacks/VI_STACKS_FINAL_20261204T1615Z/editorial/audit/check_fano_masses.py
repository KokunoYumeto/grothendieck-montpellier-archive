"""Independent integer-kernel check for all ordered Fano planes."""
from itertools import permutations,combinations
from math import gcd
from collections import Counter

def bezout(a,b):
    old,new=(a,1,0),(b,0,1)
    while new[0]:
        q=old[0]//new[0]
        old,new=new,tuple(x-q*y for x,y in zip(old,new))
    return old if old[0]>0 else tuple(-x for x in old)
natural=[]
for a,b,c in permutations(range(1,8),3):
    if c != a^b:
        natural.append((a,b,a^b,c,c^a,c^b,c^a^b))
planes=set(tuple(sorted((x,y,x^y))) for x,y in combinations(range(1,8),2))
representatives=[(1,2,3,4)+tail for tail in permutations((5,6,7))]+[(1,2,4)+tail for tail in permutations((3,5,6,7))]
def compute(order):
    triples=[sorted(pl,key=order.index) for pl in sorted(planes)]
    ranks=list(permutations(range(3))); columns=[]
    for n in natural:
        induced=[ranks.index(tuple(sorted(range(3), key=lambda j:n.index(t[j])))) for t in triples]
        columns.append([int(s==v)-int(s==induced[0]) for v in induced[1:] for s in range(6)]+[1])
    pivot=0
    for row in range(36):
        index=next((i for i in range(pivot,len(columns)) if columns[i][row]),None)
        if index is None:continue
        columns[index],columns[pivot]=columns[pivot],columns[index]
        for i in range(pivot+1,len(columns)):
            a,b=columns[pivot],columns[i];x,y=a[row],b[row]
            if y:
                if y%x==0:columns[i]=[v-y//x*u for u,v in zip(a,b)]
                else:
                    g,s,t=bezout(x,y)
                    columns[pivot]=[s*u+t*v for u,v in zip(a,b)]
                    columns[i]=[x//g*v-y//g*u for u,v in zip(a,b)]
        pivot+=1
    return pivot,gcd(*(c[-1] for c in columns[pivot:]))
counts=Counter()
for rep in representatives:
    rank,mass=compute(rep)
    assert rank==30
    counts[mass]+=1
    print(''.join(map(str,rep)),rank,mass)
assert counts=={1:8,2:22}
