"""Small structural checks for XV, 8.1. No finite cutoff is treated as an infinite cardinal."""
from itertools import combinations, product, chain


def subsets(s):
    s=tuple(s)
    return (frozenset(t) for n in range(len(s)+1) for t in combinations(s,n))


def path_closure(R):
    C=set(R)
    while True:
        T=C|{(v,v) for x in C for v in x}|{(a,d) for a,b in C for c,d in C if b==c}
        if T==C: return frozenset(T)
        C=T


def category_test():
    # For the chain on four objects, compare generation with intersection
    # of all subcategories containing the chosen relations.
    X={(x,y) for x in range(4) for y in range(x,4)}
    sub=[s for s in subsets(X) if all((x,x) in s and (y,y) in s for x,y in s)
         and all((x,z) in s for x,y in s for t,z in s if t==y)]
    for r in subsets(X):
        assert path_closure(r)==frozenset.intersection(*(s for s in sub if r<=s))
    negative={(0,1),(1,2)} | {(i,i) for i in range(3)}
    assert path_closure(negative)-negative=={(0,2)}
    print("Chain of four objects:",len(sub),"subcategories, all",2**len(X),"generator sets checked.")
    print("Negative control: the union without composition misses the composite from 0 to 2.")


def elements(n,m,f):
    # A presheaf on the walking arrow has one restriction from m to n.
    X=[(0,i) for i in range(n)]+[(1,j) for j in range(m)]
    def exists(a,b):
        if a[0]==b[0]: return a[1]==b[1]
        return a[0]==0 and f[b[1]]==a[1]
    R={(a,b) for a in X for b in X if exists(a,b)}
    assert R=={(a,a) for a in X} | {((0,f[j]),(1,j)) for j in range(m)}
    assert len(R)==n+2*m
    assert path_closure(R)==R
    return X,R


def elements_test():
    count=0
    for n,m in product(range(5),repeat=2):
        for f in product(range(n),repeat=m):
            X,R=elements(n,m,f)
            # Directed unions of restrictions. For each cut, retain a nested
            # subpresheaf by closing under the nonidentity restriction.
            obs=set()
            arr=set()
            for t in range(m+1):
                chosen={(1,j) for j in range(t)} | {(0,f[j]) for j in range(t)}
                if t==m: chosen.update((0,i) for i in range(n))
                assert all(a in chosen for a,b in R if b in chosen)
                assert obs<=chosen
                obs.update(chosen)
                arr.update((a,b) for a,b in R if b in chosen)
            assert obs==set(X) and arr==R
            count+=1
    X,R=elements(1,4,(0,)*4)
    assert len(R)==9 and len(R)!=2*1+4
    print("Walking arrow:",count,"presheaves, morphism counts, sources and union checks.")
    print("Negative control: indexing by the element of the source gives 6 instead of 9.")


def rank_test():
    # Finite analogue on all subsets, not a claim of directed completeness
    # at any finite truncated bound.
    success=0
    for n in range(1,7):
        S=frozenset(range(n))
        I=tuple(subsets(S))
        for V in I:
            fam=[U for U in I if U<=V]
            good=[U for U in fam if S<=U]  # image of the inclusion is the target
            assert (frozenset().union(*fam)==S)==all(any(U<=W for W in good) for U in fam)
            success+=1
        for k in range(n+1):
            fam=[U for U in I if len(U)<=k]
            assert all(len(U)<=k and len(S)<=k for U in fam)==(k>=n)
            assert any(S<=U for U in fam)==(k>=n)
    # Also test every function on a fixed bounded domain, not just inclusions.
    maps=0
    for n in range(1,6):
        S=set(range(n))
        for k in range(n+1):
            count=sum(1 for f in product(S,repeat=k) if set(f)==S)
            maps+=n**k
            assert (count>0)==(k==n)
    print(success,"ambient membership tests,",maps,"maps tested for the target-size obstruction.")
    print("Negative control: no map from a strictly smaller domain covers the target.")
    print("Finite sizes model the obstruction only. Directedness at every infinite rank uses the proof.")


if __name__=='__main__':
    category_test()
    elements_test()
    rank_test()
