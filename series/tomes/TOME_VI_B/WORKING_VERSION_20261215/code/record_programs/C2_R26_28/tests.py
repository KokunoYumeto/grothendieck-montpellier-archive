"""Finite checks of the two conventions and the cochain calculations. Python 3."""
import itertools as it
from fractions import Fraction
from collections import Counter

def posets(n):
    A=range(n)
    E=list(it.combinations(A,2))
    for bits in it.product((0,1),repeat=len(E)):
        r={(x,x) for x in A}|set(it.compress(E,bits))
        if all((x,z) in r for x,y in r for t,z in r if y==t):
            yield r

def intervals():
    counts=Counter()
    for n in range(5):
        for X in posets(n):
            counts[n]+=1
            R={(u,v) for u,v in it.product(X,repeat=2)
                if (v[0],u[0]) in X and (u[1],v[1]) in X}
            for d in (0,1):
                B=X if d else {(b,a) for a,b in X}
                for x in range(n):
                    for u in X:
                        if u[d]==x:
                            assert ((x,x),u) in R
                        if (u[d],x) not in B:
                            continue
                        lift=(u[0],x) if d else (x,u[1])
                        assert (u,lift) in R
                        assert all(((lift,v) in R)==((u,v) in R) for v in X if (x,v[d]) in B)
                        slice_X={(a,b) for a,b in X if (b,x) in X} if d else {(a,b) for a,b in X if (x,a) in X}
                        assert u in slice_X
            if n==2 and len(X)==3:
                assert ((1,1),(0,0)) not in R
                assert len(R)==5
    print('Both split lifts, initial objects and slices across posets by size',sorted(counts.items()))

def rank(cols):
    pivots={}
    for col in cols:
        while col:
            p=min(col)
            a=col[p]
            if p not in pivots:
                pivots[p]={i:Fraction(x,a) for i,x in col.items()}
                break
            for i,x in pivots[p].items():
                col[i]=col.get(i,0)-a*x
                if not col[i]:
                    del col[i]
    return len(pivots)

def check(title,objs,leq,target):
    faces=[[(x,) for x in objs]]
    while faces[-1]:
        faces.append([f+(y,) for f in faces[-1] for y in objs if f[-1]!=y and leq(f[-1],y)])
    ranks=[0]+[rank([{f[:i]+f[i+1:]: (-1)**i for i in range(len(f))} for f in fs]) for fs in faces[1:]]
    betti=[len(fs)-ranks[d]-ranks[d+1] for d,fs in enumerate(faces[:-1])]
    print(title,'chains',list(map(len,faces[:-1])),'boundary ranks',ranks,'rational Betti',betti)
    assert betti==target

def bundles():
    C=range(4)
    rel=lambda x,y:x==y or x<2<=y
    ref=lambda x:x if x<2 else 5-x
    def leq(x,y):
        move=ref if (x[0],y[0])==(1,3) else (lambda t:t)
        return rel(x[0],y[0]) and all(rel(move(u),v) for u,v in zip(x[1:],y[1:]))
    for n in (1,2):
        check('reflected bundle, fibre rank '+str(n),list(it.product(C,repeat=n+1)),leq,[1,1,0] if n==1 else [1,1,1,1])
    X=[a for a in it.product((-1,0,1),repeat=3) if any(a)]
    Y=[a for a in X if next(x for x in a if x)>0]
    neg=lambda a:tuple(-x for x in a)
    le=lambda a,b:all(not x or x==y for x,y in zip(a,b))
    qle=lambda a,b:le(a,b) or le(neg(a),b)
    F=list(it.product(Y,C))
    ple=lambda x,y: (le(x[0],y[0]) and rel(x[1],y[1])) or (le(neg(x[0]),y[0]) and rel(ref(x[1]),y[1]))
    f=Counter(sum(map(abs,a))-1+(z>=2) for a,z in F)
    assert [f[i] for i in range(4)]==[6,18,20,8]
    print('quotient cells by dimension',sorted(f.items()))
    check('sphere',X,le,[1,0,1])
    check('projective plane',Y,qle,[1,0,0])
    check('diagonal quotient',F,ple,[1,0,0,1])

if __name__=='__main__':
    intervals()
    bundles()
