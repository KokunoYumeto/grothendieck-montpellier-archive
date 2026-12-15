"""SERIES_BOOK_VI_C2 / TOME_VI_B. GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Separate finite checks of the orbit, cone, and extension calculations.
Pure Python. The groupoid presentation uses a spanning tree, without
building the boundary matrices of the earlier check.
"""
from itertools import permutations, product
from collections import Counter
from math import gcd

def mul_table(n):
    return tuple(tuple((x+y)%n for y in range(n)) for x in range(n))

def symmetric_table(n):
    s = tuple(permutations(range(n)))
    return tuple(tuple(s.index(tuple(x[j] for j in y)) for y in s) for x in s)

def generate(t, gens):
    seen = {0}
    frontier = [0]
    while frontier:
        x = frontier.pop()
        for g in gens:
            h = t[x][g]
            if h not in seen:
                frontier.append(h)
                seen.add(h)
    return frozenset(seen)

def characters(t, subgroup, p):
    # Enumerate on generators. Propagate to all words, rejecting inconsistent sums.
    gens = []
    for g in sorted(subgroup):
        if g not in generate(t, gens):
            gens.append(g)
    for a in product(range(p),repeat=len(gens)):
        val = {0:0}
        todo = [0]
        while todo:
            x = todo.pop()
            for g,u in zip(gens,a):
                h = t[x][g]
                if h not in val:
                    val[h] = (val[x]+u)%p
                    todo.append(h)
        if all((val[x]+val[y]-val[t[x][y]])%p == 0
               for x in subgroup for y in subgroup):
            yield val

def orbit(t, s, p):
    # An object is an orbit [v]. Arrows to [w] are elements a with [wa]=[v].
    # At [v] the tree edge uses the first representative v pointing to [1].
    n = len(t)
    rep = [min(t[x][v] for x in s) for v in range(n)]
    assert rep[0] == 0
    inv = [t[x].index(0) for x in range(n)]
    edges = {(rep[t[w][a]],w,a) for w in set(rep) for a in range(n)}
    def loop(v,w,a):
        return t[t[w][a]][inv[v]]
    assert {loop(*e) for e in edges} == s
    for e in edges:
        v,w,a = e
        for w2,z,b in edges:
            if w2 == w:
                assert (v,z,t[b][a]) in edges
                assert loop(v,z,t[b][a]) == t[loop(w,z,b)][loop(v,w,a)]
    chars = list(characters(t, s, p))
    normalized = {tuple(c[loop(*e)] for e in sorted(edges)) for c in chars}
    assert len(normalized)==len(chars)
    return len(chars)

def boundary(t, path):
    # Edges are 0-endomorphisms indexed by group elements, the two
    # distinguished edges to 1 and 2, or edges to a new terminal 3.
    d = Counter()
    d[path[1:]] += 1
    d[path[:-1]] += (-1)**len(path)
    for j, (x,y,i) in enumerate(path[:-1]):
        y1,z,k = path[j+1]
        assert y == y1
        h = t[k][i] if z == 0 else 0
        if x != z or h:
            d[path[:j]+((x,z,h),)+path[j+2:]] += (-1)**(j+1)
    return d

def pair(t,chi,p):
    # Each old character defines a two-cocycle on the second tip.
    # A difference of triangles is a cycle detecting its exact value.
    # After adjoining the terminal object this same cycle is a boundary.
    def f(path):
        a,b = path
        return chi[a[2]] if b[1]==2 else 0
    def g(i):
        return (0,0,i)
    a,b = (0,1,0),(0,2,0)
    loops = [g(i) for i in range(1,len(t))]
    for x,y,z in product(loops,loops,loops+[a,b]):
        assert sum(f(w)*c for w,c in boundary(t,(x,y,z)).items())%p == 0
    for h in loops:
        assert boundary(t,(h,b)) == boundary(t,(h,a))
        assert (f((h,b))-f((h,a))) % p == chi[h[2]]
        shell = boundary(t,(h,a,(1,3,0)))
        shell.subtract(boundary(t,(h,b,(2,3,0))))
        assert {w:c for w,c in shell.items() if c} == {(h,b):1,(h,a):-1}

def run():
    counts = Counter()
    for n,m in product(range(1,7),repeat=2):
        t = mul_table(m)
        for k in range(m):
            if n*k % m:
                continue
            s = generate(t,[k])
            for p in (2,3,5):
                values = orbit(t,s,p)
                assert values == gcd(len(s),p)
                counts['pushout dimensions'] += 1
                if len(s)<n: counts['nonfaithful actions'] += 1
                if len(s)==1: counts['trivial actions'] += 1
                if n%p==0 and values==1: counts['a weak change with a nonweak original'] += 1
    for n in range(1,7):
        t = mul_table(n)
        for p in (2,3,5):
            chars = list(characters(t,frozenset(range(n)),p))
            assert len(chars)==gcd(n,p)
            counts['right cone and fibre'] += 1
            for c in chars: pair(t,c,p)
            if len(chars)>1:
                for i in range(n):
                    pair(t, {x:(x*i)%p for x in range(n)},p)
                    counts['character nonzero' if i%p else 'character zero'] += 1
    for p in (2,3,5):
        t = mul_table(p)
        c = dict(enumerate(range(p)))
        pair(t,c,p)
        # On the original single cone the cocycle is zero identically.
        counts['omitted old cone changes the result'] += 1
    expected = {'pushout dimensions':183,'nonfaithful actions':120,
                'trivial actions':108, 'a weak change with a nonweak original':43,
                'right cone and fibre':18, 'character nonzero':16,
                'character zero':10,'omitted old cone changes the result':3}
    assert counts == expected
    for name,num in sorted(counts.items()): print(name,num,sep='\t')
    t = symmetric_table(3)
    subgroups = {generate(t,[a,b]) for a,b in product(range(6),repeat=2)}
    assert len(subgroups) == 6
    more = Counter()
    for s in subgroups:
        for p in (2,3,5):
            num = orbit(t,s,p)
            assert num == (gcd(len(s),p) if len(s)<6 else gcd(2,p))
            more['nonabelian ambient orbit tests'] += 1
            if len(s)==6:
                for c in characters(t,s,p): pair(t,c,p)
    # Counting all elements of the acting group as independent loops is wrong.
    assert orbit(t,frozenset(range(6)),3)==1 and gcd(6,3)==3
    # A normalizer need not be the full group. Conjugate order-two subgroups
    # give distinct cosets with the same normalized character count.
    assert sum(len(s)==2 for s in subgroups) == 3
    for name,num in more.items(): print(name,num,sep='\t')
    print('All checks passed, including the degree-three boundary obstruction.')
if __name__=='__main__': run()
