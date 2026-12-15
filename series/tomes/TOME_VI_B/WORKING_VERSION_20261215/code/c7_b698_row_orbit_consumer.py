#!/usr/bin/env python3
"""Read-only consumer of the literal C2 row-orbit data; imports no producer."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

BASE = Path(__file__).resolve().parent / 'c7_b698_row_orbit_control'
d = json.loads((BASE / 'literal_data.json').read_text())
r = json.loads((BASE / 'report.json').read_text())
arrows = {a['name']: a for a in d['arrows']}
names = {tuple(a[k] for k in ('source', 'target', 'minimal', 'row', 'group', 'column')): n
         for n, a in arrows.items()}


def comp(b, a):
    x, y = arrows[a], arrows[b]
    assert x['target'] == y['source']
    if not y['minimal']:
        return a
    if not x['minimal']:
        return b
    return names[x['source'], y['target'], True, y['row'],
                 (y['group'] + x['group']) % 2, x['column']]


def mat(v):
    return [[Q(x) for x in row] for row in v]


def mm(a, b):
    assert len(a[0]) == len(b)
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def action_matrix(basis1, basis2, f):
    return [[Q(f(u) == v) for u in basis1] for v in basis2]


assert len(arrows) == 20
assert sum(a['minimal'] for a in arrows.values()) == 18
p, gamma = 'K00[0,0,0]', 'K00[0,1,0]'
pairs = [(b, a) for a, b in product(arrows, repeat=2)
         if arrows[a]['target'] == arrows[b]['source']]
assert len(pairs) == 182
stored = {(v['then'], v['first']): v['result'] for v in d['composition']}
assert stored == {(b, a): comp(b, a) for b, a in pairs}
triples = 0
for a, b, c in product(arrows, repeat=3):
    if arrows[a]['target'] != arrows[b]['source'] or arrows[b]['target'] != arrows[c]['source']:
        continue
    assert comp(c, comp(b, a)) == comp(comp(c, b), a)
    triples += 1
assert triples == 1640

av, quot, ret, proj = [{x: mat(v) for x, v in d[key].items()}
                       for key in ('averaging', 'orbit_projection',
                                   'representable_retraction', 'representable_projector')]
for x in ('0', '1'):
    cp, rep, rows = d['Cp_bases'][x], d['representable_bases'][x], d['row_bases'][x]
    assert av[x] == [[Q(arrows[u]['row'] == i, 2) for i in rows] for u in cp]
    assert quot[x] == [[Q(arrows[u]['row'] == i) for u in cp] for i in rows]
    assert ret[x] == [[Q(arrows[comp(u, p)]['row'] == i) for u in rep] for i in rows]
    expected = [[(Q(comp(u, p) == v) + Q(comp(u, gamma) == v))/2 for u in rep] for v in rep]
    assert proj[x] == expected
    inclusion = action_matrix(cp, rep, lambda u: u)
    assert mm(mm(inclusion, av[x]), ret[x]) == proj[x]
    assert mm(proj[x], proj[x]) == proj[x]
    identity = [[Q(i == j) for j in rows] for i in rows]
    assert mm(quot[x], av[x]) == identity

naturality = 0
for item in d['actions']:
    name = item['arrow']
    a = arrows[name]
    x, y = str(a['source']), str(a['target'])
    cp, row, rep = [mat(item[k]) for k in ('Cp', 'rows', 'representable')]
    assert cp == action_matrix(d['Cp_bases'][x], d['Cp_bases'][y], lambda u: comp(name, u))
    assert rep == action_matrix(d['representable_bases'][x], d['representable_bases'][y], lambda u: comp(name, u))
    assert row == action_matrix(d['row_bases'][x], d['row_bases'][y],
                                lambda i: a['row'] if a['minimal'] else i)
    assert mm(cp, av[x]) == mm(av[y], row)
    assert mm(quot[y], cp) == mm(row, quot[x])
    assert mm(ret[y], rep) == mm(row, ret[x])
    assert mm(rep, proj[x]) == mm(proj[y], rep)
    naturality += 4

local_inverse = local_equivariance = 0
for item in d['local_column_bijections']:
    b, z, ex = item['b'], item['z'], item['ex']
    assert comp(b, z) == p and comp(z, b) == ex
    phi, psi = item['phi'], item['psi']
    assert phi == {u: comp(u, b) for u in d['Cp_bases'][str(item['y'])]}
    target = {v for v, a in arrows.items() if a['source'] == item['x']
              and a['target'] == item['y'] and comp(v, ex) == v}
    assert set(phi.values()) == target
    assert psi == {v: comp(v, z) for v in target}
    for u, v in phi.items():
        assert psi[v] == u
        local_inverse += 1
        for g in (p, gamma):
            theta = comp(z, comp(g, b))
            assert phi[comp(u, g)] == comp(phi[u], theta)
            local_equivariance += 1
    for v, u in psi.items():
        assert phi[u] == v
        local_inverse += 1

assert local_inverse == 24 and local_equivariance == 24
assert comp(p, gamma) == gamma and comp(gamma, gamma) == p
assert r['negative_controls']['representative_difference'] == {p: '1', gamma: '-1'}
assert r['negative_controls']['canonical_section_witness']['residual'] == {p: '-1', gamma: '1'}
assert r['negative_controls']['unnormalized_sum_orbit_projection'] == {'0': '2'}
print(json.dumps(dict(success=True, producer_imported=False, producer_files_modified=False,
                     composable_pairs=len(pairs), associativity_equations=triples,
                     naturality_matrix_equations=naturality,
                     local_inverse_equations=local_inverse,
                     local_equivariance_equations=local_equivariance,
                     negative_controls_checked=3), indent=2))
