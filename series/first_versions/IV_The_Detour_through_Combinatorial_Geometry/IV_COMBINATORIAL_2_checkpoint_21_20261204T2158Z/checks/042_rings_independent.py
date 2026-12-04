"""Independent exact calculations for unit 042; no writer code is imported.

These are mathematical certificates. They make no source-reading or editorial
decisions. The single low-dimensional source observation is labelled separately.
"""
from collections import Counter
from fractions import Fraction
from itertools import product, permutations, combinations
from math import comb, factorial
from pathlib import Path
import json
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

records = []

def record(name, **details):
    records.append(dict(name=name, status="PASS", **details))

def partial_sections(sizes):
    fibers = []
    k = 0
    for m in sizes:
        fibers.append(tuple(range(k, k + m)))
        k += m
    ps = [frozenset(x for x in t if x is not None)
          for t in product(*[(None,) + f for f in fibers])]
    return fibers, ps

for sizes in [(), (1,), (1, 1, 2), (2, 3), (3, 3), (1, 2, 2)]:
    fibers, ps = partial_sections(sizes)
    atoms = [a for a in ps if a and not any(b and b < a for b in ps)]
    assert len(atoms) == sum(sizes)
    relation = {(next(iter(a)), next(iter(b))) for a in atoms for b in atoms
                if a == b or not any(a <= c and b <= c for c in ps)}
    expected = {(a, b) for f in fibers for a in f for b in f}
    assert relation == expected
    count = 0
    for p in permutations(range(sum(sizes))):
        if all(((p[a], p[b]) in relation) == ((a, b) in relation)
               for a in range(len(p)) for b in range(len(p))):
            assert {frozenset(p[a] for a in t) for t in ps} == set(ps)
            count += 1
    target = 1
    for m in sizes:
        target *= factorial(m)
    for multiplicity in Counter(sizes).values():
        target *= factorial(multiplicity)
    assert count == target
    record("partial-section reconstruction", fibers=list(sizes),
           poset_elements=len(ps), complete_atom_automorphisms=count)

pair_count = diamond_count = flag_total = 0
for n in range(6):
    vertices = tuple(product((-1, 1), repeat=n))
    pattern = tuple(product((-1, 0, 1), repeat=n))
    sets = {a: frozenset(v for v in vertices
                         if all(x == 0 or x == y for x, y in zip(a, v)))
            for a in pattern}
    faces = [frozenset()] + list(sets.values())
    assert len(set(faces)) == 3**n + 1
    rank = {f: 0 if not f else (len(f).bit_length() - 1) + 1 for f in faces}
    for a in pattern:
        for b in pattern:
            pair_count += 1
            fa, fb = sets[a], sets[b]
            conflict = any(x and y and x != y for x, y in zip(a, b))
            meet = frozenset() if conflict else sets[tuple(x or y for x, y in zip(a, b))]
            assert fa & fb == meet
            containing = [f for f in faces if fa <= f and fb <= f]
            geometric_join = frozenset.intersection(*containing)
            shared = tuple(x if x == y else 0 for x, y in zip(a, b))
            assert geometric_join == sets[shared]
    for f in faces:
        for g in faces:
            if f <= g and rank[g] - rank[f] == 2:
                interval = [h for h in faces if f <= h <= g]
                assert len(interval) == 4
                diamond_count += 1
    chains = {frozenset(): 1}
    for f in sorted(faces[1:], key=lambda f: rank[f]):
        chains[f] = sum(chains[g] for g in faces
                        if g < f and rank[f] - rank[g] == 1)
    assert chains[frozenset(vertices)] == 2**n * factorial(n)
    flag_total += chains[frozenset(vertices)]
    assert [sum(rank[f] == d + 1 for f in faces) for d in range(n + 1)] == [
        2**(n-d) * comb(n, d) for d in range(n + 1)]
    assert sum((-1)**d * 2**(n-d) * comb(n,d) for d in range(n+1)) == 1
record("cube face lattices from vertex sets", dimensions=list(range(6)),
       ordered_nonempty_face_pairs=pair_count, diamond_intervals=diamond_count,
       complete_flags=flag_total)

grid = [Fraction(-1), Fraction(-1,2), Fraction(0), Fraction(1,2), Fraction(1)]
segment_count = 0
for n in range(1,4):
    pts = list(product(grid, repeat=n))
    for u in pts:
        for v in pts:
            segment_count += 1
            lower, upper = None, None
            for a,b in zip(u,v):
                d = a-b
                if not d:
                    continue
                l,h = sorted(((Fraction(-1)-b)/d, (Fraction(1)-b)/d))
                lower = l if lower is None else max(lower,l)
                upper = h if upper is None else min(upper,h)
            extends = (lower is None or lower < 0) and (upper is None or upper > 1)
            saturation_u = {(i,a) for i,a in enumerate(u) if abs(a)==1}
            saturation_v = {(i,a) for i,a in enumerate(v) if abs(a)==1}
            assert extends == (saturation_u == saturation_v)
record("two-sided segment extension", exact_rational_pairs=segment_count)

def cube_matrix(p, signs, modulus):
    n = len(p)
    a = [[0]*n for _ in range(n)]
    for i in range(n):
        a[p[i]][i] = signs[i] % modulus
    return tuple(tuple(r) for r in a)

for m in [2,3,4,6,9]:
    matrices = {cube_matrix(p,signs,m) for p in permutations(range(3))
                for signs in product((-1,1), repeat=3)}
    assert len(matrices) == (6 if m == 2 else 48)
    center_image = Counter((2*x-1) % m for x in range(m))
    expected_fiber = 2 if m % 2 == 0 else 1
    assert set(center_image.values()) == {expected_fiber}
record("signed-line and centering scalar conditions", moduli=[2,3,4,6,9],
       signed_image_orders=[6,48,48,48,48])

binary = tuple(product(range(2),repeat=3))
facets = {frozenset(v for v in binary if v[i]==b) for i in range(3) for b in range(2)}
all_affine = marked = 0
for entries in product(range(2), repeat=9):
    a = S.Matrix(3,3,entries)
    if int(a.det()) % 2 == 0:
        continue
    for t in binary:
        all_affine += 1
        def image(v):
            return tuple((sum(int(a[i,j])*v[j] for j in range(3))+t[i])%2
                         for i in range(3))
        if {frozenset(image(v) for v in f) for f in facets} == facets:
            marked += 1
assert (all_affine,marked) == (1344,48)
record("binary affine stabilizer of the six facets", all_affine=all_affine,
       marked_stabilizer=marked)

full_basis_count = 0
pairing_smith = []
for n in range(1,8):
    eye = S.eye(2*n)
    q_old = eye[:,2*n-2] + eye[:,2*n-1]
    rels = [eye[:,2*i]+eye[:,2*i+1]-q_old for i in range(n-1)]
    completion = S.Matrix.hstack(*(rels+[q_old]+[eye[:,2*i] for i in range(n)]))
    assert abs(int(completion.det())) == 1
    q = S.eye(n+1)[:,0]
    reps = [S.eye(n+1)[:,i+1] for i in range(n)]
    if n <= 6:
        for signs in product(range(2), repeat=n):
            section = [reps[i] if not signs[i] else q-reps[i] for i in range(n)]
            for j in range(n):
                full_basis_count += 1
                a = S.Matrix.hstack(*(section+[q-section[j]]))
                assert abs(int(a.det())) == 1
    w = S.Matrix.hstack(q-2*reps[-1],*(r-reps[-1] for r in reps[:-1]))
    eps = S.Matrix([[2]+[1]*n])
    assert eps*w == S.zeros(1,n)
    pairing = w[1:,:]
    assert abs(int(pairing.det())) == 2
    snf = smith_normal_form(pairing,domain=ZZ)
    diagonal = [abs(int(snf[i,i])) for i in range(n)]
    assert diagonal == [1]*(n-1)+[2]
    pairing_smith.append(diagonal)
record("integral cocube relation and affine bases", ranks=list(range(1,8)),
       all_full_section_plus_opposite_determinants=full_basis_count)
record("restricted translation pairing", ranks=list(range(1,8)),
       smith_diagonals=pairing_smith)

def cocube_points(n,m):
    out = []
    for i in range(n):
        a=[0]*n
        if i<n-1:a[i+1]=1
        b=[0]*n;b[0]=1
        if i<n-1:b[i+1]=m-1
        out.extend((tuple(a),tuple(b)))
    return out

def affine_span(points,m,n):
    if not points:return frozenset()
    base=points[0]
    diffs=[tuple((x-y)%m for x,y in zip(p,base)) for p in points[1:]]
    return frozenset(tuple((base[i]+sum(c*d[i] for c,d in zip(coeffs,diffs)))%m
                           for i in range(n))
                     for coeffs in product(range(m),repeat=len(diffs)))

span_comparisons = no_extra_vertices = 0
for n in range(1,4):
    _, ps=partial_sections([2]*n)
    for m in [2,3,4,6]:
        points=cocube_points(n,m)
        assert len(set(points))==2*n
        spans={a:affine_span([points[i] for i in sorted(a)],m,n) for a in ps}
        for a in ps:
            no_extra_vertices += 1
            assert len(spans[a]) == (0 if not a else m**(len(a)-1))
            assert {i for i,p in enumerate(points) if p in spans[a]} == set(a)
            for b in ps:
                span_comparisons += 1
                assert (spans[a] <= spans[b]) == (a <= b)
        if n>=2:
            lines={spans[a] for a in ps if len(a)==2}
            for i,j in combinations(range(2*n),2):
                assert (affine_span([points[i],points[j]],m,n) not in lines) == (i//2==j//2)
record("cocube marked-flat order over fields and nonreduced rings",
       dimensions=[1,2,3],moduli=[2,3,4,6],
       span_comparisons=span_comparisons,partial_sections_with_no_extra_vertex=no_extra_vertices)

quad=[S.Point(0,0),S.Point(2,0),S.Point(1,1),S.Point(0,1)]
turns=[]
for i in range(4):
    u=quad[(i+1)%4]-quad[i];v=quad[(i+2)%4]-quad[(i+1)%4]
    turns.append(u.x*v.y-u.y*v.x)
assert all(x>0 for x in turns)
intersection=S.Line(quad[1],quad[2]).intersection(S.Line(quad[3],quad[0]))
assert intersection==[S.Point(0,2)]
assert not S.Polygon(*quad).encloses_point(intersection[0])
record("opposite affine supports versus abstract meet", strict_convex_turns=list(map(int,turns)),
       extra_intersection=[0,2])

for n in [2,3,4]:
    c=S.symbols(f'c0:{n}');a=S.symbols(f'a0:{n}')
    eqs=[a[i]-1-c[i] for i in range(n)]
    for i,j in combinations(range(n),2):
        eqs += [a[i]-1-c[i]-c[j],a[j]-1-c[i]-c[j]]
    sol=S.solve(eqs,list(a)+list(c),dict=True)
    assert sol==[{**{x:1 for x in a},**{x:0 for x in c}}]
t,a=S.symbols('t a',real=True)
f=a*t/(1+(a-1)*t)
assert S.factor(S.diff(f,t)-a/(1+(a-1)*t)**2)==0
assert f.subs(t,0)==0 and S.simplify(f.subs(t,1))==1
assert S.diff(f.subs(a,2),t,2)!=0
record("projective cube rigidity and interval exception", rigid_dimensions=[2,3,4])

# The following concerns the writer's segregated source observation only.
for m in [2,3,4,6]:
    points=cocube_points(1,m)
    assert affine_span(points,m,1)==frozenset(product(range(m),repeat=1))
record("findings-only: one-dimensional joining line is the top flat",
       scope="source70/121 literal condition(a), not a new chapter result",
       coefficient_rings=[2,3,4,6])

out={'auditor':'rings_writer','records':records,'total':len(records),
     'independence':'No writer certificate or generated table is imported.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'records':len(records),'status':'PASS','output':str(Path(__file__).with_suffix('.json'))}))
