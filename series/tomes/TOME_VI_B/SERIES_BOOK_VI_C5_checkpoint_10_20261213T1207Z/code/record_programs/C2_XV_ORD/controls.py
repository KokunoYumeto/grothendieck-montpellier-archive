"""Finite control experiments for XV.1--3. Run with Python 3, standard library only."""
from functools import lru_cache
from itertools import product, permutations
from collections import Counter, defaultdict

def maps(n, m):
    return product(range(m), repeat=n)

def comp(f, g):
    return tuple(f[i] for i in g)

def identity(n):
    return tuple(range(n))

# An arrow has the form (target size, function on a standard finite ordinal).
point, edge, fold = (1, ()), (2, (0,)), (1, (0, 0))
I, J, K = (point,), (point, edge), (point, edge, fold)

@lru_cache(None)
def squares(j, p):
    b, boundary = j
    y, right = p
    return tuple((j, a, d) for a in maps(len(boundary), len(right))
                 for d in maps(b, y) if comp(right, a) == comp(d, boundary))

def lifts(j, p):
    return all(any(comp(h, j[1]) == a and comp(p[1], h) == b
                   for h in maps(j[0], len(p[1]))) for _, a, b in squares(j, p))

@lru_cache(None)
def plus(gens, p):
    # Form the actual pushout as equivalence classes of tagged symbols.
    y, right = p
    words = [(None, n) for n in range(len(right))]
    cells = [s for j in gens for s in squares(j, p)]
    words += [(s, n) for s in cells for n in range(s[0][0])]
    rep = {w: w for w in words}
    def root(w):
        while rep[w] != w:
            w = rep[w]
        return w
    for s in cells:
        j, a, b = s
        for t, image in enumerate(j[1]):
            rep[root((s, image))] = root((None, a[t]))
    labels, quotient, induced = {}, {}, {}
    for w in words:
        index = labels.setdefault(root(w), len(labels))
        quotient[w] = index
        s, n = w
        z = right[n] if s is None else s[2][n]
        assert induced.setdefault(index, z) == z
    after = y, tuple(induced[i] for i in range(len(labels)))
    unit = tuple(quotient[None, i] for i in range(len(right)))
    assert comp(after[1], unit) == right
    for s in cells:
        j, a, b = s
        diagonal = tuple(quotient[s, n] for n in range(j[0]))
        assert comp(diagonal, j[1]) == comp(unit, a)
        assert comp(after[1], diagonal) == b
    return after, quotient, unit

@lru_cache(None)
def compare(gens, more, p, q, u, v):
    assert set(gens) <= set(more)
    assert comp(q[1], u) == comp(v, p[1])
    results = []
    for _ in range(2):
        p, A, e = plus(gens, p)
        q, B, h = plus(more, q)
        w = {}
        for (s, n), x in A.items():
            if s is None:
                image = B[None, u[n]]
            else:
                j, a, b = s
                image = B[(j, comp(u, a), comp(v, b)), n]
            assert w.setdefault(x, image) == image
        unew = tuple(w[i] for i in range(len(p[1])))
        assert comp(unew, e) == comp(h, u)
        assert comp(q[1], unew) == comp(v, p[1])
        if fold not in more and len(set(u)) == len(u) and len(set(v)) == len(v):
            assert len(set(unew)) == len(unew)
        results.append(unew)
        u = unew
    return tuple(results)

arrows = tuple((m, f) for m, n in product(range(3), repeat=2) for f in maps(n, m))
pairs = 0
for p, q, r in product(arrows, repeat=3):
    for _, u, v in squares(p, q):
        for _, w, z in squares(q, r):
            first = compare(I, J, p, q, u, v)
            second = compare(J, K, q, r, w, z)
            both = compare(I, K, p, r, comp(w, u), comp(z, v))
            assert both == tuple(comp(t, s) for s, t in zip(first, second))
            pairs += 1
for p, gs in product(arrows, (I, J, K)):
    for h in compare(gs, gs, p, p, identity(len(p[1])), identity(p[0])):
        assert h == identity(len(h))
print('Two successors, tagged pushout, all commuting pairs of squares:', len(arrows), 'arrows,', pairs, 'pairs; units, points, diagonals, composites and monic case pass.')
p = (1, (0,))
q = plus((point, fold), p)[0]
assert q == (1, (0, 0)) and not lifts(fold, q)
assert lifts(point, q) and lifts(fold, p)
assert plus(I, (0, ()))[0] == (0, ())
assert compare(I, I, (2, ()), (1, ()), (), (0, 0))[0] == (0, 0)
assert compare((), (fold,), q, q, (0, 1), (0,))[0] == (0, 0)
print('Failed controls: fold at stage one, nonempty-only attachment for empty target, collapsing targets, nonmonic generator. All failures detected.')

for arity in (1, 2):
    born = [0]
    edges = set()
    for stage in range(1, 4):
        old = len(born)
        for t in maps(arity, old):
            apex = len(born)
            born.append(stage)
            edges.update((i, apex) for i in t)
        def cone(t):
            return any(all((i, j) in edges for i in t) for j in range(len(born)))
        assert all(cone(t) for t in maps(arity, old))
        assert not cone((old,) * arity)
        assert all(born[i] < born[j] for i, j in edges)
        print('Multigraph', arity, 'entries, step', stage, 'vertices', len(born), 'all old tuples lift, a new tuple fails.')
# Parallel edges can be forgotten here because a filler needs one edge per slot
# and the terminal graph imposes no further relation between these choices.

q = 3
F = range(q)
def mul(A, B):
    a,b,c,d = A
    x,y,z,w = B
    return ((a*x+b*z)%q, (a*y+b*w)%q, (c*x+d*z)%q, (c*y+d*w)%q)
matrices = set(product(F, repeat=4))
GL = tuple(A for A in matrices if (A[0]*A[3]-A[1]*A[2])%q)
orbits = []
while matrices:
    A = min(matrices)
    orbit = {mul(mul(g,A),h) for g,h in product(GL,repeat=2)}
    assert orbit <= matrices
    matrices -= orbit
    images = {len({((a*x+b*y)%q,(c*x+d*y)%q) for x,y in product(F,repeat=2)})
              for a,b,c,d in orbit}
    assert len(images) == 1
    orbits.append((images.pop(),len(orbit)))
assert sorted(orbits) == [(1,1),(3,32),(9,48)]
lines = {frozenset((x,a*x%q) for x in F) for a in F}
assert len(lines) == q
scalar_orbits = {frozenset((a*x*b)%q for a,b in product(range(1,q),repeat=2)) for x in F}
assert len(scalar_orbits) == 2 < len(F)
print('3-element field, matrix orbits (image size, orbit size):',sorted(orbits),'; distinct slope images:',len(lines),'; scalar endomorphisms:',q,'in',len(scalar_orbits),'orbits.')
# Columns of the universal evaluation map, one copy of the field per linear map.
columns = [tuple(a*x%q for x in F) for a in F]
assert len(set(columns)) == q
basis = tuple(tuple(int(i == j) for j in F) for i in F)
assert len({tuple(sum(c*v[i] for c,v in zip(coeff,basis))%q for i in F)
            for coeff in maps(q,q)}) == 27
assert len(list(maps(3,3))) == 27 != len(list(maps(3,2))) == 8
assert len(list(maps(3,3))) > 3*3
print('Finite powers and simultaneous-choice controls:',len(list(maps(3,3))),len(list(maps(3,2))),3*3)

def colored_signature(m,f,B,C):
    return tuple(sorted((C[t],sum(f[x]==t and B[x] for x in range(len(f))),
                         sum(f[x]==t and not B[x] for x in range(len(f))))
                        for t in range(m)))
tested = 0
for n,m in product(range(4),repeat=2):
    classifier = defaultdict(set)
    for f in maps(n,m):
        for B,C in product(maps(n,2),maps(m,2)):
            if any(B[x] > C[f[x]] for x in range(n)):
                continue
            tested += 1
            orbit = set()
            for u,v in product(permutations(range(n)),permutations(range(m))):
                cf = comp(v, comp(f,u))
                inverse = tuple(v.index(k) for k in range(m))
                orbit.add((cf,comp(B,u),comp(C,inverse)))
            classifier[colored_signature(m,f,B,C)].add(min(orbit))
    assert all(len(v)==1 for v in classifier.values())
    assert len({next(iter(v)) for v in classifier.values()}) == len(classifier)
print('Coloured maps on sizes 0 through 3:', tested, 'direct relabellings agree with the fibre classifier.')
