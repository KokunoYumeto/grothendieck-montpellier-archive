"""Independent checks for unit 016. No writer module is imported.

Partitions are formed directly by union-find on the named permutations.
The residual condition is tested by comparing the actual fibres of two
quotient maps, independently of the proof's stabilizer argument.
"""
from itertools import combinations, permutations, product
from pathlib import Path
import json
import sympy as sp


def part(n, generators):
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for g in generators:
        for x in range(n):
            a, b = find(x), find(g[x])
            if a != b:
                parent[b] = a
    classes = {}
    return tuple(classes.setdefault(find(x), len(classes)) for x in range(n))


def compose(g, h):
    return tuple(g[h[x]] for x in range(len(g)))


def analysis(gs, gluing=False):
    n, r = len(gs[0]), len(gs)
    T = frozenset(range(r))
    pp = {}
    def P(indices):
        key = frozenset(indices)
        if key not in pp:
            pp[key] = part(n, [gs[i] for i in sorted(key)])
        return pp[key]
    orthogonal = all(len(set(zip(P(range(j)), P(range(j+1,r))))) == n
                     for j in range(1,r-1))
    adjacent = True
    all_residual = True
    for i in range(1,r):
        for j in range(i):
            orbit = P(T-{i,j})
            target = P(range(j+1,r))
            domain = P(set(range(j+1,r))-{i})
            image_fibres = {}
            valid = True
            for x in range(n):
                key = orbit[x], target[x]
                if key in image_fibres and image_fibres[key] != domain[x]:
                    valid = False
                image_fibres[key] = domain[x]
            all_residual &= valid
            if j == i-1:
                adjacent &= valid
    assert orthogonal == adjacent == all_residual
    if orthogonal and all(g[x] != x for g in gs for x in range(n)):
        for i in range(1,r):
            h = P(range(i+1,r))
            for k in range(i):
                assert all(h[gs[k][x]] != h[x] for x in range(n))
    overlap_tests = 0
    if gluing:
        types = [frozenset(A) for k in range(1,r+1) for A in combinations(T,k)]
        for A,B in product(types,repeat=2):
            C=A&B
            if not C or any(x >= min(C) for x in A-C) or any(x <= max(C) for x in B-C):
                continue
            a,b,c = P(T-A),P(T-B),P(T-C)
            actual = {(a[x],b[x]) for x in range(n)}
            desired = {(a[x],b[y]) for x in range(n) for y in range(n) if c[x]==c[y]}
            assert actual == desired
            overlap_tests += 1
    return orthogonal, overlap_tests


summary = {}
systems = good = 0
by_size = {}
for n in range(1,6):
    identity = tuple(range(n))
    inv = [p for p in permutations(range(n)) if compose(p,p)==identity]
    for r in ([3,4] if n<=4 else [3]):
        count = valid = 0
        for gs in product(inv,repeat=r):
            if any(compose(gs[i],gs[j]) != compose(gs[j],gs[i])
                   for i in range(r) for j in range(i+2,r)):
                continue
            v,_ = analysis(gs)
            count += 1
            valid += int(v)
        by_size[f'{n}_flags_{r}_types'] = {'systems':count,'orthogonal':valid}
        systems += count
        good += valid
summary['residual_equivalence'] = {'systems':systems,'orthogonal':good,'by_size':by_size}

# The overlapping-type assertion does not require involutivity.
glue_systems = glue_tests = 0
perms = list(permutations(range(3)))
for gs in product(perms,repeat=3):
    if compose(gs[0],gs[2]) != compose(gs[2],gs[0]):
        continue
    # The same partition criterion also remains valid for these actions.
    _,tests=analysis(gs,gluing=True)
    glue_systems+=1
    glue_tests+=tests
summary['overlap_without_involutivity']={'systems':glue_systems,'ordered_overlaps':glue_tests}

# Complete flags of the ordinary tetrahedron, with occurrence identities.
F=list(permutations(range(4)))
index={f:i for i,f in enumerate(F)}
gs=[]
for i in range(3):
    g=[]
    for f in F:
        h=list(f);h[i],h[i+1]=h[i+1],h[i]
        g.append(index[tuple(h)])
    gs.append(tuple(g))
assert analysis(gs,True)[0]
counts={}
for k in range(1,4):
    for A in combinations(range(3),k):
        q=part(24,[gs[i] for i in range(3) if i not in A])
        incidence=tuple(tuple(frozenset(f[:i+1]) for i in A) for f in F)
        assert all((q[x]==q[y])==(incidence[x]==incidence[y]) for x in range(24) for y in range(24))
        counts[','.join(map(str,A))]=len(set(q))
assert list(counts.values()) == [4,6,4,12,12,12,24]
summary['tetrahedron_partial_flags']=counts

# Affine permutations on an integral basis, so every check survives base change.
points=[sp.zeros(3,1),sp.Matrix([1,0,0]),sp.Matrix([0,1,0]),sp.Matrix([0,0,1])]
matrices={}
for g in F:
    columns=[points[g[i]]-points[g[0]] for i in range(1,4)]
    A=sp.Matrix.hstack(*columns)
    sign=(-1)**sum(g[i]>g[j] for i in range(4) for j in range(i+1,4))
    assert A.det()==sign
    M=A.row_join(points[g[0]]).col_join(sp.Matrix([[0,0,0,1]]))
    for i in range(4):
        assert M*points[i].col_join(sp.ones(1,1)) == points[g[i]].col_join(sp.ones(1,1))
    matrices[g]=M
for g,h in product(F,repeat=2):
    assert matrices[g]*matrices[h] == matrices[compose(g,h)]
summary['integral_affine_tetrahedron']={'matrices':24,'products':576,'determinants':'sign of permutation'}

# Every finite poset has a labelling compatible with a linear extension.
# Enumerate all transitive subsets of the upper triangular relation through size four.
posets = subset_checks = 0
for n in range(1,5):
    pairs=list(combinations(range(n),2))
    for bits in range(1<<len(pairs)):
        rel={(i,i) for i in range(n)}|{p for k,p in enumerate(pairs) if bits>>k&1}
        if any((i,k) not in rel for i,j in rel for jj,k in rel if j==jj):
            continue
        posets+=1
        meet_bounded=True;join_bounded=True
        def least(S):
            return next((x for x in S if all((x,y) in rel for y in S)),None)
        def greatest(S):
            return next((x for x in S if all((y,x) in rel for y in S)),None)
        for mask in range(1<<n):
            A={i for i in range(n) if mask>>i&1}
            U={x for x in range(n) if all((a,x) in rel for a in A)}
            L={x for x in range(n) if all((x,a) in rel for a in A)}
            LB_U={x for x in range(n) if all((x,u) in rel for u in U)}
            assert least(U)==greatest(LB_U)
            subset_checks+=1
            if A and L and greatest(L) is None:meet_bounded=False
            if A and U and least(U) is None:join_bounded=False
        assert meet_bounded==join_bounded
summary['poset_sup_inf']={'labelled_posets':posets,'all_subset_checks':subset_checks}

# The repeated-edge example retains four actual incidences, hence a circle.
boundary=sp.Matrix([[-1,-1],[1,1]])
assert 2-boundary.rank()==1
single=boundary[:,0]
assert 1-single.rank()==0
summary['parallel_edges']={'two_edge_first_betti':1,'one_edge_first_betti':0}
summary['support_type_counts']={str(i):sum(max(A)==i for k in range(1,i+2) for A in combinations(range(i+1),k)) for i in range(4)}
assert list(summary['support_type_counts'].values())==[1,2,4,8]

path=Path(__file__).with_suffix('.json')
path.write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
