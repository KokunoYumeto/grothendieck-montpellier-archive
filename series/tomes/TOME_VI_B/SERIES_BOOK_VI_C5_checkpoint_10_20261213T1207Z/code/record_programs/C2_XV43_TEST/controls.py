"""Small finite checks on the input data. Run with Python 3 without -O."""
from functools import cache
from itertools import product

def chains(m,n):
    return (x for x in product(range(n+1),repeat=m+1) if tuple(sorted(x))==x)

def le(x,y):
    return all(a<=b for a,b in zip(x,y))

def margins():
    u=(0,2)
    adjoints=[]
    for f in chains(2,1):
        left=all((f[y]<=x)==(y<=u[x]) for y in range(3) for x in range(2))
        right=all((x<=f[y])==(u[x]<=y) for y in range(3) for x in range(2))
        if left or right: adjoints.append((f,left,right))
    assert adjoints==[((0,0,1),False,True),((0,1,1),True,False)]
    print('both adjoints',adjoints)
    for n in range(5):
        for j in range(3):
            # The lift of a constant functor on [n] along the endpoint inclusion.
            k=sum(all(u[i]==j for i in f) for f in chains(n,1))
            assert k==int(j!=1)
    print('target objects 0, 1, 2 have respectively 1, 0, 1 constant lift, n=0,...,4')

def controls(sh):
    sim=sh in ['simplex','finite']
    @cache
    def hom(m,n):
        if sh=='simplex': return tuple(chains(m,n))
        if sh=='finite': return tuple(product(range(n+1),repeat=m+1))
        vals=product(range(-2,m),repeat=n)
        if sh=='cartesian': return tuple(vals)
        return tuple(w for w in vals if (v:=tuple(x for x in w if x>=0))==tuple(sorted(set(v))))
    def comp(g,f):
        if sim: return tuple(g[j] for j in f)
        return tuple(f[j] if j>=0 else j for j in g)
    def add(v,m,n):
        return v+(n+1 if sim else m,)
    def old(n):
        return tuple(range(n+1)) if sim else tuple(range(n))+(-2,)
    def other(n):
        return (n+1,) if sim else tuple(range(n))+(-1,)
    def arrows(n,k):
        return [(z,f) for z in range(k+1) for f in hom(z,n)]
    def restrict(S,v,m):
        return {(z,h) for z,h in arrows(m,2) if (z,comp(v,h)) in S}
    def ext(S,m):
        return {(z,comp(old(m),t)) for z,t in S}
    def sieves(n):
        # Generate every sieve on the truncated category by joins of principals.
        sums={frozenset()}
        for z,v in arrows(n,2):
            base={(k,comp(v,h)) for k,h in arrows(z,2)}
            sums.update({p.union(base) for p in sums})
        return sums
    checks,flags,vs,closed,bad=0,0,0,0,0
    for n in [0,1]:
        for S in sieves(n):
            flags+=1
            R=ext(S,n)
            assert restrict(R,old(n),n)==S
            assert restrict(R,other(n),0 if sim else n)==set()
            for z,h in R:
                for k,r in arrows(z,2):
                    assert (k,comp(h,r)) in R
                    closed+=1
            for m,v in arrows(n,1):
                vp=add(v,m,n)
                assert vp in hom(m+1,n+1)
                assert ext(restrict(S,v,m),m)==restrict(R,vp,m+1)
                assert comp(vp,old(m))==comp(old(n),v)
                assert comp(vp,other(m))==(other(n) if sim else comp(other(n),v))
                if sim:
                    # Deliberately wrap the new input back to the old 0.
                    altered=(0,)*(m+2)
                else:
                    # Deliberately fix the last output at 0.
                    altered=v+(-2,)
                bad+=int(ext(restrict(S,v,m),m)!=restrict(R,altered,m+1))
                vs+=1
                for a in range(3):
                    for u in hom(n,a):
                        up=(u+(a,) if sim else u)
                        assert up in hom(n+1,a)
                        assert comp(up,vp)==(comp(u,v)+(a,) if sim else comp(u,v))
                        assert comp(up,old(n))==u
                        assert comp(up,other(n))==((a,) if sim else u)
                        checks+=1
    assert bad
    square=3 if sim else 2
    assert len(hom(0,square))==len(hom(0,1))**2==4
    sizes=(len(hom(1,square)),len(hom(1,1))**2)
    assert sizes==dict(simplex=(10,9),finite=(16,16),cube=(8,9),cartesian=(9,9))[sh]
    print(sh,'sieves',flags,'precompositions',closed,'pullback equalities',vs,'target checks',checks,'bad endpoint breaks',bad,'square counts',sizes)

def classifier():
    # Subobjects of U in V, and every pair of endpoint functions on a finite source.
    count=0
    for n in range(6):
        for inside in product(range(3),repeat=n):
            U={i for i in range(n) if inside[i]}
            S={i for i in range(n) if inside[i]==2}
            char=[int(j in S) for j in range(n)]
            assert {i for i in U if char[i]}==S
            count+=1
    print('classifier extensions',count)
    lift=neg=0
    for n in range(4):
        for m in range(4):
            for p in product(range(m),repeat=n):
                if set(p)!=set(range(m)):
                    neg+=1
                    continue
                s=[p.index(i) for i in range(m)]
                H={(x,t):(s[p[x]] if t else x) for x in range(n) for t in range(2)}
                assert all(p[H[x,t]]==p[x] for x,t in H)
                assert all(p[s[y]]==y for y in range(m))
                lift+=1
    print('set projections with sections and relative homotopy',lift,'without section',neg)
if __name__=='__main__':
    margins()
    classifier()
    for sh in ['simplex','finite','cube','cartesian']: controls(sh)
