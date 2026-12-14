"""Bounded exhaustive checks for the translation quotient, using finite C2-sets."""
from collections import defaultdict, Counter
from functools import cache
from itertools import product

# Objects are involutions encoded by their values.  Arrows explicitly include
# source and target to distinguish empty functions with different targets.
O = ((), (0,), (1, 0), (1, 0, 3, 2), (0, 2, 1))
counts = Counter()

@cache
def representatives(f):
    x,y,v = f
    return tuple({f, (x, y, tuple(y[i] for i in v))})

def quotient(f):
    return min(representatives(f))

@cache
def maps(x,y):
    fixed = tuple(i for i in range(len(y)) if y[i] == i)
    reps = tuple(i for i in range(len(x)) if i <= x[i])
    ranges = tuple(fixed if i == x[i] else range(len(y)) for i in reps)
    arrows = set()
    for values in product(*ranges):
        v = [None]*len(x)
        for i,j in zip(reps,values):
            v[i] = j
            v[x[i]] = y[j]
        arr = (x,y,tuple(v))
        assert all(v[x[i]] == y[v[i]] for i in range(len(x)))
        arrows.add(quotient(arr))
    return tuple(sorted(arrows))

@cache
def then(f,g):
    assert f[1] == g[0]
    return (f[0],g[1],tuple(g[2][i] for i in f[2]))

@cache
def compose(f,g):
    return quotient(then(f,g))

def bijective(f):
    return len(f[0]) == len(set(f[2])) == len(f[1])

@cache
def pairs(f,g):
    assert f[1] == g[1]
    return tuple((i,j) for i,j in product(range(len(f[0])),range(len(g[0])))
                 if f[2][i] == g[2][j])

def canonical_pullback(f,g):
    items = pairs(f,g)
    index = {t:i for i,t in enumerate(items)}
    p = tuple(index[(f[0][i],g[0][j])] for i,j in items)
    assert all(p[p[i]] == i for i in range(len(p)))
    return (p,f[0],tuple(i for i,j in items)), (p,g[0],tuple(j for i,j in items))

def cartesian(f,g,a,b):
    assert then(a,f) == then(b,g)
    actual = tuple(sorted(zip(a[2],b[2])))
    return actual == pairs(f,g)

@cache
def marked(f,g,a,b):
    assert compose(a,f) == compose(b,g)
    answers = set()
    for F,G,A,B in product(*map(representatives,(f,g,a,b))):
        if then(A,F) == then(B,G):
            answers.add(cartesian(F,G,A,B))
            counts['strictly commuting representative squares'] += 1
    assert len(answers)==1     # existence and independence of every representative
    return answers.pop()

def main():
    by_leg = defaultdict(list)
    chosen = []
    seen = set()
    for A,B,C in product(O,repeat=3):
        for f,g in product(maps(A,C),maps(B,C)):
            counts['cospans with canonical pullback (Cart 4)'] += 1
            p,q = canonical_pullback(f,g)
            assert cartesian(f,g,p,q)
            p,q = quotient(p),quotient(q)
            assert marked(f,g,p,q)
            P = p[0]
            for T in O:
                cone_data = Counter((compose(k,p),compose(k,q)) for k in maps(T,P))
                good = {(a,b) for a,b in product(maps(T,A),maps(T,B))
                         if compose(a,f)==compose(b,g)}
                assert set(cone_data)==good
                counts['weak universal cone checks (Cart 5a)']+=len(good)
                counts['cones with multiple distinct lifts']+=sum(n>1 for n in cone_data.values())
                for a,b in good:
                    mark = marked(f,g,a,b)
                    assert mark == marked(g,f,b,a)
                    if bijective(f):
                        assert mark==bijective(b)
                    seen.add((f,g,a,b))
                    by_leg[f].append((g,a,b,mark))
                    if mark:
                        chosen.append((f,g,a,b))
                        for h in maps(T,T):
                            if compose(h,a)==a and compose(h,b)==b:
                                assert bijective(h)
                                counts['corner endomorphisms fixing projections (Cart 5b)']+=1
    counts['quotient commuting squares (Cart 1 and 2)']=len(seen)
    counts['marked squares on test objects']=len(chosen)
    # Conventions: f is the vertical leg nearest the base, b is the
    # opposite vertical edge. The next square has vertical edges b and d.
    for f,g,a,b in chosen:
        for k,c,d,second in by_leg[b]:
            outer = f,compose(k,g),compose(c,a),d
            assert outer in seen
            assert marked(*outer)==second
            counts['rectangles with first square marked (Cart 3)']+=1
            counts['rectangles with both squares marked']+=int(second)
    # Two distinct lifts and the nonidentity automorphism interchanging them.
    G,one=O[2],O[1]
    p,q=canonical_pullback(maps(G,one)[0],maps(G,one)[0])
    P=p[0]
    alpha=quotient((G,P,(0,3)))
    beta=quotient((G,P,(1,2)))
    flip=quotient((P,P,(1,0,3,2)))
    assert alpha in maps(G,P) and beta in maps(G,P) and flip in maps(P,P)
    assert alpha!=beta and compose(alpha,flip)==beta
    assert all(compose(flip,r)==quotient(r) for r in (p,q))
    assert all(compose(alpha,r)==compose(beta,r) for r in (p,q))
    assert len(maps(G,P))==2 and len(maps(G,G))==1
    print('PASS for test objects with involutions',O)
    for name,value in sorted(counts.items()):
        print(name, value)
    print('PASS distinct lifts interchanged by a corner automorphism')
    print('Counts cover bounded tests only. Canonical pullbacks can exceed the test-object bound.')

if __name__=='__main__':
    assert __debug__
    main()
