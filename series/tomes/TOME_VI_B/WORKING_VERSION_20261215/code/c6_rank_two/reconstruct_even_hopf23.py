"""Reconstruct an integral projective resolution of the specified 23-element monoid.

No old differential matrix or homology certificate is read.  Every module and
map is built from the multiplication table and the named projective summands.
"""
from pathlib import Path
from itertools import product
from functools import reduce
import json
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

ROOT = Path(__file__).parent
DATA = json.loads((ROOT / 'even_hopf23_definition.json').read_text())
TABLE = DATA['multiplication_table']
N = len(TABLE)
LEFT = []
for m in range(N):
    a = sp.zeros(N, N)
    for j in range(N):
        a[TABLE[m][j], j] += 1
    LEFT.append(a)


def poly(*items):
    out = sp.zeros(N, 1)
    for coefficient, index in items:
        out[index] += coefficient
    return out


def action(actions, p):
    ans = sp.zeros(actions[0].rows, actions[0].cols)
    for m, coefficient in enumerate(p):
        if coefficient:
            ans += coefficient * actions[m]
    return ans


def integral(a):
    assert all(x.q == 1 for x in a), 'nonintegral matrix'
    return a


def kernel(a):
    dm = DomainMatrix.from_Matrix(a).convert_to(sp.ZZ)
    d, u, v = smith_normal_decomp(dm)
    d, u, v = d.to_Matrix(), u.to_Matrix(), v.to_Matrix()
    assert u*a*v == d
    assert abs(u.det()) == abs(v.det()) == 1
    rank = sum(d[i, i] != 0 for i in range(min(d.shape)))
    assert all(d[i, i] != 0 for i in range(rank))
    k = v[:, rank:]
    assert a*k == sp.zeros(a.rows, k.cols)
    return hermite_normal_form(k)


class Projective:
    def __init__(self, name, epsilon):
        self.name = name
        self.epsilon = epsilon
        assert action(LEFT, epsilon) * epsilon == epsilon
        image = sp.Matrix.hstack(*(a*epsilon for a in LEFT))
        self.basis = hermite_normal_form(image)
        self.rank = self.basis.cols
        pivot_rows = self.basis.T.rref()[1]
        self.pivot_rows = list(pivot_rows)
        self.left_inverse = self.basis[self.pivot_rows, :].inv()
        self.actions = [self.coords(a*self.basis) for a in LEFT]
        self.generator = self.coords(epsilon)

    def coords(self, x):
        y = integral(self.left_inverse * x[self.pivot_rows, :])
        assert self.basis*y == x
        return y


P = Projective('P', poly((1, 1)))
E = Projective('E', poly((1, 14), (-1, 1)))
F = Projective('F', poly((1, 0), (-1, 14)))
G = Projective('G', poly((1, 15), (-1, 3)))
PROJECTIVES = {p.name: p for p in (P, E, F, G)}


class Module:
    def __init__(self, types):
        self.types = types
        self.parts = [PROJECTIVES[t] for t in types]
        self.rank = sum(p.rank for p in self.parts)
        self.offsets = []
        offset = 0
        for p in self.parts:
            self.offsets.append(offset)
            offset += p.rank
        self.actions = [sp.diag(*(p.actions[m] for p in self.parts))
                        for m in range(N)]


def projective_map(p, module, x):
    orbit = sp.Matrix.hstack(*(a*x for a in module.actions))
    return orbit*p.basis


def build_cover(module, differential, types):
    target_kernel = kernel(differential)
    desired_rank = target_kernel.cols
    candidates = []
    for typ in types:
        p = PROJECTIVES[typ]
        fixed = hermite_normal_form(action(module.actions, p.epsilon)*target_kernel)
        assert action(module.actions, p.epsilon)*fixed == fixed
        vectors = [fixed[:, j] for j in range(fixed.cols)]
        # A basis image often supplies a projective generator.  Pairwise sums
        # are included only if the basis-vector search does not cover the kernel.
        candidates.append([(v, projective_map(p, module, v)) for v in vectors])
    counts = [len(c) for c in candidates]
    print('cover', types, 'kernel_rank', desired_rank, 'candidate_counts', counts, flush=True)
    for widen in (False, True):
        if widen:
            expanded = []
            for cs in candidates:
                originals = list(cs)
                extra = []
                for i in range(len(originals)):
                    for j in range(i+1, len(originals)):
                        for sign in (-1, 1):
                            v = originals[i][0] + sign*originals[j][0]
                            mat = originals[i][1] + sign*originals[j][1]
                            extra.append((v, mat))
                expanded.append(originals + extra)
            candidates = expanded
        tried = 0
        for selected in product(*candidates):
            tried += 1
            matrix = sp.Matrix.hstack(*(item[1] for item in selected))
            if hermite_normal_form(matrix) != target_kernel:
                continue
            assert differential*matrix == sp.zeros(differential.rows, matrix.cols)
            domain = Module(types)
            for m in range(N):
                assert module.actions[m]*matrix == matrix*domain.actions[m]
            print('selected',types,'after',tried,'choices','widen',widen,flush=True)
            return domain, matrix, [item[0] for item in selected]
        print('no cover at widening', widen, 'tried',tried,flush=True)
    raise RuntimeError(('No integral cover found', types))


def dump_matrix(a):
    return [[int(a[i,j]) for j in range(a.cols)] for i in range(a.rows)]


def main():
    print('projective_ranks',{t:p.rank for t,p in PROJECTIVES.items()},flush=True)
    modules = [Module(['P'])]
    d0 = sp.ones(1, N)*P.basis
    differentials = [d0]
    generator_images = [[]]
    schedule = [['E'], ['P','F','E'], ['G','G','E'], ['P','E'], ['E'], ['E'], ['E']]
    for n, types in enumerate(schedule, 1):
        mod, d, gens = build_cover(modules[-1], differentials[-1], types)
        modules.append(mod)
        differentials.append(d)
        generator_images.append(gens)
        print('degree',n,'shape',d.shape,'image_rank',hermite_normal_form(d).cols,flush=True)
    # Degrees six and seven are endomorphisms of the same E lattice.
    d6, d7 = differentials[6], differentials[7]
    periodic = d7*d6 == sp.zeros(E.rank) and hermite_normal_form(d6) == kernel(d7)
    print('period_two_from_degree_six',periodic,flush=True)
    # Unit minors and the permutation below are the finite arithmetic witnesses
    # printed in the chapter, in the same one-based integral bases.
    minors = []
    for n, d in enumerate(differentials):
        columns = list(d.rref()[1])
        rows = list(d[:, columns].T.rref()[1])
        determinant = int(d[rows, columns].det())
        assert abs(determinant) == 1
        minors.append({'degree': n, 'rows': [r+1 for r in rows],
                       'columns': [c+1 for c in columns],
                       'determinant': determinant})
    z = poly((1,21),(-1,9))
    right_z = sp.Matrix.hstack(*(action(LEFT,E.basis[:,j])*z
                                for j in range(E.rank)))
    S = E.coords(right_z)
    transpositions = [(1,2),(3,4),(5,6),(7,9),(8,11),(10,12)]
    expected_S = sp.zeros(E.rank)
    for a,b in transpositions:
        expected_S[a-1,b-1] = expected_S[b-1,a-1] = 1
    assert S == expected_S and d6 == sp.eye(E.rank)+S and d7 == S-sp.eye(E.rank)
    record = {
        'projectives': {t: {'epsilon':list(map(int,p.epsilon)), 'basis':dump_matrix(p.basis),
                             'generator_coordinates':list(map(int,p.generator))}
                        for t,p in PROJECTIVES.items()},
        'modules': [m.types for m in modules],
        'differentials': [dump_matrix(d) for d in differentials],
        'generator_images': [[list(map(int,v)) for v in gs] for gs in generator_images],
        'period_two_from_degree_six': bool(periodic),
        'all_recorded_maps_integral_and_equivariant': True,
        'each_recorded_image_equals_previous_integer_kernel': True,
        'integer_kernels_verified_by_unimodular_smith_decompositions': True,
        'unit_minor_witnesses_one_based': minors,
        'tail_basis_transpositions_one_based': transpositions,
    }
    (ROOT/'even_hopf23_resolution.json').write_text(json.dumps(record,indent=2)+'\n')
    if not periodic:
        raise RuntimeError('No verified periodic tail yet')


if __name__ == '__main__':
    main()
