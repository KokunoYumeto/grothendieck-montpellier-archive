"""Finite checks of the comparisons in 44.3–4, independent of general proofs."""
from collections import defaultdict, deque, Counter
from itertools import combinations, product

def faces(n):
    alls = set()
    for i, pole in product(range(n),(-1,-2)):
        for k in range(1,4):
            alls.update(tuple(sorted(c)) for c in combinations((i,(i+1)%n,pole),k))
    return sorted(alls)

class Surface:
    def __init__(self,V,lt):
        # Chains of a height-two poset, with their increasing orders.
        self.V=V
        self.edges=[(x,y) for x,y in product(V,V) if lt(x,y)]
        self.flags=[(x,y,z) for x,y in self.edges for z in V if lt(y,z)]
        assert not any(lt(z,w) for x,y,z in self.flags for w in V)
        assert len(V)-len(self.edges)+len(self.flags)==2
        incid=defaultdict(list)
        for t in self.flags:
            for i in range(3):
                incid[t[:i]+t[i+1:]].append((t,(-1)**i))
        assert set(incid)==set(self.edges) and all(len(v)==2 for v in incid.values())
        # The dual adjacency constraints force the primitive top cycle.
        start=self.flags[0]
        c={start:1}
        q=deque([start])
        while q:
            t=q.popleft()
            for i in range(3):
                e=t[:i]+t[i+1:]
                for u,b in incid[e]:
                    if u==t: continue
                    sign=-b*((-1)**i)*c[t]
                    if u not in c:
                        c[u]=sign
                        q.append(u)
                    assert c[u]==sign
        assert len(c)==len(self.flags)
        assert all(sum(c[t]*k for t,k in v)==0 for v in incid.values())
        self.c=c
    def degree(self,target,f):
        # A collapsed edge maps to zero in the normalized top chains.
        edges=set(target.edges)
        assert all(f(x)==f(y) or (f(x),f(y)) in edges for x,y in self.edges)
        d=Counter()
        for t,k in self.c.items():
            u=tuple(map(f,t))
            if len(set(u))==3:d[u]+=k
        assert set(d)<=set(target.c)
        values={d[t]*k for t,k in target.c.items()}
        assert len(values)==1
        return values.pop()
    def size(self):
        return len(self.V),len(self.edges),len(self.c)

def lt(x,y):return set(x)<set(y)
def le(x,y):return x==y or lt(x,y)
def reverse(x,y):return lt(y,x)
def twlt(u,v):return u!=v and le(v[0],u[0]) and le(u[1],v[1])
def reduce4(x):return tuple(sorted(i if i<0 else i%4 for i in x))
def twmap(t):return tuple(map(reduce4,t))
data={}
for n in (4,8):
    p=faces(n)
    r=Surface(p,lt)
    o=Surface(p,reverse)
    tw=Surface(sorted([(x,x) for x in p]+r.edges),twlt)
    a=tw.degree(o,lambda t:t[0])
    b=tw.degree(r,lambda t:t[1])
    assert abs(a)==abs(b)==1
    print('Polygon size',n,'P and opposite (v,e,t)',r.size(),'Tw',tw.size(),'degrees',a,b)
    data[n]=(r,o,tw)
s,t=data[8],data[4]
degrees=[S.degree(T,f) for S,T,f in zip(s,t,[reduce4,reduce4,twmap])]
assert all(abs(d)==2 for d in degrees)
print('Reduction degrees on P, opposite, Tw',degrees,'obstruction to factorization of ±1 verified')

# Component labels for all functions of finite sets, including the empty one.
def maps(m,n):return product(range(n),repeat=m)
def comp(g,f):return tuple(g[x] for x in f)
def move(g,s,k):
    if s is None:return None
    u=comp(g,s)
    return u if len(set(u))>k else None
count=survive=collapse=natural=0
for k in (0,1,2):
    B=range(k+1)
    for p,q,r in product(range(4),repeat=3):
        for g in maps(p,q):
            for h in maps(q,r):
                for s in maps(len(B),p):
                    if len(set(s))<=k:continue
                    assert move(h,move(g,s,k),k)==move(comp(h,g),s,k)
                    if move(g,s,k) is None:collapse+=1
                    else:survive+=1
                    count+=1
            def delta(n,z):
                return tuple(i*n+z for i in B)
            Bg=tuple(i*q+g[z] for i in B for z in range(p))
            for z in range(p):
                assert move(Bg,delta(p,z),k)==delta(q,g[z])
                assert delta(p,z)[0]%p==z
                natural+=1
assert collapse>0 and survive>0
print('Composite label transfers',count,'first leg surviving',survive,'collapsed',collapse)
print('Naturality and splitting on selected labels',natural)
