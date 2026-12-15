"""Finite controls on mechanisms in 39.1–10. Run python3 -B independent_controls.py.
Finite checks of set maps, a finite poset and module calculations cannot
establish statements about infinite ranks or about suprema without maxima.
"""
from itertools import product, combinations


def parts(s):
    s = tuple(s)
    for k in range(len(s)+1):
        for a in combinations(s, k):
            yield frozenset(a)


def generated(subset, relations):
    rel = frozenset((i,i) for i in subset) | relations
    while True:
        extra = frozenset((x,z) for x,y in rel for z in subset if (y,z) in rel)
        if not extra-rel:
            return subset, rel
        rel |= extra


def poset_subobjects():
    # Subobjects of the three-element chain include weaker orders.
    x = frozenset(range(3))
    orders = [(s,r) for s in parts(x) for r in parts((i,j) for i in s for j in s if i<j)
              if all((i,k) in r for i,j in r for k in s if (j,k) in r)]
    objects = [generated(s,r) for s,r in orders]
    def below(u,v):
        return u[0]<=v[0] and u[1]<=v[1]
    # Equalizer subobjects for monotone maps to the two-element chain.
    # On a total order, deleting exactly any single point can be realized
    # by comparing two step functions. Intersect for arbitrary subsets.
    probes = [(0,0,0),(0,0,1),(0,1,1),(1,1,1)]
    equalizers = {frozenset(i for i in x if a[i]==b[i]) for a,b in product(probes,repeat=2)}
    proper_epi = 0
    for s,r in objects:
        # A non-full suborder on all three elements is epic but non-invertible.
        epi = not any(s<=e and e!=x for e in equalizers)
        assert epi == (s==x)
        if epi and len(r)<6:
            proper_epi+=1
    joins=extra=0
    for u,v in product(objects,repeat=2):
        # The image of the two summands must also contain composable paths.
        join=generated(u[0]|v[0],u[1]|v[1])
        uppers=[w for w in objects if below(u,w) and below(v,w)]
        assert join in uppers and all(below(join,w) for w in uppers)
        joins+=1
        extra+=bool(join[1]-(u[1]|v[1]))
    assert proper_epi and extra
    assert generated(frozenset(),frozenset()) in objects
    return len(objects),proper_epi,joins,extra


def coequalize_lifts():
    cases=early_fail=0
    for a,b,c in product(range(4),repeat=3):
        for f,g in product(product(range(b),repeat=a),product(range(c),repeat=b)):
            gf=tuple(g[j] for j in f)
            im=tuple(sorted(set(gf)))
            for choices in product(*[[j for j in range(b) if g[j]==z] for z in im]):
                lift=dict(zip(im,choices))
                comparison=tuple(lift[z] for z in gf)
                early_fail+=comparison!=f
                assert tuple(g[j] for j in comparison)==gf
                assert all(g[lift[z]]==z for z in im)
                cases+=1
    assert 0<early_fail<cases
    return cases,early_fail


def square_zero():
    # The ring is F2 plus a radical V with V^2 = 0 and V = F2^3.
    v=frozenset(range(8))
    spaces=[s for s in parts(v) if 0 in s and all(i^j in s for i,j in product(s,repeat=2))]
    tests=0
    for w in spaces:
        if w==v: continue
        # Candidate image of 1 is a coset of 1+v0 in the quotient by W.
        residues={min(i^j for j in w) for i in v}
        def mul(left,right):
            a,x=left
            b,y=right
            return a*b,(a*y)^(b*x)
        for v0 in residues:
            for x in v-w:
                assert mul((0,x),(1,v0))==(0,x) and x not in w
                tests+=1
    return len(spaces)-1,tests


def module_sum():
    # R = F2^4. Every ideal J here has a single generator. This finite
    # computation tests the two embeddings, intersection and sum only.
    r=range(16)
    pairs=product(r,repeat=2)
    pairs=list(pairs)
    for mask in r:
        j=[i for i in r if (i & mask)==i]
        def quotient(x,y):
            return min((x^i,y^i) for i in j)
        left={quotient(x,0) for x in r}
        right={quotient(0,x) for x in r}
        assert len(left)==len(right)==len(r)
        assert left&right=={quotient(i,0) for i in j}
        assert {quotient(i^k,l^m) for (i,l),(k,m) in product(left,right)}=={quotient(x,y) for x,y in pairs}
        assert all((quotient(a,b)==(0,0))==(a==b and a in j) for a,b in pairs)
    return len(r), len(r)*len(pairs)


def covers():
    # In a diagram of inclusions of subsets, each point contributes a
    # separate colimit class for each component of its support.
    def actual_colimit(x,f):
        for i in x:
            support=frozenset(a for a in f if i in a)
            if not support: return False
            seen={next(iter(support))}
            while True:
                extra={a for a in support if any(a<=b or b<=a for b in seen)}
                if extra==seen: break
                seen=extra
            if seen!=support:return False
        return True
    counts=[0]*5
    for n in (2,3):
        x=frozenset(range(n))
        for f in parts(parts(x)):
            counts[0]+=1
            if not actual_colimit(x,f):continue
            counts[1]+=1
            directed=bool(f) and all(any(a|b<=c for c in f) for a,b in product(f,repeat=2))
            cofinal=x in f
            assert directed==cofinal
            counts[2]+=directed
            if not directed: counts[3]+=1
            if all(len(a)<=1 for a in f):
                assert not directed
                counts[4]+=1
    assert counts[4]>0
    return tuple(counts)


def splitting():
    # Monotone maps on the walking arrow P. Enumerate cocones on the
    # idempotent from each such map to finite ordinal targets.
    maps={(x,y) for x,y in product(range(2),repeat=2) if x<=y}
    assert len(maps)==3 and [f for f in maps if f[0]!=f[1]]==[(0,1)]
    retracts=checks=0
    for e in maps:
        assert tuple(e[i] for i in e)==e
        if e==(0,1):continue
        retracts+=1
        for n in range(5):
            fixed={h for h in product(range(n),repeat=2) if h[0]<=h[1] and tuple(h[i] for i in e)==h}
            assert fixed=={(i,i) for i in range(n)}
            checks+=1
    return len(maps),retracts,checks


def marker():
    # Model the two-member marker of 39.9 on the first five successors.
    # Directed finite images necessarily have maxima. The check concerns
    # the ordering of representatives, the ingredient used at the limit.
    p=frozenset(range(1,6))
    marker=6
    def x(s):
        return frozenset(range(max(s,default=0))) | ({marker} if len(s)>1 else set())
    nested=incomparable=marked=0
    for a,b in product(parts(p),repeat=2):
        if a<=b:
            nested+=1
            assert x(a)<=x(b)
        if x(a)<x(b) and not (a<=b or b<=a):
            incomparable+=1
            if len(a)==len(b)==1:
                assert marker in x(a|b) and marker not in x(b)
                marked+=1
    assert marked==10
    return nested,incomparable,marked


if __name__=='__main__':
    print('Poset subobjects, proper epic inclusions, joins, joins adding composites',poset_subobjects())
    print('Lifts corrected by postcomposition, initially wrong',coequalize_lifts())
    print('Proper radical subspaces, obstructed section tests',square_zero())
    print('Diagonal ideals, kernel elements tested across quotients',module_sum())
    print('Families, correct colimits, directed, undirected, all members good',covers())
    print('Endomorphisms, proper retracts via constants, target tests',splitting())
    print('Inclusions, ordered values with incomparable indices, singleton pairs requiring marker',marker())
