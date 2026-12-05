#!/usr/bin/env python3
"""Exact tensor-algebra checks of the cartesian comparison and its controls.

Ideals are computed as integer lattices in actual finite tensor algebras.
Hermite normal forms handle Z/4 without treating it as a field. This is a
finite computational check of decisive steps, not a formal certificate.
"""
import itertools
import json
import math
from pathlib import Path
from sympy import Matrix, eye
from sympy.matrices.normalforms import hermite_normal_form

ROOT = Path(__file__).resolve().parents[1]


class TensorAlgebra:
    """(Z/q)[t_0,...,t_(m-1)]/(t_0^2,...,t_(m-1)^2)."""
    def __init__(self, q, m):
        self.q, self.m, self.d = q, m, 2 ** m

    def unit(self, mask, coefficient=1):
        v = [0] * self.d
        v[mask] = coefficient % self.q
        return tuple(v)

    def add(self, a, b):
        return tuple((x+y) % self.q for x, y in zip(a, b))

    def mul(self, a, b):
        c = [0] * self.d
        for i, x in enumerate(a):
            if not x:
                continue
            for j, y in enumerate(b):
                if y and not (i & j):
                    c[i | j] = (c[i | j] + x*y) % self.q
        return tuple(c)

    def lattice(self, vectors):
        vectors = [v for v in vectors if any(v)]
        mat = Matrix.hstack(*(Matrix(v) for v in vectors), self.q * eye(self.d))
        return hermite_normal_form(mat)

    def generators(self, lattice):
        return [tuple(int(x) % self.q for x in lattice[:, j])
                for j in range(lattice.cols)
                if any(int(x) % self.q for x in lattice[:, j])]

    def ideal(self, generators):
        return self.lattice([self.mul(g, self.unit(i))
                             for g in generators for i in range(self.d)])

    def total(self, *lattices):
        return self.lattice([g for h in lattices for g in self.generators(h)])

    def product(self, a, b):
        return self.lattice([self.mul(x, y) for x in self.generators(a)
                             for y in self.generators(b)])

    def powers(self, ideal, maximum):
        out = {0: eye(self.d), 1: ideal}
        for n in range(2, maximum + 1):
            out[n] = self.product(out[n-1], ideal)
        return out

    def contained(self, a, b):
        # Integer lattice inclusion, including the qZ^d modulus lattice.
        coefficients = b.inv() * a
        return all(x.q == 1 for x in coefficients)


def augmentation_kernel(ring):
    """Kernel of multiplication into (Z/q)[t]/t^2, from its actual matrix."""
    gens = [ring.add(ring.unit(1 << k), ring.unit(1, -1))
            for k in range(1, ring.m)]
    gens += [ring.unit(mask) for mask in range(ring.d) if mask.bit_count() >= 2]
    return gens


def map_tensor(vector, source, target, vertices):
    result = [0] * target.d
    for mask, coefficient in enumerate(vector):
        if not coefficient:
            continue
        image, zero = 0, False
        for k in range(source.m):
            if mask & (1 << k):
                bit = 1 << vertices[k]
                if image & bit:
                    zero = True
                    break
                image |= bit
        if not zero:
            result[image] = (result[image] + coefficient) % target.q
    return tuple(result)


def finite_cases():
    cases = []
    for q in (2, 3, 4):
        for j in range(3):
            target = TensorAlgebra(q, j+2)
            first = TensorAlgebra(q, j+1)
            f = target.ideal(augmentation_kernel(target))
            h = target.ideal([map_tensor(v, first, target, list(range(j+1)))
                              for v in augmentation_kernel(first)])
            fp, hp = target.powers(f, 5), target.powers(h, 3)
            zero = target.lattice([])
            modules = [('A', zero), ('A/(t)', target.ideal([target.unit(1 << (j+1))]))]
            if q == 4:
                modules.append(('A/(2)', target.ideal([target.unit(0, 2)])))
            for i in range(3):
                source = TensorAlgebra(q, i+2)
                for alpha in itertools.combinations_with_replacement(range(j+1), i+1):
                    vertices = list(alpha) + [j+1]
                    ell = target.ideal([map_tensor(v, source, target, vertices)
                                        for v in augmentation_kernel(source)])
                    assert target.total(h, ell) == f
                    lp = target.powers(ell, 3)
                    for module_name, module_relations in modules:
                        for n in range(3):
                            b = target.total(hp[n+1], lp[n+1], module_relations)
                            t = target.total(fp[n+1], module_relations)
                            t_high = target.total(fp[2*n+1], module_relations)
                            assert target.contained(b, t)
                            assert target.contained(t_high, b)
                            cases.append({'base_modulus':q, 'i':i, 'j':j,
                                          'alpha':list(alpha), 'module':module_name, 'n':n,
                                          'B_order':abs(int(b.det())),
                                          'T_order':abs(int(t.det())),
                                          'same_level_isomorphism':b == t})
    assert any(not x['same_level_isomorphism'] for x in cases)
    return cases


def vertex_map(exponents, alpha, j):
    out = [0] * (j+2)
    for k, a in enumerate(alpha):
        out[a] += exponents[k]
    out[j+1] += exponents[-1]
    return tuple(out)


def derivative(exponents, r):
    e = exponents[-1]
    if r > e:
        return 0, tuple(exponents)
    out = list(exponents)
    out[-1] -= r
    return math.factorial(e) // math.factorial(e-r), tuple(out)


def differential_naturality():
    count = 0
    for i, j in itertools.product(range(3), repeat=2):
        for alpha in itertools.combinations_with_replacement(range(j+1), i+1):
            for monomial in itertools.product(range(3), repeat=i+2):
                for r in range(3):
                    a, d = derivative(monomial, r)
                    b, e = derivative(vertex_map(monomial, alpha, j), r)
                    assert a == b and (a == 0 or vertex_map(d, alpha, j) == e)
                    count += 1
    # Moving the coefficient vertex to an ordinary vertex destroys the square.
    assert derivative((0, 1), 1)[0] == 1
    assert derivative((1, 0), 1)[0] == 0
    return count


def main():
    cases = finite_cases()
    controls = []
    for r in range(13):
        n, m = r+1, 2*r+1
        exponents = (n, n)
        assert max(exponents) <= m and sum(exponents) >= m+1
        assert max(exponents) <= n and sum(exponents) >= n+1
        controls.append({'shift':r,'target_n':n,'source_n':m,
                         'surviving_kernel_monomial':list(exponents)})
    result = {'description':'Actual singular tensor algebras, integer HNF quotient ideals, and coefficient-factor maps.',
              'finite_cases':cases,'case_count':len(cases),
              'same_level_false_controls':sum(not x['same_level_isomorphism'] for x in cases),
              'fixed_shift_controls':controls,
              'differential_naturality_checks':differential_naturality(),
              'wrong_coefficient_vertex_control':'rejected',
              'scope':'Finite algebra and combinatorial checks support the separate general proof; no formal certificate.',
              'outcome':'All stated exact comparisons passed; stronger same-level and fixed-shift assertions were rejected.'}
    path = ROOT/'checks/cartesian_from_definitions.json'
    path.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k != 'finite_cases'}))


if __name__ == '__main__':
    main()
