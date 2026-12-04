"""Exact witnesses for unit 042; no floating-point geometry or source mutation.

General proofs are supplied in the chapter. These checks use vertex incidence,
integer determinants, finite affine spaces and projective linear equations to
test the worked models independently of the prose descriptions.
"""
from itertools import product, permutations, combinations
from collections import Counter
from functools import reduce
from math import comb, factorial, gcd
from pathlib import Path
import json
import sympy as sp

records = []


def record(name, **details):
    records.append(dict(name=name, status="PASS", **details))


def cube_patterns(n):
    return list(product((-1, 0, 1), repeat=n))


def cube_mask(pat, vertices):
    return sum(1 << j for j, v in enumerate(vertices)
               if all(a == 0 or a == b for a, b in zip(pat, v)))


def apply_signed(pat, perm, signs):
    out = [0] * len(pat)
    for i, val in enumerate(pat):
        out[perm[i]] = signs[i] * val
    return tuple(out)


def compose(p, q):
    return tuple(p[j] for j in q)


pair_cases = 0
f_vectors = {}
for n in range(6):
    vertices = list(product((-1, 1), repeat=n))
    patterns = cube_patterns(n)
    masks = {pat: cube_mask(pat, vertices) for pat in patterns}
    inverse = {v: k for k, v in masks.items()}
    assert len(inverse) == 3 ** n
    all_masks = [0] + list(inverse)
    counts = Counter(p.count(0) for p in patterns)
    assert [counts[d] for d in range(n + 1)] == [2 ** (n-d) * comb(n, d) for d in range(n+1)]
    assert sum((-1) ** d * counts[d] for d in range(n + 1)) == 1
    f_vectors[n] = [counts[d] for d in range(n + 1)]
    for left, right in product(all_masks, repeat=2):
        intersection = left & right
        assert intersection in all_masks
        union = left | right
        # The meet of all actual vertex sets of faces containing the union.
        actual_join = reduce(lambda a, b: a & b,
                             (f for f in all_masks if f & union == union))
        if not left:
            expected = right
        elif not right:
            expected = left
        else:
            a, b = inverse[left], inverse[right]
            pat = tuple(x if x == y else 0 for x, y in zip(a, b))
            expected = masks[pat]
        assert actual_join == expected
        pair_cases += 1
    facets = [masks[p] for p in patterns if p.count(0) == n - 1]
    if n:
        assert len(facets) == 2*n
        assert all(sum(f & g == 0 for g in facets if g != f) == 1 for f in facets)
record("cube_face_lattices", dimensions=list(range(6)), face_vectors=f_vectors,
       ordered_pairs=pair_cases, dimension_three_nonempty=27)

flag_total = 0
centers = {}
for n in range(6):
    vertex_list = list(product((-1, 1), repeat=n))
    vertex_index = {v: i for i, v in enumerate(vertex_list)}
    flags = set()
    for v in vertex_list:
        for release in permutations(range(n)):
            p = list(v)
            chain = [tuple(p)]
            for i in release:
                p[i] = 0
                chain.append(tuple(p))
            flags.add(tuple(chain))
    assert len(flags) == 2**n * factorial(n)
    reference = tuple(tuple(0 if i < d else 1 for i in range(n)) for d in range(n+1))
    images, group = set(), []
    for perm in permutations(range(n)):
        for signs in product((-1, 1), repeat=n):
            images.add(tuple(apply_signed(p, perm, signs) for p in reference))
            group.append(tuple(vertex_index[apply_signed(v, perm, signs)] for v in vertex_list))
    assert images == flags and len(set(group)) == len(group)
    generators = []
    for i in range(n):
        signs = tuple(-1 if j == i else 1 for j in range(n))
        generators.append(tuple(vertex_index[apply_signed(v, tuple(range(n)), signs)] for v in vertex_list))
    for i in range(n-1):
        perm = list(range(n)); perm[i], perm[i+1] = perm[i+1], perm[i]
        generators.append(tuple(vertex_index[apply_signed(v, perm, (1,)*n)] for v in vertex_list))
    central = [g for g in group if all(compose(g,h) == compose(h,g) for h in generators)]
    assert len(central) == (1 if n == 0 else 2)
    centers[n] = len(central)
    flag_total += len(flags)
record("flags_and_central_inversion", dimensions=list(range(6)), total_flags=flag_total,
       cube3_flags=48, center_orders=centers)

surjection_cases = []
for sizes in [(1,), (1,1), (1,2), (2,2), (2,3), (2,2,2)]:
    fibers, start = [], 0
    for size in sizes:
        fibers.append(frozenset(range(start,start+size))); start += size
    sections = {frozenset(x for x in choices if x is not None)
                for choices in product(*[(None,)+tuple(f) for f in fibers])}
    atoms = {next(iter(s)) for s in sections if len(s) == 1}
    assert atoms == set(range(start))
    incompatible = {frozenset((a,b)) for a,b in combinations(atoms,2)
                    if not any({a,b}.issubset(s) for s in sections)}
    assert incompatible == {frozenset((a,b)) for f in fibers for a,b in combinations(f,2)}
    automorphisms = 0
    for p in permutations(range(start)):
        transformed = {frozenset(p[x] for x in s) for s in sections}
        automorphisms += transformed == sections
    expected = reduce(lambda a,b: a*b, (factorial(s) for s in sizes), 1)
    expected *= reduce(lambda a,b: a*b, (factorial(m) for m in Counter(sizes).values()), 1)
    assert automorphisms == expected
    surjection_cases.append(dict(fiber_sizes=sizes, sections=len(sections), automorphisms=automorphisms))
record("partial_section_reconstruction", models=surjection_cases)

Q = sp.Rational
saturation_pairs = 0
for n in [1,2,3]:
    points = list(product([Q(-1),Q(-1,2),Q(0),Q(1,2),Q(1)],repeat=n))
    for u,v in product(points,repeat=2):
        lo, hi = -sp.oo, sp.oo
        for x,y in zip(u,v):
            if x != y:
                a,b = sorted(((-1-x)/(y-x),(1-x)/(y-x)))
                lo,hi = max(lo,a),min(hi,b)
        extend_both = lo < 0 and hi > 1
        same_pattern = all((abs(x) != 1 and abs(y) != 1) or x == y for x,y in zip(u,v))
        assert extend_both == same_pattern
        saturation_pairs += 1
record("segment_saturation_criterion", rational_point_pairs=saturation_pairs)

points = [(0,0),(2,0),(1,1),(0,1)]
for i in range(4):
    a,b,c = [sp.Matrix(points[j%4]) for j in (i,i+1,i+2)]
    assert sp.det(sp.Matrix.hstack(b-a,c-b)) > 0
x,y = sp.symbols('x y')
intersection = sp.solve([x,x+y-2],(x,y))
assert intersection == {x:0,y:2} and (0,2) not in points
record("nonparallelogram_supports", convex_vertices=points,
       opposite_supporting_line_intersection=[0,2], registered_vertex=False)

ring_cases = []
for modulus,n in product([2,3,4,5,6],[1,2,3]):
    space = list(product(range(modulus),repeat=n)); index = {x:i for i,x in enumerate(space)}
    affine_actions, linear_actions = set(), set()
    for perm in permutations(range(n)):
        for signs in product((-1,1),repeat=n):
            aff, lin = [], []
            for x in space:
                a,b = [0]*n,[0]*n
                for i in range(n):
                    a[perm[i]] = (x[i] if signs[i]==1 else 1-x[i]) % modulus
                    b[perm[i]] = signs[i]*x[i] % modulus
                aff.append(index[tuple(a)]); lin.append(index[tuple(b)])
            affine_actions.add(tuple(aff)); linear_actions.add(tuple(lin))
    centered = {tuple((2*x-1)%modulus for x in v) for v in space}
    assert len(affine_actions) == 2**n*factorial(n)
    assert len(linear_actions) == (factorial(n) if modulus==2 else 2**n*factorial(n))
    assert len(centered) == (modulus//gcd(modulus,2))**n
    ring_cases.append(dict(modulus=modulus,dimension=n,affine_symmetries=len(affine_actions),
                           signed_linear_image=len(linear_actions),centering_image=len(centered)))
record("ring_hypotheses", models=ring_cases)


def rank_mod(rows,p):
    a = [[int(x)%p for x in row] for row in rows]
    if not a: return 0
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r,len(a)) if a[i][c]),None)
        if pivot is None: continue
        a[r],a[pivot] = a[pivot],a[r]
        inv = pow(a[r][c],-1,p); a[r] = [x*inv%p for x in a[r]]
        for i in range(len(a)):
            if i != r:
                k = a[i][c]; a[i] = [(x-k*y)%p for x,y in zip(a[i],a[r])]
        r += 1
        if r == len(a): break
    return r


space = list(product(range(2),repeat=3))
facets = {frozenset(v for v in space if v[i]==a) for i in range(3) for a in range(2)}
general, marked = 0,0
for entries in product(range(2),repeat=9):
    m = [entries[i*3:(i+1)*3] for i in range(3)]
    if rank_mod(m,2) != 3: continue
    for shift in space:
        def image(v): return tuple((sum(m[i][j]*v[j] for j in range(3))+shift[i])%2 for i in range(3))
        general += 1
        marked += {frozenset(image(v) for v in f) for f in facets} == facets
assert general == 1344 and marked == 48
record("binary_affine_space_vs_cube", all_affine_automorphisms=general, six_facet_preservers=marked)

complement_dets, basis_cases = [],0
for n in range(1,7):
    eye = sp.eye(2*n)
    relations = [eye[:,2*i]+eye[:,2*i+1]-eye[:,2*n-2]-eye[:,2*n-1] for i in range(n-1)]
    complement = [eye[:,2*i] for i in range(n)]+[eye[:,2*n-1]]
    determinant = sp.det(sp.Matrix.hstack(*(relations+complement)))
    assert abs(determinant)==1
    complement_dets.append(int(determinant))
    if n <= 5:
        basis = sp.eye(n+1); q = basis[:,0]
        for bits in product(range(2),repeat=n):
            selected = [basis[:,i+1] if bit==0 else q-basis[:,i+1] for i,bit in enumerate(bits)]
            for j in range(n):
                det = sp.det(sp.Matrix.hstack(*(selected+[q-selected[j]])))
                assert abs(det)==1
                basis_cases += 1
record("universal_cocube_integral_bases", direct_summand_dimensions=list(range(1,7)),
       complement_determinants=complement_dets, full_section_plus_opposite_cases=basis_cases)


def affine_span(points,p):
    if not points: return frozenset()
    origin = points[0]; n = len(origin)
    directions = [tuple((a-b)%p for a,b in zip(v,origin)) for v in points[1:]]
    return frozenset(tuple((origin[j]+sum(c*d[j] for c,d in zip(coeff,directions)))%p for j in range(n))
                     for coeff in product(range(p),repeat=len(directions)))


flat_cases, flat_pairs = [],0
for n,p in product([1,2,3,4],[2,3]):
    vertices = []
    for i in range(n):
        v = (0,)+tuple(1 if j==i else 0 for j in range(n-1))
        w = (1,)+tuple((-x)%p for x in v[1:])
        vertices += [v,w]
    assert len(set(vertices))==2*n
    sections = [frozenset(2*i+bit for i,bit in enumerate(choices) if bit is not None)
                for choices in product((None,0,1),repeat=n)]
    flats = {s:affine_span([vertices[i] for i in sorted(s)],p) for s in sections}
    assert len(set(flats.values())) == 3**n
    for s,flat in flats.items():
        assert {i for i,v in enumerate(vertices) if v in flat} == set(s)
        if s: assert len(flat) == p**(len(s)-1)
    for s,t in product(sections,repeat=2):
        assert (flats[s] <= flats[t]) == (s <= t)
        flat_pairs += 1
    ambient = frozenset(product(range(p),repeat=n))
    listed = set(flats.values())|{ambient}
    opposite_listed = []
    for i in range(n):
        line = affine_span(vertices[2*i:2*i+2],p)
        opposite_listed.append(line in listed)
    assert all(opposite_listed) if n==1 else not any(opposite_listed)
    flat_cases.append(dict(dimension=n,characteristic=p,marked_vertices=2*n,
                           proper_affine_flats=len(flats),opposite_line_is_top=(n==1)))
record("finite_field_cocube_incidence", models=flat_cases, ordered_partial_span_pairs=flat_pairs)

projective_nullities = {}
for n in range(1,6):
    equations = []
    width = n+1
    for v in product((0,1),repeat=n):
        h = (1,)+v
        for j in range(1,width):
            row = [0]*(width*width)
            for k in range(width):
                row[j*width+k] += h[k]
                row[k] -= v[j-1]*h[k]
            equations.append(row)
    nullity = width*width-sp.Matrix(equations).rank()
    assert nullity == (2 if n==1 else 1)
    projective_nullities[n] = nullity
t,a,b = sp.symbols('t a b',positive=True)
f = a*t/(1+(a-1)*t)
assert sp.simplify(sp.diff(f,t)-a/(1+(a-1)*t)**2)==0
assert sp.simplify(f.subs(t,b*t/(1+(b-1)*t))-a*b*t/(1+(a*b-1)*t))==0
record("projective_cube_rigidity", homogeneous_matrix_solution_dimensions=projective_nullities,
       interval_family_composition="a,b -> ab", interval_derivative="a/(1+(a-1)t)^2")

pairing_dets = {}
for n in range(1,8):
    # Columns are q-2p_n, then p_i-p_n; rows evaluate the p_i coefficients.
    matrix = sp.zeros(n)
    matrix[n-1,0] = -2
    for i in range(n-1): matrix[i,i+1]=1; matrix[n-1,i+1]=-1
    determinant = int(matrix.det())
    assert abs(determinant)==2 and rank_mod(matrix.tolist(),2)==n-1
    pairing_dets[n] = determinant
record("translation_pairing", dimensions=list(range(1,8)), determinants=pairing_dets,
       characteristic_two_rank="n-1", full_augmented_pairing="nondegenerate")

result = dict(unit="042",status="PASS",arithmetic="exact integers, rationals and finite fields",
              scope="Worked models supplement the chapter's universal proofs; no claim that finite samples prove all dimensions.",
              records=records)
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print('PASS',len(records),'records')
