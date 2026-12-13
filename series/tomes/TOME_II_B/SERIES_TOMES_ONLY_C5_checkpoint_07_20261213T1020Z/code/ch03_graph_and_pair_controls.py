"""Exact cohomology controls from finite Frobenius algebras and partitions.

No inherited computation is imported. Direct Koszul tensor multiplication is
compared with a graph formula and with hook-length invariant dimensions.
"""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import factorial
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sympy as sp

R = Path(__file__).resolve().parents[1]


class PairAlgebra:
    def __init__(self, mode, size):
        self.mode, self.size = mode, size
        self.middle = 2 * size if mode == 'curve' else size
        self.top = self.middle + 1
        self.dim = self.top + 1
        self.parity = [0] + [mode == 'curve'] * self.middle + [0]
        self.chi = 2 + (-self.middle if mode == 'curve' else self.middle)
        self.beta = self.chi - 2
        self.gram = sp.zeros(self.dim)
        for a in range(self.dim):
            for b in range(self.dim):
                z = self.local(a, b)
                self.gram[a, b] = z.get(self.top, 0)
        self.inverse = self.gram.inv()

    def local(self, a, b):
        if a == 0:
            return {b: 1}
        if b == 0:
            return {a: 1}
        if a == self.top or b == self.top:
            return {}
        if self.mode == 'surface':
            return {self.top: 1} if a == b else {}
        # Symplectic basis u_1,v_1,...,u_g,v_g.
        if (a - 1) // 2 == (b - 1) // 2 and a != b:
            return {self.top: 1 if a % 2 else -1}
        return {}

    def multiply(self, x, y, signed=True):
        out = defaultdict(Fraction)
        for a, ca in x.items():
            for b, cb in y.items():
                sign = 1
                if signed:
                    sign = (-1) ** sum(self.parity[a[i]] * self.parity[b[j]]
                                       for i in range(len(a)) for j in range(i))
                terms = [self.local(aa, bb) for aa, bb in zip(a, b)]
                if any(not t for t in terms):
                    continue
                for choices in product(*(list(t.items()) for t in terms)):
                    coefficient = ca * cb * sign
                    for _, c in choices:
                        coefficient *= c
                    out[tuple(i for i, _ in choices)] += coefficient
        return {k: v for k, v in out.items() if v}

    def one(self, k):
        return {(0,) * k: Fraction(1)}

    def point(self, k, i):
        a = [0] * k
        a[i - 1] = self.top
        return {tuple(a): Fraction(1)}

    def diagonal(self, k, i, j):
        assert i < j
        out = {}
        for a in range(self.dim):
            for b in range(self.dim):
                c = self.inverse[a, b]
                if c:
                    v = [0] * k
                    v[i - 1], v[j - 1] = a, b
                    out[tuple(v)] = Fraction(c)
        return out

    def reduced(self, k, i, j):
        out = defaultdict(Fraction, self.diagonal(k, i, j))
        for z in [self.point(k, i), self.point(k, j)]:
            for a, c in z.items():
                out[a] -= c
        return {a: c for a, c in out.items() if c}


@lru_cache(None)
def partitions(n):
    if n == 0:
        return ((),)
    ans = []
    for p in partitions(n - 1):
        ans.append(p + ((n - 1,),))
        for i in range(len(p)):
            ans.append(p[:i] + (p[i] + (n - 1,),) + p[i + 1:])
    return tuple(ans)


def edges(p, alternate=False):
    out = []
    for b in p:
        if 0 in b:
            out.extend((0, i) for i in b if i)
        elif alternate:
            out.extend(zip(b, b[1:]))
        else:
            out.extend((b[0], i) for i in b[1:])
    return out


def evaluate(a, k, es, signed=True):
    out = a.one(k)
    for i, j in es:
        z = a.point(k, j) if i == 0 else a.diagonal(k, i, j)
        out = a.multiply(out, z, signed)
    return out


def graph_formula(a, k, es):
    parent = list(range(k + 1))
    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i
    for i, j in es:
        parent[root(i)] = root(j)
    components = defaultdict(list)
    for i in range(k + 1):
        components[root(i)].append(i)
    out = a.one(k)
    for vertices in components.values():
        es_c = [(i, j) for i, j in es if i in vertices]
        loops = len(es_c) - len(vertices) + 1
        if 0 in vertices:
            if loops:
                return {}
            zs = [a.point(k, i) for i in vertices if i]
        elif loops == 0:
            zs = [a.diagonal(k, vertices[0], i) for i in vertices[1:]]
        elif loops == 1:
            out = {v: c * a.chi for v, c in out.items() if c * a.chi}
            zs = [a.point(k, i) for i in vertices]
        else:
            return {}
        for z in zs:
            out = a.multiply(out, z)
    return out


def integer_partitions(n, maximum=None):
    if n == 0:
        yield ()
    else:
        for i in range(min(n, maximum or n), 0, -1):
            for tail in integer_partitions(n - i, i):
                yield (i,) + tail


def tableaux(shape):
    hooks = 1
    for i, width in enumerate(shape):
        for j in range(width):
            hooks *= width - j + sum(w > j for w in shape[i + 1:])
    return factorial(sum(shape)) // hooks


def pair_rank(mode, size, m):
    if m == 0:
        return 1
    return sum(tableaux(tuple(2 * x for x in lam))
               for lam in integer_partitions(m)
               if (len(lam) <= size if mode == 'surface' else lam[0] <= size))


def dimension_formula(mode, size, k, d):
    ans = 0
    for m in range(k // 2 + 1):
        a = d - m
        if a >= 0 and a + 2 * m <= k:
            ans += (factorial(k) // (factorial(a) * factorial(2 * m) *
                                    factorial(k - a - 2 * m))) * pair_rank(mode, size, m)
    return ans


def exact_rank(vectors):
    # Sparse rational elimination, independent of the hook calculation.
    pivots = {}
    for v in vectors:
        v = dict(v)
        while v:
            p = min(v)
            if p not in pivots:
                c = v[p]
                pivots[p] = {i: x / c for i, x in v.items()}
                break
            c = v[p]
            for i, x in pivots[p].items():
                v[i] = v.get(i, 0) - c * x
                if not v[i]:
                    del v[i]
    return len(pivots)


def main():
    positive = []
    negative = []
    tables = []
    models = [('curve', 0), ('curve', 1), ('curve', 2),
              ('surface', 0), ('surface', 1), ('surface', 2), ('surface', 3)]
    graph_count = 0
    for mode, size in models:
        alg = PairAlgebra(mode, size)
        for k in range(1, 5):
            ps = partitions(k + 1)
            vals = {p: evaluate(alg, k, edges(p)) for p in ps}
            assert all(vals[p] == evaluate(alg, k, edges(p, True)) for p in ps)
            for i, p in enumerate(ps):
                for q in ps[i:]:
                    assert alg.multiply(vals[p], vals[q]) == graph_formula(alg, k, edges(p) + edges(q))
                    graph_count += 1
            for d in range(k + 1):
                cols = [vals[p] for p in ps if k - len(p) + 1 == d]
                rank = exact_rank(cols)
                predicted = dimension_formula(mode, size, k, d)
                assert rank == predicted, (mode, size, k, d, rank, predicted)
                tables.append({'mode': mode, 'size': size, 'k': k, 'd': d,
                               'direct_rank': rank, 'hook_rank': predicted})
        positive.append({'model': [mode, size], 'graph_and_dimension_checks': True})
    a = PairAlgebra('curve', 1)
    delta = a.diagonal(2, 1, 2)
    target = graph_formula(a, 2, [(1, 2), (1, 2)])
    negative.append({'control': 'Omitting Koszul signs breaks elliptic diagonal self-intersection',
                     'rejected': a.multiply(delta, delta, signed=False) != target})
    q12, q13, q23 = [a.reduced(3, *ij) for ij in [(1, 2), (1, 3), (2, 3)]]
    negative.append({'control': 'Replacing beta=-2g by +2g gives the wrong elliptic reduced-diagonal square',
                     'rejected': a.multiply(q12, q12) != {v: 2 * c for v, c in a.multiply(a.point(3, 1), a.point(3, 2)).items()}})
    # Genus one: the three matching tensors have their unsigned sum zero.
    terms = [a.multiply(a.reduced(4, i, j), a.reduced(4, l, m))
             for i, j, l, m in [(1, 2, 3, 4), (1, 3, 2, 4), (1, 4, 2, 3)]]
    total = defaultdict(Fraction)
    signed_total = defaultdict(Fraction)
    for i, term in enumerate(terms):
        for v, c in term.items():
            total[v] += c
            signed_total[v] += c * (-1 if i == 1 else 1)
    assert not any(total.values())
    positive.append({'control': 'Genus-one all-positive matching relation', 'passed': True})
    negative.append({'control': 'Adding an ordinary alternating matching sign double-counts the odd sign',
                     'rejected': any(signed_total.values())})
    assert all(x['rejected'] for x in negative)
    out = {'at_utc': datetime.now(timezone.utc).isoformat(),
           'actor': 'TOME_II_B/root; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed',
           'program_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           'graph_product_comparisons': graph_count, 'dimension_comparisons': len(tables),
           'positive': positive, 'negative': negative, 'tables': tables,
           'limits': 'Exact finite Frobenius-algebra computations; not computational proofs of arbitrary Chow identities or invariant-theory theorems. Surface beta=0 is a formal algebra control, not a projective surface example.'}
    (R / 'records/CH03_GRAPH_PAIR_EXACT_CONTROLS.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps({k: v for k, v in out.items() if k != 'tables'}, indent=2))


if __name__ == '__main__':
    main()
