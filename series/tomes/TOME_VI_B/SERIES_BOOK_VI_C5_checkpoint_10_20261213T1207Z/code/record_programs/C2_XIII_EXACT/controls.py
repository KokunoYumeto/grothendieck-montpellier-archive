"""Finite controls for XIII. Python 3.10+, standard library. All inputs inline."""
from itertools import product
from functools import lru_cache

# Graph maps are functions on vertices AND edges, preserving boundaries
# and the distinguished loops. Loop indices coincide with vertex indices.
def graph(n,*extra):
    return (n,tuple((i,i) for i in range(n))+tuple(extra))
@lru_cache(None)
def graphmaps(X,Y):
    n,xe=X
    m,ye=Y
    maps=[]
    for f in product(range(m),repeat=n):
        options=[[j for j,pair in enumerate(ye) if pair==(f[a],f[b])]
                 for a,b in xe[n:]]
        for e in product(*options):
            maps.append((f,f+e))
    return tuple(maps)
def comp(g,f):
    return tuple(tuple(u[i] for i in v) for u,v in zip(g,f))
def rlp(A,B,i,X,Y,p):
    squares={(u,v) for u in graphmaps(A,X) for v in graphmaps(B,Y)
             if comp(p,u)==comp(v,i)}
    fillers={(comp(g,i),comp(p,g)) for g in graphmaps(B,X)}
    assert fillers<=squares
    return len(squares),len(squares-fillers)
def graphcheck():
    empty=graph(0)
    V=graph(1)
    two=graph(2)
    E=graph(2,(0,1))
    D=graph(2,(0,1),(1,0))
    X=graph(3,(0,1),(1,0),(1,2),(2,1))
    generators=[(empty,V,graphmaps(empty,V)[0]),(two,E,((0,1),(0,1)))]
    def test(G,H,f):
        return [rlp(A,B,i,G,H,f) for A,B,i in generators]
    p=graphmaps(D,V)[0]
    assert test(D,V,p)==[(1,0),(4,0)]
    pairs={f for f,e in graphmaps(D,X)}
    failures={(a,b,c) for a,b in pairs for j,c in pairs if j==b and (a,c) not in pairs}
    broad={f for f,e in graphmaps(two,X)}
    assert len(pairs)==7 and failures=={(0,1,2),(2,1,0)} and len(broad)==9
    assert test(X,V,graphmaps(X,V)[0])==[(1,0),(9,2)]
    Y=graph(1,(0,0))
    inj=graphmaps(V,Y)[0]
    def adjacency(G,H,p):
        return all((a,b) in G[1] for a,b in product(range(G[0]),repeat=2)
                   if (p[0][a],p[0][b]) in H[1])
    assert adjacency(V,Y,inj) and test(V,Y,inj)==[(1,0),(2,1)]
    candidates=wrong=0
    for m,n in product(range(1,3),repeat=2):
        for ex in product(range(3),repeat=m*m):
            G=graph(m,*(ab for ab,k in zip(product(range(m),repeat=2),ex) for _ in range(k)))
            H=Y if n==1 else D
            for f in graphmaps(G,H):
                if set(f[0])!=set(range(n)): continue
                lifting=not any(missing for sq,missing in test(G,H,f))
                direct=all(any((u,v)==(a,b) and f[1][k]==j for k,(u,v) in enumerate(G[1]))
                           for a,b in product(range(m),repeat=2)
                           for j,(c,d) in enumerate(H[1]) if (f[0][a],f[0][b])==(c,d))
                assert lifting==direct
                candidates+=1
                wrong+=adjacency(G,H,f) and not lifting
    assert wrong>0
    print('graph pairs',len(pairs),'failed transitive triples',sorted(failures),
          'broad pairs',len(broad),'projection squares',test(D,V,p))
    print('one extra target loop',test(V,Y,inj),'vertex-surjective maps',candidates,
          'adjacency false positives',wrong)

# Linear maps over F2 represented by their entire tables on binary vectors.
@lru_cache(None)
def maps(a,b):
    def at(cols,x):
        y=0
        for i,c in enumerate(cols):
            if (x>>i)&1:y^=c
        return y
    return tuple(tuple(at(cols,x) for x in range(1<<a))
                 for cols in product(range(1<<b),repeat=a))
def after(g,f):
    return tuple(g[t] for t in f)
def mono(f): return len(f)==len(set(f))
def epi(f,b): return len(set(f))==1<<b
def dims(a,b):return (a-b)%2==0
def lifts(a,b,f,c,d,g):
    allsq={(u,v) for u in maps(a,c) for v in maps(b,d) if after(g,u)==after(v,f)}
    fill={(after(h,f),after(g,h)) for h in maps(b,c)}
    assert fill<=allsq
    return len(allsq),len(allsq-fill)
def parity():
    objects=range(3)
    arr=[(a,b,f) for a,b in product(objects,repeat=2) for f in maps(a,b)]
    good=0
    factors=badfactor=both=alllift=controls=0
    for a,b,f in arr:
        assert (lifts(a,b,f,2,0,(0,)*4)[1]==0)==mono(f)
        assert (lifts(0,2,(0,),a,b,f)[1]==0)==epi(f,b)
        controls+=not mono(f)
        controls+=not epi(f,b)
        for side in (0,1):
            m=(a,b)[side]%2
            n=a+b+m
            i=tuple(range(1<<a))
            q=tuple(f[x%2**a]^((x>>a)%2**b) for x in range(1<<n))
            assert after(q,i)==f and mono(i) and epi(q,b)
            assert (dims(n,b) if not side else dims(a,n))
            assert ((dims(n,b) and dims(a,n))==dims(a,b))
            factors+=1
            badfactor+=not (dims(n-1 if m else n+1,b) if not side else dims(a,n-1 if m else n+1))
        if not mono(f):continue
        for c,d,g in arr:
            if not epi(g,d):continue
            n,r=lifts(a,b,f,c,d,g)
            assert r==0
            alllift+=n
            both+=1
    po=pb=0
    # Enumerate the actual quotient and subspace in each change-of-base test.
    for a,b,f in arr:
        for c in objects:
            if mono(f):
                for u in maps(a,c):
                    relations={(v,w) for v,w in zip(f,u)}
                    elements={(i,j) for i in range(1<<b) for j in range(1<<c)}
                    rep={(i,j):min((i^v,j^w) for v,w in relations) for i,j in elements}
                    size=len(set(rep.values()))
                    d=size.bit_length()-1
                    assert 2**d==size and mono(tuple(rep[0,j] for j in range(1<<c)))
                    assert dims(c,d)==dims(a,b) and dims(b,d)==dims(a,c)
                    po+=1
            if epi(f,b):
                for u in maps(c,b):
                    elements={(i,j) for i,v in enumerate(f) for j,w in enumerate(u) if v==w}
                    d=len(elements).bit_length()-1
                    assert 2**d==len(elements) and {j for i,j in elements}==set(range(1<<c))
                    assert dims(c,d)==dims(a,b) and dims(a,d)==dims(b,c)
                    pb+=1
    for a,b,c in product(objects,repeat=3):
        assert sum((dims(a,b),dims(b,c),dims(c,a)))!=2
    section=(0,1)
    projection=(0,1,0,1)
    assert after(projection,section)==(0,1)
    assert dims(0,2) and not dims(0,1) and after(projection,(0,))==(0,)
    # In the localization every endomorphism is weak, including zero.
    # The idempotent zero must then be identity.
    for a in objects:
        zero=(0,)*(1<<a)
        assert dims(a,a) and after(zero,zero)==zero
    print('linear maps',len(arr),'factorizations',factors,'wrong parity controls rejected',badfactor)
    print('mono/epi pairs',both,'lifting squares',alllift,'negative polar tests',controls)
    print('pushouts',po,'pullbacks',pb,'retract and zero-endomorphism tests passed')

if __name__=='__main__':
    graphcheck()
    parity()
