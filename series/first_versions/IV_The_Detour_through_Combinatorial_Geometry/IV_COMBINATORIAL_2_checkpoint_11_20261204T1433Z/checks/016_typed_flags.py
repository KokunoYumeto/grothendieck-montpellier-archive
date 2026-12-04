"""Exact checks of the concrete examples in the authored typed-flag unit.

This program checks finite mathematics; it does not generate reading rows,
proof text, or semantic source records.
"""
from itertools import permutations, combinations
from pathlib import Path
import hashlib
import json
import sympy as sp

root = Path(__file__).resolve().parents[1]
flags = tuple(permutations(range(4)))
T = frozenset(range(3))

def switch(f, i):
    f = list(f)
    f[i], f[i+1] = f[i+1], f[i]
    return tuple(f)

def orbit(f, indices):
    found = {f}
    pending = [f]
    while pending:
        x = pending.pop()
        for i in indices:
            y = switch(x, i)
            if y not in found:
                found.add(y)
                pending.append(y)
    return frozenset(found)

types = [frozenset(A) for size in range(1,4)
         for A in combinations(T,size)]
quotients = {A: {orbit(f,T-A) for f in flags} for A in types}
counts = {''.join(map(str, sorted(A))):len(quotients[A]) for A in types}
assert counts == {'0':4,'1':6,'2':4,'01':12,'02':12,'12':12,'012':24}

# All compatible pairs of vertex-edge and edge-face flags have one lift.
A, B, C = map(frozenset, ((0,1),(1,2),(1,)))
pairs = {}
for f in flags:
    pair = (orbit(f,T-A), orbit(f,T-B))
    pairs.setdefault(pair,[]).append(f)
compatible = {(a,b) for a in quotients[A] for b in quotients[B]
              if orbit(next(iter(a)),T-C)==orbit(next(iter(b)),T-C)}
assert set(pairs)==compatible and all(len(v)==1 for v in pairs.values())
assert len(compatible)==24

# Exact residual orthogonality, lower orbit sizes, and all q restrictions.
for f in flags:
    assert orbit(f,(0,)) & orbit(f,(2,)) == {f}
F = {i:{orbit(f,range(i+1,3)) for f in flags} for i in range(3)}
assert [len(F[i]) for i in range(3)] == [4,12,24]
residue_sizes = {}
checked_q_orbits = 0
for i in range(1,3):
    Hi = tuple(range(i+1,3))
    Li = tuple(range(i))
    def qi(f):
        return orbit(f,Hi)
    lower_orbits = {frozenset(qi(x) for x in orbit(f,Li)) for f in flags}
    residue_sizes[str(i)] = sorted({len(O) for O in lower_orbits})
    for O in lower_orbits:
        for coset in O:
            f = next(iter(coset))
            for k in Li:
                assert qi(switch(f,k)) != coset
        for j in range(i):
            K = tuple(range(j+1,i))
            Lj = tuple(range(j))
            Hj = tuple(range(j+1,3))
            def qij(f):
                return frozenset(qi(x) for x in orbit(f,K))
            domains = {qij(next(iter(c))) for c in O}
            orb_reps = {}
            for d in domains:
                f = next(iter(next(iter(d))))
                lo = frozenset(qij(x) for x in orbit(f,Lj))
                orb_reps[lo] = f
            for lo,f in orb_reps.items():
                images = {orbit(next(iter(next(iter(d)))),Hj) for d in lo}
                assert len(images)==len(lo)
                expected = {orbit(x,Hj) for x in orbit(f,Lj)}
                assert images==expected
                checked_q_orbits += 1
assert residue_sizes == {'1':[2],'2':[6]}

# Two genuine edges with the same endpoints give a four-cycle order complex.
vertices = ('u','v','e','eprime')
relations = {('u','e'),('v','e'),('u','eprime'),('v','eprime')}
degree = {v:sum(v in edge for edge in relations) for v in vertices}
assert set(degree.values())=={2} and len(relations)==len(vertices)==4
for edge in ('e','eprime'):
    lower = {x for x,y in relations if y==edge}|{edge}
    assert len(lower)==3
upper = lambda a: {x for x in vertices if all(v==x or (v,x) in relations for v in a)}
assert upper(('u','v'))=={'e','eprime'}
assert ('e','eprime') not in relations and ('eprime','e') not in relations

# The ordered triangular boundary contains all comparable pairs but no triple.
boundary = {frozenset(A) for n in (1,2) for A in combinations(range(3),n)}
assert len(boundary)==6 and frozenset(range(3)) not in boundary

# Integer affine formulas, valid after any scalar extension.
points = [sp.zeros(3,1)] + [sp.eye(3)[:,i] for i in range(3)]
aff = {}
for g in flags:
    t = points[g[0]]
    M = sp.Matrix.hstack(*(points[g[i]]-t for i in (1,2,3)))
    inversions = sum(g[i]>g[j] for i in range(4) for j in range(i+1,4))
    assert M.det()==(-1)**inversions
    assert all(M*points[i]+t==points[g[i]] for i in range(4))
    aff[g]=(M,t)
for g in flags:
    for h in flags:
        gh = tuple(g[h[i]] for i in range(4))
        M,t=aff[g]; N,u=aff[h]; K,v=aff[gh]
        assert M*N==K and M*u+t==v

# Type restrictions of all flags agree precisely on their geometric face data.
def geom(f,A):
    return tuple((j,frozenset(f[:j+1])) for j in sorted(A))
for A in types:
    for c in quotients[A]:
        assert len({geom(f,A) for f in c})==1
    for B in types:
        if A <= B:
            for f in flags:
                restricted=tuple(item for item in geom(f,B) if item[0] in A)
                assert restricted==geom(f,A)

chapter=root/'chapters/016_flag_geometries.tex'
report={
    'status':'PASS',
    'flags':len(flags),
    'partial_type_counts':counts,
    'compatible_overlap_pairs':len(compatible),
    'successive_lower_flag_counts':[len(F[i]) for i in range(3)],
    'lower_residue_sizes':residue_sizes,
    'residual_orbit_bijections_checked':checked_q_orbits,
    'parallel_edge_order_complex':{'vertices':4,'edges':4,'all_degrees':2},
    'ordered_boundary_faces':len(boundary),
    'affine_integer_maps':len(aff),
    'affine_compositions':len(aff)**2,
    'all_determinants':'permutation sign, hence units over every ring',
    'all_partial_flag_naturality_squares':'PASS',
    'chapter_sha256':hashlib.sha256(chapter.read_bytes()).hexdigest(),
}
(root/'checks/016_typed_flags.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
