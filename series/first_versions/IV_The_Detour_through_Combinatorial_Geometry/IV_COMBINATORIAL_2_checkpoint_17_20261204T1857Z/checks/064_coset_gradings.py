"""Exact finite checks for the coset-label chapter.

No source checker is imported. Cayley tables, subgroups, convolution
coefficients, superlevel sets, alignments and reflections are constructed
from element operations. Finite checks support, rather than replace, the
general proof in the chapter.
"""
from __future__ import annotations

from collections import defaultdict
from functools import lru_cache
from itertools import permutations
from math import lcm
from pathlib import Path
import hashlib
import json


class Group:
    def __init__(self, name, elements, operation, identity):
        self.name = name
        self.elements = tuple(elements)
        self.n = len(self.elements)
        self.index = {x: i for i, x in enumerate(self.elements)}
        self.e = self.index[identity]
        self.mul = tuple(tuple(self.index[operation(x, y)] for y in self.elements)
                         for x in self.elements)
        self.inv = tuple(next(j for j in range(self.n)
                              if self.mul[i][j] == self.e == self.mul[j][i])
                         for i in range(self.n))
        self.full = (1 << self.n) - 1

    def power(self, x, n):
        if n < 0:
            return self.power(self.inv[x], -n)
        y = self.e
        while n:
            if n & 1:
                y = self.mul[y][x]
            x = self.mul[x][x]
            n >>= 1
        return y

    @lru_cache(None)
    def members(self, mask):
        return tuple(i for i in range(self.n) if mask >> i & 1)

    def mask(self, members):
        return sum(1 << x for x in set(members))

    @lru_cache(None)
    def left(self, g, mask):
        return self.mask(self.mul[g][x] for x in self.members(mask))

    @lru_cache(None)
    def inverse_set(self, mask):
        return self.mask(self.inv[x] for x in self.members(mask))

    @lru_cache(None)
    def conv(self, amask, bmask):
        values = [0] * self.n
        for a in self.members(amask):
            for b in self.members(bmask):
                values[self.mul[a][b]] += 1
        return tuple(values)

    def func_conv(self, f, g):
        values = [0] * self.n
        for a, fa in enumerate(f):
            if fa:
                for b, gb in enumerate(g):
                    if gb:
                        values[self.mul[a][b]] += fa * gb
        return tuple(values)

    def indicator(self, mask):
        return tuple((mask >> i) & 1 for i in range(self.n))

    def generated(self, seeds):
        subgroup = {self.e}
        generators = set(seeds)
        generators |= {self.inv[x] for x in generators}
        queue = [self.e]
        while queue:
            x = queue.pop()
            for y in generators:
                z = self.mul[x][y]
                if z not in subgroup:
                    subgroup.add(z)
                    queue.append(z)
        return self.mask(subgroup)

    def all_subgroups(self):
        seen = {1 << self.e}
        queue = list(seen)
        while queue:
            h = queue.pop()
            for x in range(self.n):
                if not h >> x & 1:
                    k = self.generated((*self.members(h), x))
                    if k not in seen:
                        seen.add(k)
                        queue.append(k)
        return sorted(seen, key=lambda x: (x.bit_count(), x))

    def normalizer(self, k):
        return tuple(v for v in range(self.n)
                     if self.mask(self.mul[self.mul[v][x]][self.inv[v]]
                                  for x in self.members(k)) == k)

    def levels(self, values):
        return {self.mask(i for i, x in enumerate(values) if x >= level)
                for level in set(values) if level > 0}


def cyclic(n):
    return Group(f'C{n}', range(n), lambda a, b: (a + b) % n, 0)


def symmetric(n, alternating=False):
    identity = tuple(range(n))
    elems = list(permutations(range(n)))
    if alternating:
        elems = [p for p in elems
                 if sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n)) % 2 == 0]
    return Group(('A' if alternating else 'S') + str(n), elems,
                 lambda a, b: tuple(a[b[i]] for i in range(n)), identity)


def nested(masks):
    masks = tuple(masks)
    return all(a & b in (a, b) for a in masks for b in masks)


def coset_families(g, k, v, r):
    c = lambda n: g.left(g.power(v, n), k)
    if r % 2 == 0:
        return tuple(frozenset((c(j) if j % 2 == 0 else g.full ^ c(j), g.full))
                     for j in range(r))
    return tuple(frozenset((c((r + 1) * j),
                            g.full ^ c((r + 1) * j + r), g.full))
                 for j in range(r))


records = []


def passed(name, details):
    records.append(dict(name=name, status='PASS', details=details))


groups = [cyclic(n) for n in range(2, 13)]
groups += [Group('C2xC2', range(4), lambda a, b: a ^ b, 0),
           Group('D8', [(a, b) for b in range(2) for a in range(4)],
                 lambda x, y: ((x[0] + (-1) ** x[1] * y[0]) % 4,
                               (x[1] + y[1]) % 2), (0, 0)),
           symmetric(3), symmetric(4, True), symmetric(4),
           Group('C7_semidirect_C3', [(a, b) for b in range(3) for a in range(7)],
                 lambda x, y: ((x[0] + pow(2, x[1], 7) * y[0]) % 7,
                               (x[1] + y[1]) % 3), (0, 0))]

totals = defaultdict(int)
summaries = []
for g in groups:
    subgroups = g.all_subgroups()
    if g.name == 'S4':
        assert len(subgroups) == 30
    if g.name == 'A4':
        assert len(subgroups) == 10
    if g.name == 'S3':
        assert len(subgroups) == 6
    local = defaultdict(int)
    for k in subgroups:
        if k == g.full:
            continue
        s = k.bit_count()
        normalizer = g.normalizer(k)
        for v in normalizer:
            c = lambda n: g.left(g.power(v, n), k)
            qorder = next(n for n in range(1, g.n + 1) if c(n) == k)
            fmask = g.full ^ c(1)
            f = g.indicator(fmask)
            powers = f
            for n in range(1, 25):
                an_num = (g.n - s) ** n - (-s) ** n
                assert an_num % g.n == 0
                an = an_num // g.n
                expected = tuple(an + (-1) ** n * s ** (n - 1) * z
                                 for z in g.indicator(c(n)))
                assert powers == expected
                highest = g.mask(i for i, value in enumerate(powers)
                                 if value == max(powers))
                assert highest == (c(n) if n % 2 == 0 else g.full ^ c(n))
                assert sum(powers) == (g.n - s) ** n
                local['power_vectors'] += 1
                if n < 24:
                    powers = g.func_conv(powers, f)
            for r in range(1, 9):
                local['label_models'] += 1
                parity = (qorder != 0 and
                          (r % qorder == 0 if r % 2 == 0
                           else (2 * r) % qorder == 0 and r % qorder != 0))
                forced = defaultdict(set)
                period = lcm(r, 2 * qorder)
                for n in range(1, period + 1):
                    forced[n % r].add(c(n) if n % 2 == 0 else g.full ^ c(n))
                assert all(nested(chain) for chain in forced.values()) == parity
                local['periodic_level_tests'] += period
                hcoset = c(2)
                reflected_target = []
                lifts = []
                for h in range(g.n):
                    if g.power(h, r) != g.e:
                        continue
                    if g.left(h, g.inverse_set(fmask)) == fmask:
                        reflected_target.append(h)
                    if hcoset >> h & 1:
                        lifts.append(h)
                assert reflected_target == lifts
                local['target_reflection_tests'] += g.n
                if not parity:
                    local['rejected_by_levels'] += 1
                    continue
                local['constructed_gradings'] += 1
                fam = coset_families(g, k, v, r)
                assert fmask in fam[1 % r]
                assert all(1 <= len(x) <= 3 and 0 not in x and g.full in x and nested(x)
                           for x in fam)
                for i in range(r):
                    for j in range(r):
                        for amask in fam[i]:
                            for bmask in fam[j]:
                                assert g.levels(g.conv(amask, bmask)) <= fam[(i + j) % r]
                                local['generator_products'] += 1
                        assert any(nested(fam[i] | frozenset(g.left(t, x) for x in fam[j]))
                                   for t in range(g.n))
                        local['alignment_pairs'] += 1
                for h in lifts:
                    for j in range(r):
                        hj = g.power(h, j)
                        assert all(g.left(hj, g.inverse_set(a)) == a for a in fam[j])
                        local['full_family_reflections'] += len(fam[j])
                local['core_lifts'] += len(lifts)
                if not lifts:
                    local['grading_without_core_lift'] += 1
                if s == 1:
                    assert g.power(v, 2) in lifts
                if g.n == 2 * s:
                    local['index_two_models'] += 1
                if r == 1:
                    local['trivial_label_models'] += 1
                if g.n % 2 == 1 and s == 1:
                    assert r % 2 == 0
    for key, value in local.items():
        totals[key] += value
    summaries.append(dict(group=g.name,order=g.n,subgroups=len(subgroups),counts=dict(local)))
    passed(f'exhaustive_coset_models_{g.name}', summaries[-1])

g = cyclic(9)
k = g.mask((0, 3, 6))
fam = coset_families(g, k, 1, 6)
expected = [g.mask((0, 3, 6)), g.full ^ g.mask((1, 4, 7)), g.mask((2, 5, 8)),
            g.full ^ g.mask((0, 3, 6)), g.mask((1, 4, 7)), g.full ^ g.mask((2, 5, 8))]
assert all(fam[j] == frozenset((expected[j], g.full)) for j in range(6))
assert [(6 * h) % 9 for h in (2, 5, 8)] == [3, 3, 3]
assert g.conv(expected[1],expected[1]) == tuple(6 if x in (2,5,8) else 3 for x in range(9))
passed('C9_C6_full_displayed_table_and_no_lift',dict(families=[list(g.members(x)) for x in expected],lift_values=[3,3,3]))

g = symmetric(4)
k = g.mask((g.e, g.index[(1,0,2,3)]))
v = g.index[(0,1,3,2)]
u = g.index[(0,2,1,3)]
assert g.mask(g.mul[g.mul[u][x]][g.inv[u]] for x in g.members(k)) != k
assert v in g.normalizer(k)
fam = coset_families(g,k,v,1)
q = g.full ^ g.left(v,k)
assert fam == (frozenset((k,q,g.full)),)
assert g.conv(k,k) == tuple(2*z for z in g.indicator(k))
assert g.conv(k,q) == g.conv(q,k) == tuple(2*z for z in g.indicator(q))
assert g.conv(q,q) == tuple(20+2*z for z in g.indicator(k))
assert all(g.inverse_set(x) == x for x in fam[0])
passed('S4_nonnormal_subgroup_trivial_label_core',dict(sizes=sorted(x.bit_count() for x in fam[0]),Q_square_values=sorted(g.conv(q,q),reverse=True)))

g=cyclic(3)
for v in range(3):
    f=g.indicator(g.full^(1<<v)); z=f
    vals={1:z}
    for n in range(2,7):
        z=g.func_conv(z,f); vals[n]=z
    assert vals[3]==(2,3,3) and vals[6]==(22,21,21)
passed('C3_cube_and_sixth_power_for_all_missing_points',dict(missing_points=3,cube=[2,3,3],sixth=[22,21,21]))

fam=coset_families(g,1<<g.e,1,6)
display=[(0,),(0,2),(2,),(1,2),(1,),(0,1)]
assert all(fam[j]==frozenset((g.mask(display[j]),g.full)) for j in range(6))
rho=[2*j%3 for j in range(6)]
assert [j for j in range(6) if rho[j]==0]==[0,3]
assert {x.bit_count() for chain in fam for x in chain}=={1,2,3}
assert all(g.left(rho[j],g.inverse_set(x))==x for j in range(6) for x in fam[j])
assert g.conv(g.mask((0,2)),g.mask((0,2)))==(1,1,2)
passed('C3_complete_core_and_exact_kernel_size_two',dict(rho=rho,kernel=[0,3],cardinalities=[1,2,3],square=[1,1,2]))

odd=[g for g in groups if g.n%2]
assert all(all(g.power(x,2)!=g.e for x in range(g.n) if x!=g.e) for g in odd)
passed('odd_group_involution_exclusion_including_nonabelian_order_21',dict(groups=[g.name for g in odd]))

root=Path(__file__).resolve().parents[1]
main=root/'chapters/064_coset_gradings_and_torsion_lifts.tex'
out=dict(unit='064',date='2026-12-04',status='PASS',
         source_sha256=hashlib.sha256(main.read_bytes()).hexdigest(),
         exact_arithmetic='Python integers; complete direct element counting; no imported source solver',
         records=records,totals=dict(totals),groups=summaries,
         limits='Enumerated models support the written general proof; no finite enumeration claims universality.')
path=Path(__file__).with_suffix('.json')
path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',records=len(records),groups=len(groups),totals=dict(totals),output=str(path)),indent=2))
