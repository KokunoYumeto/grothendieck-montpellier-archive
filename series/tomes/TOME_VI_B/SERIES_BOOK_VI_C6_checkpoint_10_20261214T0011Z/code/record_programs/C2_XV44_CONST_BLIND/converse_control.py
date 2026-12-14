from itertools import product
from collections import Counter
V = [1,2,4,8]
s,t = 16,32
E = [a|b for a,b in zip(V,V[1:]+V[:1])]
Y = V+E
P = set(Y+[s,t]+[x|z for x,z in product(Y,[s,t])])
def le(x,y):
    return (x & y)==x
D = [(w,e) for w,e in product(V,E) if le(w,e)]
def const(a): return {x:a for x in Y}
def join(a): return {x:x|a for x in Y}
path = [const(s),join(s),join(0),join(t),const(t),
        const(t|1),const(1),const(s|1),const(s)]
for j in path:
    assert set(j.values())<=P and all(le(j[w],j[e]) for w,e in D)
gamma = {}
for i,e in enumerate(E):
    gamma[V[i],e] = 1
    gamma[V[(i+1)%4],e] = -1
assert sum(gamma.values())==0 and gamma[1,3]==1
chain = Counter()
for a,b in zip(path,path[1:]):
    sign=1
    if not all(le(a[x],b[x]) for x in Y):
        a,b=b,a
        sign=-1
    assert all(le(a[x],b[x]) for x in Y)
    for (w,e),coeff in gamma.items():
        for k,L in [(1,(a[w],a[e],b[e])),(-1,(a[w],b[w],b[e]))]:
            if len(set(L))==3:
                chain[L]+=k*coeff*sign
boundary=Counter()
for (i,j,k),v in chain.items():
    boundary[j,k]+=v
    boundary[i,k]-=v
    boundary[i,j]+=v
assert all(v==0 for v in boundary.values())
assert all(abs(v)==1 for v in chain.values())
assert len(P)==26 and len(chain)==48 and abs(chain[1,3,19])==1
for A,B in product(range(64),repeat=2):
    def grade(a): return 0 if a==0 else 1 if a in P else 2
    if le(A,B): assert grade(A)<=grade(B)
print(len(P),sum(le(a,b) for a,b in product(P,P)),len(chain),chain[1,3,19])
# Target R0, encoded by lower values 0,2 and upper values 1,3.
U = {x:i for x,i in zip([1,3,2,6,4,12,8,9],[0,1,2,3,0,0,0,0])}
allowed = {(0,1),(0,3),(2,1),(2,3)}
assert all(U[w]==U[e] or (U[w],U[e]) in allowed for w,e in D)
img = Counter()
for (w,e),k in gamma.items():
    if U[w]!=U[e]: img[U[w],U[e]]+=k
assert dict(img)=={(0,1):1,(2,1):-1,(2,3):1,(0,3):-1}
n=0
for a,c in product(P,P):
    top=[b for b in P if le(a,b) and le(c,b)]
    if top:
        assert (a|c) in P and all(le(a|c,b) for b in top)
        n+=len(top)**2
print(n)
