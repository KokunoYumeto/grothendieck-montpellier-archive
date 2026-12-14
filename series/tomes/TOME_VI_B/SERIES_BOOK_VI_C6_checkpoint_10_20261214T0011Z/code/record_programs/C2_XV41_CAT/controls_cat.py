"""SERIES_BOOK_VI_C2, TOME_VI_B. cat41. Same-model finite diagnostics.
GPT-6 Astra (OpenAI), ChatGPT Pro mode, project designation. 11 Dec 2026.
Pure Python 3. Finite samples only. The mathematical proofs carry the size claims.
"""
from functools import cache
from itertools import product, combinations
from collections import Counter

@cache
def maps(n, m):
    return list(product(range(m), repeat=n))

def lifts(i, p):
    # Functions encode functors between indiscrete groupoids. Record source
    # size by tuple length and target size explicitly, including empty sets.
    f, m = i
    g, k = p
    top_bottom = {(tuple(h[x] for x in f),tuple(g[x] for x in h))
                  for h in maps(m,len(g))}
    for a in maps(len(f),len(g)):
        for b in maps(m,k):
            if all(g[y] == b[x] for x,y in zip(f,a)) and (a,b) not in top_bottom:
                return False
    return True

def left_polar():
    ar = [(f,m) for n in range(4) for m in range(4) for f in maps(n,m)]
    relation = {i:{p for p in ar if lifts(i,p)} for i in ar}
    add = (),1
    fold = (0,0),1
    for name,J in (('add',[add]),('add and fold',[add,fold]),
                   ('pointed add and fold',[((0,),2), ((0,1,1),2)])):
        R = set.intersection(*(relation[i] for i in J))
        L = {i for i in ar if R <= relation[i]}
        if name=='add':
            assert R == {(f,m) for f,m in ar if set(f)==set(range(m))}
            assert L == {(f,m) for f,m in ar if len(set(f))==len(f)}
            assert fold not in L
        elif name=='add and fold':
            assert R == {(f,m) for f,m in ar if len(f)==m==len(set(f))}
            assert L == set(ar)
        else:
            assert R == {(f,m) for f,m in ar if not f or len(f)==m==len(set(f))}
            assert L == {(f,m) for f,m in ar if bool(f)==bool(m)}
            assert add not in L
        print('Indiscrete groupoids through size 3', name, 'arrows',len(ar),'right',len(R),'left',len(L))

def rank(columns):
    b={}
    for v in columns:
        while v:
            k=v.bit_length()
            if k not in b:
                b[k]=v
                break
            v ^= b[k]
    return len(b)

def mask(indices):
    v=0
    for i in indices: v^=1<<i
    return v

def posets():
    # Natural topological labellings. All sizes through 3 and a square circle.
    for n in range(4):
        pairs=list(combinations(range(n),2))
        for take in product(range(2),repeat=len(pairs)):
            lt=frozenset(e for e,b in zip(pairs,take) if b)
            if all((a,d) in lt for a,b in lt for c,d in lt if b==c): yield n,lt
    yield 4,frozenset(product((0,1),(2,3)))

def monotone(X,Y,f):
    return all(f[a]==f[b] or (f[a],f[b]) in Y[1] for a,b in X[1])

def chains(P):
    # Normalized nerve. Include vertices and all strictly increasing chains.
    for i in range(P[0]):
        def tails(q):
            yield q
            for j in range(q[-1]+1,P[0]):
                if (q[-1],j) in P[1]:
                    yield from tails(q+(j,))
        yield from tails((i,))

def faces(c):
    if len(c)>1:
        for i in range(len(c)): yield c[:i]+c[i+1:]

@cache
def basis(P):
    return {s:i for i,s in enumerate(chains(P))}

def cone_acyclic(X,D,q):
    # Mapping cone normalized-chain differential over the binary field.
    # d(x,d)=(dx,qx+dd) with degenerate simplices vanishing under q.
    xc,dc=basis(X),basis(D)
    cols=[mask(dc[t] for t in faces(s)) for s in dc]
    for s in xc:
        t=tuple(q[a] for a in s)
        z=mask(len(dc)+xc[t] for t in faces(s))
        if t in dc: z^=1<<dc[t]
        cols.append(z)
    return 2*rank(cols)==len(cols)

def integral(X,A,D,f,q):
    # Middle X, left A, right D. Cross arrows by transport in the two branches.
    n,m,k=X[0],A[0],D[0]
    lt=set(X[1])
    for h,Y,a in ((n,A,f),(n+m,D,q)):
        lt.update((i+h,j+h) for i,j in Y[1])
        lt.update((i,j+h) for i in range(n) for j in range(Y[0])
                  if a[i]==j or (a[i],j) in Y[1])
    return n+m+k,frozenset(lt)

def relative_acyclic(H,offset,n):
    # Independent criterion for a subposet inclusion. Quotient out its chains.
    C={s:i for i,s in enumerate(s for s in chains(H)
                             if s[0]<offset or s[-1]>=offset+n)}
    cols=[mask(C[t] for t in faces(s) if t in C) for s in C]
    return 2*rank(cols)==len(cols)

def cylinders():
    ct=Counter()
    family=list(posets())
    for X in family:
        outgoing=[(Y,f) for Y in family for f in maps(X[0],Y[0]) if monotone(X,Y,f)]
        for D,q in outgoing:
            weak=cone_acyclic(X,D,q)
            ct['arrows']+=1
            ct['weak']+=int(weak)
            for A,f in outgoing:
                H=integral(X,A,D,f,q)
                result=relative_acyclic(H,X[0],A[0])
                ct['cobase']+=1
                if weak:
                    ct['positive']+=1
                    assert result
                if A==X and f==tuple(range(X[0])):
                    assert result==weak
                    ct['reverse failures detected']+=int(not result)
                assert result == weak  # extra reflection for homological equivalences
    assert ct['reverse failures detected']
    # Components alone do not reflect an arbitrary pushout comparison.
    # For the fold from a discrete pair, testing its cylinder only after the
    # other leg is collapsed sees a connected target. The identity leg detects.
    two,pt=(2,frozenset()),(1,frozenset())
    def components(P):
        return P[0]-rank(mask(e) for e in P[1])
    original=integral(two,two,pt,(0,1),(0,0))
    changed=integral(two,pt,pt,(0,0),(0,0))
    assert components(original)==1!=components(two)
    assert components(changed)==components(pt)==1
    assert not relative_acyclic(changed,2,1)
    print('Fold of two points. Components miss the failure after collapse. Binary homology detects it.')
    print('Binary homology of the two-ended cylinder',dict(ct))

def fork(terminal):
    # Distinct nonidentity arrows. 0 is the source of a parallel pair, 1
    # the root of a fork. All composites of length two at fixed ends agree.
    arrows=[(0,1),(0,1),(1,2),(1,3),(0,2),(0,3)]
    if terminal: arrows.extend((i,4) for i in range(4))
    def composite(i,j):
        assert arrows[i][1]==arrows[j][0]
        out=(arrows[i][0],arrows[j][1])
        assert arrows.count(out)==1
        return arrows.index(out)
    cells=[[i for i in range(4+terminal)],[(i,) for i in range(len(arrows))]]
    while cells[-1]:
        cells.append([s+(i,) for s in cells[-1] for i,(a,b) in enumerate(arrows)
                      if arrows[s[-1]][1]==a])
    rr=[0,rank(mask(e) for e in arrows)]
    for previous,current in zip(cells[1:],cells[2:]):
        cols=[]
        for s in current:
            bd=[s[1:],s[:-1]]+[s[:i]+(composite(s[i],s[i+1]),)+s[i+2:]
                                for i in range(len(s)-1)]
            cols.append(mask(previous.index(t) for t in bd))
        rr.append(rank(cols))
    return tuple(len(c)-a-b for c,a,b in zip(cells,rr,rr[1:]))

def controls():
    # The one-arrow shortcut gives the fork into its terminal cone.
    # Extend its root and two arms by the parallel pair. The ordinary pushout
    # has a terminal object. The two-ended cylinder retains the homology.
    before,after=fork(False),fork(True)
    assert before==(1,0,1) and after==(1,0,0,0)
    print('One-arrow shortcut',before,'to',after)
    # Collapse an arrow in a group. Strict pushout along the collapse of [1]
    # kills the chosen element. Check all characters into the binary group.
    n=6
    chars=[f for f in maps(n,2) if all(f[(a+b)%n]==(f[a]+f[b])%2
                                         for a in range(n) for b in range(n))]
    assert len(chars)==2 and sum(f[1]==0 for f in chars)==1
    print('Collapse of cyclic generator. Binary characters before',len(chars),
          'after',sum(f[1]==0 for f in chars))

if __name__=='__main__':
    left_polar()
    cylinders()
    controls()
