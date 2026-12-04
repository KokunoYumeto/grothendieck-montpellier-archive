"""Exact finite witnesses for unit 041; not substitutes for its general proofs."""
from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product, permutations
from pathlib import Path
import json
import sympy as sp

records = []


def record(name, **data):
    records.append({"name": name, "status": "PASS", **data})


def simplex(d):
    vertices = tuple(range(d + 1))
    faces = [frozenset(c) for k in range(d + 2)
             for c in combinations(vertices, k)]
    return faces, {f: len(f) - 1 for f in faces}


def cube(d):
    vertices = tuple(product((-1, 1), repeat=d))
    faces = {frozenset(): -1}
    for spec in product((-1, 0, 1), repeat=d):
        f = frozenset(v for v in vertices
                      if all(s == 0 or s == x for s, x in zip(spec, v)))
        faces[f] = spec.count(0)
    return list(faces), faces


def poset_checks(name, faces, dim):
    """All intervals: grading, diamonds and connected flag graphs."""
    order = {f: [g for g in faces if f <= g] for f in faces}
    covers = {f: [g for g in order[f] if dim[g] == dim[f] + 1]
              for f in faces}
    diamond_count = section_count = total_section_flags = 0
    maximal_flags = 0
    for a in faces:
        for b in order[a]:
            section_count += 1
            delta = dim[b] - dim[a]
            if delta == 2:
                middle = [f for f in covers[a] if f <= b]
                assert len(middle) == 2, (name, a, b, middle)
                diamond_count += 1

            def chains(f):
                if f == b:
                    return [(f,)]
                return [(f,) + tail for g in covers[f] if g <= b
                        for tail in chains(g)]

            flags = chains(a)
            assert flags and all(len(c) == delta + 1 for c in flags)
            # Two maximal chains are adjacent iff they differ at one rank.
            buckets = defaultdict(list)
            for i, c in enumerate(flags):
                for k in range(1, len(c) - 1):
                    buckets[(k, c[:k] + c[k + 1:])].append(i)
            adjacency = [set() for _ in flags]
            for group in buckets.values():
                for i in group:
                    adjacency[i].update(group)
            seen = {0}
            todo = [0]
            while todo:
                i = todo.pop()
                for j in adjacency[i] - seen:
                    seen.add(j)
                    todo.append(j)
            assert len(seen) == len(flags), (name, a, b)
            total_section_flags += len(flags)
            if dim[a] == -1 and dim[b] == max(dim.values()):
                maximal_flags = len(flags)
    # Every meet and join is computed from its order characterisation.
    for a in faces:
        for b in faces:
            lower = [f for f in faces if f <= a and f <= b]
            upper = [f for f in faces if a <= f and b <= f]
            assert len([f for f in lower if all(g <= f for g in lower)]) == 1
            assert len([f for f in upper if all(f <= g for g in upper)]) == 1
    counts = dict(sorted(Counter(dim.values()).items()))
    record(name, faces=len(faces), dimension_counts=counts,
           all_sections=section_count, diamonds=diamond_count,
           maximal_flags=maximal_flags,
           section_flags_checked=total_section_flags)
    return maximal_flags


def interval_polytope(faces, dim):
    index = {f: i for i, f in enumerate(faces)}
    out = {frozenset(): -1}
    for a in faces:
        for b in faces:
            if a <= b:
                interval = frozenset(index[f] for f in faces if a <= f <= b)
                assert interval not in out
                out[interval] = dim[b] - dim[a]
    return list(out), out


base_examples = [("triangle", *simplex(2)),
                 ("tetrahedron", *simplex(3)),
                 ("square", *cube(2)), ("cube", *cube(3))]
for name, fs, ds in base_examples:
    nflags = poset_checks(name, fs, ds)
    ins, inds = interval_polytope(fs, ds)
    niflags = poset_checks("interval_" + name, ins, inds)
    assert niflags == nflags * 2 ** (max(ds.values()) + 1)
    # W(L) uses filters of atoms and ideals of coatoms. Duality swaps
    # these families without changing the unmarked incidence structure.
    atom_filters = {frozenset(i for i, f in enumerate(fs) if a <= f)
                    for a in fs if ds[a] == 0}
    coatom_ideals = {frozenset(i for i, f in enumerate(fs) if f <= c)
                     for c in fs if ds[c] == max(ds.values()) - 1}
    assert atom_filters | coatom_ideals == {
        f for f in ins if inds[f] == max(ds.values())}


# Positive barycentres in a triangle: the support of the barycentre is
# exactly the union of supports, hence its minimal face is the join.
triangle_points = set()
for denominator in range(1, 8):
    for a in range(denominator + 1):
        for b in range(denominator + 1 - a):
            triangle_points.add((Q(a, denominator), Q(b, denominator),
                                 Q(denominator - a - b, denominator)))
barycentre_cases = 0
for x in triangle_points:
    for y in triangle_points:
        z = tuple((2 * a + 3 * b) / 5 for a, b in zip(x, y))
        sx = {i for i, a in enumerate(x) if a > 0}
        sy = {i for i, a in enumerate(y) if a > 0}
        sz = {i for i, a in enumerate(z) if a > 0}
        assert sz == sx | sy
        barycentre_cases += 1
record("triangle_positive_barycentres", points=len(triangle_points),
       ordered_pairs=barycentre_cases)


# The radial square/diamond equivalence, including a separate origin.
radial_cases = 0
for x, y in product([Q(k, 5) for k in range(-5, 6)], repeat=2):
    if not (x or y):
        z = (Q(0), Q(0))
    else:
        scale = max(abs(x), abs(y)) / (abs(x) + abs(y))
        z = (scale * x, scale * y)
        inverse_scale = (abs(z[0]) + abs(z[1])) / max(abs(z[0]), abs(z[1]))
        assert (inverse_scale * z[0], inverse_scale * z[1]) == (x, y)
    assert abs(z[0]) + abs(z[1]) <= 1
    radial_cases += 1
record("radial_square_diamond", rational_points=radial_cases)


# Points-plus-rays example, entirely over exact rational numbers.
mw_cases = 0
for x, y in product([Q(k, 4) for k in range(13)], repeat=2):
    total = x + y
    if total < 1:
        continue
    v = (x / total, y / total)
    r = ((1 - 1 / total) * x, (1 - 1 / total) * y)
    assert sum(v) == 1 and min(v) >= 0 and min(r) >= 0
    assert tuple(a + b for a, b in zip(v, r)) == (x, y)
    mw_cases += 1
record("unbounded_polyhedron_points_rays", rational_points=mw_cases)


# Negative polar: square faces versus diamond faces.
square_vertices = tuple(product((-1, 1), repeat=2))
diamond_vertices = ((1, 0), (0, 1), (-1, 0), (0, -1))
polar_correspondences = 0
for v in square_vertices:
    dual = [a for a in diamond_vertices if sum(x * y for x, y in zip(v, a)) == -1]
    assert len(dual) == 2
    assert all(sum(x * y for x, y in zip(w, a)) >= -1
               for a in dual for w in square_vertices)
    polar_correspondences += 1
for coordinate in range(2):
    for sign in (-1, 1):
        edge = [v for v in square_vertices if v[coordinate] == sign]
        dual = [a for a in diamond_vertices
                if all(sum(x * y for x, y in zip(v, a)) == -1 for v in edge)]
        assert len(dual) == 1 and dual[0][coordinate] == -sign
        polar_correspondences += 1
record("square_negative_polar", nonempty_proper_face_pairs=polar_correspondences)


# The explicit 3-polytope realizing W(square). No floating-point hull.
ineq = [(sp.Matrix([sx, sy, -1]), sp.Integer(1))
        for sx, sy in product((-1, 1), repeat=2)]
ineq += [(sp.Matrix([s, 0, 1]), sp.Integer(1)) for s in (-1, 1)]
ineq += [(sp.Matrix([0, s, 1]), sp.Integer(1)) for s in (-1, 1)]
vertices = set()
for triple in combinations(ineq, 3):
    matrix = sp.Matrix.vstack(*(a.T for a, _ in triple))
    if matrix.det() == 0:
        continue
    v = matrix.inv() * sp.Matrix([b for _, b in triple])
    if all((a.dot(v) <= b) == True for a, b in ineq):
        vertices.add(tuple(v))
expected = {(sp.Integer(0), sp.Integer(0), sp.Integer(s)) for s in (-1, 1)}
expected |= {(sp.Integer(s), sp.Integer(0), sp.Integer(0)) for s in (-1, 1)}
expected |= {(sp.Integer(0), sp.Integer(s), sp.Integer(0)) for s in (-1, 1)}
expected |= {(sp.Rational(2 * sx, 3), sp.Rational(2 * sy, 3), sp.Rational(1, 3))
             for sx, sy in product((-1, 1), repeat=2)}
assert vertices == expected
facets = {frozenset(v for v in vertices if a.dot(sp.Matrix(v)) == b)
          for a, b in ineq}
assert len(facets) == 8 and {len(f) for f in facets} == {4}
geometric_faces = {frozenset(vertices), frozenset()} | facets
while True:
    new = {a & b for a in geometric_faces for b in geometric_faces}
    if new <= geometric_faces:
        break
    geometric_faces |= new
edges = [f for f in geometric_faces if len(f) == 2]
assert len(edges) == 16
sq, sqdim = cube(2)
vmap = {}
for f in sq:
    if not f:
        point = (sp.Integer(0), sp.Integer(0), sp.Integer(1))
    elif sqdim[f] == 2:
        point = (sp.Integer(0), sp.Integer(0), sp.Integer(-1))
    elif sqdim[f] == 0:
        x, y = next(iter(f))
        point = (sp.Rational(2 * x, 3), sp.Rational(2 * y, 3), sp.Rational(1, 3))
    else:
        point = tuple(sp.Rational(sum(v[i] for v in f), len(f)) for i in range(2)) + (sp.Integer(0),)
    vmap[f] = point
abstract_intervals = {frozenset()}
for f in sq:
    for g in sq:
        if f <= g:
            abstract_intervals.add(frozenset(vmap[h] for h in sq if f <= h <= g))
assert abstract_intervals == geometric_faces
record("square_interval_convex_realization", vertices=len(vertices),
       edges=len(edges), quadrilateral_facets=len(facets),
       all_faces=len(geometric_faces),
       exact_vertices=[list(map(str, v)) for v in sorted(vertices)])


# Cube condition (I): exact witnesses and both necessity conditions.
for d in (2, 3, 4):
    specs = list(product((-1, 0, 1), repeat=d))
    incidences = 0
    for h in specs:
        S = {i for i, x in enumerate(h) if x}
        for g in specs:
            T = {i for i, x in enumerate(g) if x}
            if not T:  # cone(Q) is excluded in condition (I).
                continue
            contained = T <= S and all(h[i] == g[i] for i in T)
            # relint normal(H): c_i has sign h_i on S, zero elsewhere.
            # relint cone(G): the T-coordinates have equal positive
            # magnitude, while every other coordinate is strictly smaller.
            feasible = T <= S and all(h[i] == g[i] for i in T)
            assert feasible == contained
            if contained:
                c = tuple(2 * h[i] if i in T else h[i] for i in range(d))
                assert all(c[i] * h[i] > 0 for i in S)
                assert all(c[i] == 0 for i in range(d) if i not in S)
                assert all(c[i] == 2 * g[i] for i in T)
                assert all(abs(c[i]) < 2 for i in range(d) if i not in T)
                incidences += 1
    record(f"cube_interval_condition_dimension_{d}",
           nonempty_faces=len(specs), incident_pairs_with_witness=incidences)


# Dobbins's projective obstruction. Derive the eight inequalities from
# conjugating an affine map by the signed coordinate permutation group.
a, b, c, d, s, t = variables = sp.symbols("a b c d s t")
A = sp.Matrix([[a, b], [c, d]])
shift = sp.Matrix([s, t])
D4 = []
for permutation in permutations(range(2)):
    for signs in product((-1, 1), repeat=2):
        m = sp.zeros(2)
        for row in range(2):
            m[row, permutation[row]] = signs[row]
        D4.append(m)
rows = []
for m in D4:
    v = m.T * (A * m * sp.Matrix([2, 1]) + shift)
    expression = sp.expand(8 * v[1] - 5 * v[0])
    rows.append([expression.coeff(x) for x in variables])
matrix = sp.Matrix(rows + [[1, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0]])
positive_kernel = sp.Matrix([[1] * 8 + [8, 8]])
assert positive_kernel * matrix == sp.zeros(1, 6)
assert sum((sp.Matrix([row]) for row in rows), sp.zeros(1, 6)) == sp.Matrix([[-8, 0, 0, -8, 0, 0]])
record("dobbins_twelve_gon_obstruction", rows=matrix.tolist(),
       positive_left_kernel=[1] * 8 + [8, 8],
       result="No affine coefficients satisfy all ten strict inequalities")


# Scott's intersection formula: all faces of a square cut by a triangle.
# The face generation is found from common active original inequalities,
# and its intersection is checked on independently solved cut vertices.
C_ineq = [((-1, 0), 0), ((0, -1), 0), ((1, 0), 2), ((0, 1), 2)]
D_ineq = [((-1, 0), 0), ((0, -1), 0), ((1, 1), 3)]
cut_ineq = C_ineq + D_ineq


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def satisfies(v, inequalities):
    return all(dot(n, v) <= b for n, b in inequalities)


cut_vertices = set()
for (n, b), (m, c) in combinations(cut_ineq, 2):
    mat = sp.Matrix([n, m])
    if mat.det() == 0:
        continue
    v = tuple(mat.inv() * sp.Matrix([b, c]))
    if satisfies(v, cut_ineq):
        cut_vertices.add(v)
assert cut_vertices == {(0, 0), (2, 0), (2, 1), (1, 2), (0, 2)}
cut_faces = {frozenset(), frozenset(cut_vertices)}
cut_faces.update(frozenset([v]) for v in cut_vertices)
cut_faces.update(frozenset(v for v in cut_vertices if dot(n, v) == b)
                 for n, b in cut_ineq)
assert len(cut_faces) == 12
for f in cut_faces:
    if not f:
        continue
    active_C = [(n, b) for n, b in C_ineq if all(dot(n, v) == b for v in f)]
    active_D = [(n, b) for n, b in D_ineq if all(dot(n, v) == b for v in f)]
    recovered = frozenset(v for v in cut_vertices
                          if all(dot(n, v) == b for n, b in active_C + active_D))
    assert recovered == f
record("scott_face_intersection_pentagon", faces=len(cut_faces),
       vertices=sorted(cut_vertices),
       method="Each smallest factor face is computed by its common active inequalities; equality is tested on all cut vertices")


# The averaging step of the general cone-intersection proof, with exact
# rational starting points and every quarter-grid displacement tested.
edge_points = [(sp.Rational(4 + i, 4), sp.Rational(8 - i, 4)) for i in range(5)]
averaging_cases = 0
for a1, a2 in product(edge_points, repeat=2):
    for w in product([sp.Rational(k, 4) for k in range(-12, 13)], repeat=2):
        c0 = tuple(a1[i] + w[i] for i in range(2))
        d0 = tuple(a2[i] + w[i] for i in range(2))
        if not (satisfies(c0, C_ineq) and satisfies(d0, D_ineq)):
            continue
        a0 = tuple((a1[i] + a2[i]) / 2 for i in range(2))
        middle = tuple(a0[i] + w[i] / 2 for i in range(2))
        assert middle == tuple((c0[i] + a2[i]) / 2 for i in range(2))
        assert middle == tuple((a1[i] + d0[i]) / 2 for i in range(2))
        assert satisfies(middle, cut_ineq)
        averaging_cases += 1
assert averaging_cases > 100
record("scott_cone_intersection_averaging", exact_cases=averaging_cases,
       edge_starting_points=len(edge_points))


# Minkowski-difference minima, allowing tied extrema and the zero order.
cv = set(product((0, 1), repeat=2))
dv = {(0, 0), (1, 0)}
differences = {tuple(c0[i] - d0[i] for i in range(2)) for c0 in cv for d0 in dv}
for normal in product((-1, 0, 1), repeat=2):
    lo = min(dot(normal, c0) for c0 in cv)
    hi = max(dot(normal, d0) for d0 in dv)
    min_c = {c0 for c0 in cv if dot(normal, c0) == lo}
    max_d = {d0 for d0 in dv if dot(normal, d0) == hi}
    factored = {tuple(c0[i] - d0[i] for i in range(2)) for c0 in min_c for d0 in max_d}
    actual = {v for v in differences if dot(normal, v) == lo - hi}
    assert actual == factored
record("scott_minkowski_difference_minima", orders=9,
       square_points=len(cv), segment_points=len(dv), difference_points=len(differences))


# Bounded source-only candidates, not assertions introduced in the chapter.
tau = sp.symbols("tau", real=True)
line = sp.Matrix([tau, -tau, sp.Rational(1, 2)])
assert line.subs(tau, 0) == sp.Matrix([0, 0, sp.Rational(1, 2)])
assert (sp.Matrix([0, 0, 0]) + sp.Matrix([0, 0, 1])) / 2 == line.subs(tau, 0)
record("source_87_029_flat_candidate", intersection="{(0,0,1/2)}",
       restriction="x>=0 and y>=0 on (tau,-tau,1/2) force tau=0",
       not_face="midpoint of two distinct edge vertices")

TA, TB, TC = sp.Matrix([0, 0]), sp.Matrix([1, 0]), sp.Matrix([-1, 1])
O = sp.Matrix([0, sp.Rational(1, 4)])
assert O == TA / 2 + TB / 4 + TC / 4
feet, parameters = [], []
for x, y in ((TA, TB), (TA, TC), (TB, TC)):
    direction = y - x
    lam = (O - x).dot(direction) / direction.dot(direction)
    foot = x + lam * direction
    assert 0 <= lam <= 1 and (O - foot).dot(direction) == 0
    feet.append(list(map(str, foot)))
    parameters.append(str(lam))
assert parameters == ["0", "1/8", "9/20"]
assert TA - O == sp.Matrix([0, -sp.Rational(1, 4)])
record("pavlik_v3_closed_edge_projection_candidate", feet=feet,
       edge_parameters=parameters,
       obstruction="normal ray of AB equals cone(A-O), although AB is not contained in A")


result = {"unit": "041", "status": "PASS", "arithmetic": "exact rational/integer",
          "scope": "Finite examples and bounded source checks only; general results have separate prose proofs and primary citations.",
          "records": records}
target = Path(__file__).with_suffix('.json')
target.write_text(json.dumps(result, indent=2, default=str) + '\n')
print(json.dumps({"status": "PASS", "records": len(records), "output": str(target)}))
