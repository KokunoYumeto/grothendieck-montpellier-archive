"""Exhaustive small triangular presentations by signed partial Latin squares.
Generate only full-rank mod-2 row supports first. No group oracle used."""
from itertools import combinations, permutations,product
from collections import Counter
from math import prod

def parity(a):return (-1)**sum(i>j for k,i in enumerate(a) for j in a[k+1:])
def det(A):
    return sum(parity(s)*prod(a[j] for a,j in zip(A,s)) for s in permutations(range(len(A))))
def slots(n):
    inds=range(1,n+1)
    choices={}
    for i in inds:choices[i,]=[(k,k,i) for j in inds if j!=i for k in (j,-j)]
    for i,j,k in combinations(inds,3):choices[i,j,k]=[(i,b,c) for b in (j,-j) for c in (k,-k)]
    return choices

def closure(n,rels):
    base=list(range(-n,n+1))
    # x y = z forces x=z y^-1, y=x^-1 z; inverse pairs are included.
    eqs=[(0,i,i) for i in base]+[(i,0,i) for i in base]+[(i,-i,0) for i in base]
    for r in rels:
        for w in (r,tuple(-i for i in r[::-1])):
            a,b,c=w
            eqs.extend([(a,b,-c),(b,c,-a),(c,a,-b)])
    val={i:i for i in base}
    while True:
        if not any(val.values()):return True
        merged=False
        def unify(u,v):
            nonlocal merged
            a,b=val[u],val[v]
            if a==b:return
            if a==0:a,b=b,a
            for key in base:
                if val[key]==a:val[key]=b
            merged=True
        for i in base:
            for j in range(i+1,n+1):
                if val[i]==val[j]:unify(-i,-j)
        if merged:continue
        tabs=[]
        for i,j,k in [(0,1,2),(0,2,1),(1,2,0)]:
            tab={}
            for e in eqs:
                unify(tab.setdefault((val[e[i]],val[e[j]]),e[k]),e[k])
                if merged:break
            if merged:break
            tabs.append({k:val[v] for k,v in tab.items()})
        if merged:continue
        T=tabs[0]
        # Associativity applied to all defined corners; derive the fourth.
        new=set()
        for (a,b),d in T.items():
            for c in set(val.values()):
                if (b,c) not in T:continue
                e=T[b,c]
                if (d,c) in T:
                    if (a,e) in T:unify(T[d,c],T[a,e])
                    else:new.add((a,e,T[d,c]))
                elif (a,e) in T:new.add((d,c,T[a,e]))
        if merged:continue
        if not new:return False
        for a,b,c in new:
            eqs.extend([(a,b,c),(-b,-a,-c),(c,-b,a),(-a,c,b),(-c,a,-b),(b,-c,-a)])

def row(r,n):return tuple(r.count(i)-r.count(-i) for i in range(1,n+1))
for n in range(1,5):
    ch=slots(n);t=Counter();first=None
    for keys in combinations(ch,n):
        if not det([row(k,n) for k in keys])%2:continue
        for R in product(*(ch[k] for k in keys)):
            if abs(det([row(r,n) for r in R]))!=1:continue
            t['matrices']+=1
            for Z in product(*([r] if r[0]==r[1] else [r,r[::-1]] for r in R)):
                ok=closure(n,Z)
                t['trivial' if ok else 'unresolved']+=1
                if not ok and first is None:first=Z
    print(n,t,first,flush=True)

