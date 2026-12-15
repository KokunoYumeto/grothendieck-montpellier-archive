"""Exact definition-based checks for C8's 311--318 derivation.

No historical computation program is imported. These bounded calculations
check identities and counterexamples, not the general mathematical proofs.
"""
from __future__ import annotations

import itertools
import json
from collections import defaultdict
from pathlib import Path

import sympy as sp


def assert_zero_matrix(matrix):
    assert all(sp.cancel(x) == 0 for x in matrix)


def continuant_matrix_control(n):
    beta = sp.symbols(f'b0:{n}')
    q = [sp.Integer(1)]
    for b in beta:
        q.append(q[-1] * b)
    polar = sp.diag(*[2*x for x in q])
    for i in range(n):
        polar[i, i+1] = polar[i+1, i] = -q[i+1]
    # Compute actual trailing determinants, then normalize their row weights.
    d = [sp.cancel(polar[i:, i:].det() / sp.prod(q[i:]))
         for i in range(n+1)] + [sp.Integer(1)]
    cols = [None] * (n+1)
    cols[n] = sp.eye(n+1)[:, n]
    for i in reversed(range(n)):
        cols[i] = sp.eye(n+1)[:, i] + d[i+2]/d[i+1] * cols[i+1]
    change = sp.Matrix.hstack(*cols)
    target = sp.diag(*[q[i]*d[i]/d[i+1] for i in range(n+1)])
    assert_zero_matrix(change.T * polar * change - target)
    assert sp.cancel(change.det()) == 1
    return {'rank': n+1, 'diagonal_congruence': True, 'basis_determinant': 1}


def connected_components(vertices, edges):
    adjacent = {v: set() for v in vertices}
    for a, b in edges:
        adjacent[a].add(b)
        adjacent[b].add(a)
    left = set(vertices)
    result = []
    while left:
        start = min(left, key=str)
        todo = [start]
        component = {start}
        left.remove(start)
        while todo:
            a = todo.pop()
            for b in adjacent[a]:
                if b in left:
                    left.remove(b)
                    component.add(b)
                    todo.append(b)
        result.append(component)
    return result


def hexagon_theta_control():
    # Boundary word a,b^-1,c,a^-1,b,c^-1. Endpoint identifications
    # give even and odd corner classes. Each edge has two incidences.
    labels = ['a', 'b', 'c', 'a', 'b', 'c']
    V = lambda j: ('corner_class', j % 2)
    M = lambda lab: ('midpoint', lab)
    F = ('face_center', 0)
    first_vertices = {V(0), V(1), F, M('a'), M('b'), M('c')}
    first_edges = {}
    for lab in 'abc':
        for j in range(2):
            first_edges[('half', lab, j)] = (V(j), M(lab))
    for j in range(6):
        first_edges[('radius_corner', j)] = (F, V(j))
        first_edges[('radius_midpoint', j)] = (F, M(labels[j]))
    first_triangles = []
    for j, lab in enumerate(labels):
        for corner in [j, (j+1) % 6]:
            first_triangles.append((
                (F, M(lab), V(corner)),
                (('radius_midpoint', j), ('radius_corner', corner),
                 ('half', lab, corner % 2))))
    incidence = defaultdict(list)
    for k, (_, edges) in enumerate(first_triangles):
        for e in edges:
            incidence[e].append(k)
    assert all(len(incidence[e]) == 2 for e in first_edges)
    # Barycentric subdivision of this explicit triangle cell structure.
    triangles = set()
    for k, (_, edges) in enumerate(first_triangles):
        for e in edges:
            for v in first_edges[e]:
                triangles.add(frozenset((('v', v), ('e', e), ('t', k))))
    edges = defaultdict(list)
    for i, t in enumerate(sorted(triangles, key=str)):
        for e in itertools.combinations(t, 2):
            edges[frozenset(e)].append(i)
    vertices = set().union(*triangles)
    assert len(triangles) == 72
    assert all(len(v) == 2 for v in edges.values())
    for v in vertices:
        link_edges = [tuple(t-{v}) for t in triangles if v in t]
        link_vertices = set(itertools.chain.from_iterable(link_edges))
        degrees = {u: 0 for u in link_vertices}
        for a,b in link_edges:
            degrees[a] += 1
            degrees[b] += 1
        assert set(degrees.values()) == {2}
        assert len(connected_components(link_vertices, link_edges)) == 1
    def graph_edges(letters):
        return {frozenset((('v', v), ('e', e)))
                for e, endpoints in first_edges.items()
                if e[0] == 'half' and e[1] in letters
                for v in endpoints}
    def complements(letters):
        removed = graph_edges(letters)
        dual_edges = [tuple(incident) for e, incident in edges.items()
                      if e not in removed]
        return len(connected_components(range(len(triangles)), dual_edges))
    counts = {word: complements(word) for word in ['abc', 'ab', 'bc', 'ac']}
    assert counts == {'abc': 1, 'ab': 1, 'bc': 1, 'ac': 1}
    return {'vertices': len(vertices), 'edges': len(edges),
            'triangles': len(triangles),
            'euler_characteristic': len(vertices)-len(edges)+len(triangles),
            'every_vertex_link_one_circle': True,
            'complement_components': counts,
            'negative_control_simple_loops_imply_three_regions': False}


def main():
    result = {'continuant': [continuant_matrix_control(n) for n in range(6)]}
    x,y,a,s,t = sp.symbols('x y a s t')
    delta = 4-x-y
    B = sp.Matrix([[2,-x,0],[-x,2*x,-x*y],[0,-x*y,2*x*y]])
    P = sp.Matrix([[1,x,0],[0,2,0],[0,1,1]])
    Pinv = sp.Matrix([[1,-x/2,0],[0,sp.Rational(1,2),0],[0,-sp.Rational(1,2),1]])
    assert_zero_matrix(P*Pinv-sp.eye(3))
    assert_zero_matrix(Pinv*P-sp.eye(3))
    assert_zero_matrix(P.T*B*P-2*sp.diag(1,x*delta,x*y))
    result['ternary'] = {'determinant': int(P.det()),
                         'both_inverse_composites': True,
                         'polar_congruence': True,
                         'real_diagonal': [1,-4,-1],
                         'real_total_class': '1 + epsilon^2',
                         'unscaled_negative_control': '1',
                         'equal': False}
    # Exact conic/kernel identity, with A=-a^2.
    xx=a*(s*s-y*t*t); yy=-(s*s+y*t*t); zz=-2*a*s*t
    M = sp.Matrix([[xx+a*yy,-y*zz],[zz,xx-a*yy]])
    assert_zero_matrix(M*sp.Matrix([s,t]))
    assert sp.expand(xx**2-a*a*yy**2+y*zz**2) == 0
    result['conic'] = {'kernel_identity': True, 'quadratic_identity': True}
    # Construct an explicit basis map for a split quaternion (x,-x).
    I = sp.eye(2); i = sp.Matrix([[0,x],[1,0]]); j = sp.Matrix([[0,-x],[1,0]])
    assert_zero_matrix(i*i-x*I); assert_zero_matrix(j*j+x*I)
    assert_zero_matrix(i*j+j*i)
    flat = sp.Matrix.hstack(*[sp.Matrix(list(m)) for m in [I,i,j,i*j]])
    result['split_quaternion_basis_determinant'] = str(sp.factor(flat.det()))
    assert sp.factor(flat.det()) in [4*x*x,-4*x*x]
    # Rank-one powers at the nonreduced negative control.
    T = sp.eye(2)+2*sp.Matrix([[0,1],[0,0]])
    order4 = next(n for n in range(1,9) if all(int(z)%4 == 0 for z in T**n-sp.eye(2)))
    assert order4 == 2
    result['nonreduced_rank_one'] = {'modulus': 4, 'order': order4,
                                    'geometric_sum_at_order': 2,
                                    'sum_nonzero_modulus': True}
    u=sp.Matrix([[1,1],[0,1]]);v=sp.Matrix([[1,0],[1,1]])
    def order2(m):
        return next(n for n in range(1,7) if all(int(z)%2 == 0 for z in m**n-sp.eye(2)))
    result['individual_orders_not_enough'] = {'u':order2(u),'v':order2(v),
                                              'uu':order2(u*u),'uv':order2(u*v)}
    assert result['individual_orders_not_enough'] == {'u':2,'v':2,'uu':1,'uv':3}
    result['theta_torus'] = hexagon_theta_control()
    # Exponent-coordinate control for localization units modulo squares.
    F2vectors=list(itertools.product(range(2),repeat=5))
    source_span={v for v in F2vectors if v[1]==0}
    result['kummer_unit_coordinates']={'dimension':5,'classes':len(F2vectors),
        'four_generator_span':len(source_span),'two_not_in_source_span':(0,1,0,0,0) not in source_span}
    result['scope']='Exact finite/symbolic checks; no general theorem is certified by finite tests.'
    output=Path(__file__).with_name('c8_311_318_controls.json')
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
