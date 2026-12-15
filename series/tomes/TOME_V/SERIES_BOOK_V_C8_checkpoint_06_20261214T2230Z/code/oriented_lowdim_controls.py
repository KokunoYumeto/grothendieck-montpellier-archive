#!/usr/bin/env python3
"""Finite definition-based controls for C04/C05; C02 sign branches are separate.

This evaluates the actual oriented relations, quotient covers, both codimension
readings and all finite Magor predicates. It certifies the displayed finite
models, not the arbitrary/infinite classification theorem.
"""
from __future__ import annotations
from datetime import datetime, timezone
from itertools import combinations, product
from pathlib import Path
import argparse
import hashlib
import json


def opposite(x):
    return x[0], x[1], -x[2]


def orbit(x):
    return x[:2]


def name(x):
    return ':'.join(str(v) for v in x[:2]) + (('+' if x[2] == 1 else '-') if len(x) == 3 else '')


def closure(elements, arrows):
    relation = set(arrows)
    while True:
        extra = {(x, z) for x, y in relation for y2, z in relation if y == y2} - relation
        if not extra:
            break
        relation |= extra
    assert not any((x, x) in relation for x in elements)
    return relation


def heights(elements, strict):
    result = {}
    def height(x):
        if x not in result:
            below = [y for y in elements if (y, x) in strict]
            result[x] = 0 if not below else 1 + max(height(y) for y in below)
        return result[x]
    for x in elements:
        height(x)
    return result


def model(vertices, edges, faces, direct=None):
    elements = [(k, n, s) for k, collection in [('v', vertices), ('e', edges), ('f', faces)]
                for n in collection for s in (1, -1)]
    arrows = set()
    source = {}
    for edge, (u, v) in edges.items():
        source[('e', edge, 1)] = u
        source[('e', edge, -1)] = v
        arrows |= {(('v', u, 1), ('e', edge, 1)), (('v', v, -1), ('e', edge, 1)),
                   (('v', v, 1), ('e', edge, -1)), (('v', u, -1), ('e', edge, -1))}
    for face, selected in faces.items():
        for edge, sign in selected:
            e = ('e', edge, sign)
            arrows |= {(e, ('f', face, 1)), (opposite(e), ('f', face, -1))}
    for face, selected in (direct or {}).items():
        for vertex, sign in selected:
            v = ('v', vertex, sign)
            arrows |= {(v, ('f', face, 1)), (opposite(v), ('f', face, -1))}
    return elements, arrows, source


def evaluate(data, codimension='interval'):
    elements, arrows, source = data
    strict = closure(elements, arrows)
    height = heights(elements, strict)
    qelements = sorted({orbit(x) for x in elements})
    qarrows = {(orbit(x), orbit(y)) for x, y in arrows}
    qstrict = closure(qelements, qarrows)
    qheight = heights(qelements, qstrict)
    positive = {x for x in elements if x[0] == 'v' and x[2] == 1}
    minima = {x for x in elements if not any((y, x) in strict for y in elements)}
    checks = {}
    checks['Magor1_strict_order_and_finite_descending_chains'] = not any((x, x) in strict for x in elements)
    checks['Magor1_refinement_partial_order'] = all((x == y and y == z) <= (x == z) for x, y, z in product(elements, repeat=3))
    checks['Magor1_disjoint_irreflexive'] = all(not (orbit(x) != orbit(x)) for x in elements)
    checks['Magor1_free_involution'] = all(opposite(opposite(x)) == x and opposite(x) != x for x in elements)
    checks['Magor1prime_incidence_reversal'] = all((opposite(x), opposite(y)) in arrows for x, y in arrows)
    checks['Magor1prime_identity_refinement_reversal'] = all((x == y) <= (opposite(x) == opposite(y)) for x, y in product(elements, repeat=2))
    checks['Magor1prime_disjunction_one_side_reversal'] = all((orbit(x) != orbit(y)) <= (orbit(opposite(x)) != orbit(y)) for x, y in product(elements, repeat=2))
    checks['immediate_incidence_projects_to_covers'] = all(
        x != y and not any((x, z) in qstrict and (z, y) in qstrict for z in qelements)
        for x, y in qarrows)
    checks['Magor2a_unique_identity_carrier'] = all(
        len([z for z in elements if x == z and (z == y or (z, y) in strict)]) <= 1
        for x, y in product(elements, repeat=2))
    checks['Magor2b_same_sign'] = all(
        (z, opposite(x) if sign == -1 else x) not in arrows
        or any(w == z and (w, opposite(y) if sign == -1 else y) in arrows for w in elements)
        for x, y, z, sign in product(elements, elements, elements, (1, -1)) if x == y)
    checks['Magor2b_no_source_sign'] = all((z, x) not in arrows or (z, y) in arrows
        for x, y, z in product(elements, repeat=3) if x == y)
    unsigned_failures = [(name(z), name(x)) for x, z in product(elements, repeat=2)
                         if (z, opposite(x)) in arrows and (z, x) not in arrows]
    checks['Magor3_identity_heredity'] = all(
        (orbit(x) != orbit(y)) <= (orbit(xp) != orbit(yp))
        for x, y in product(elements, repeat=2) for xp, yp in [(x, y)])
    checks['Magor4_incident_orbits_differ'] = all(orbit(x) != orbit(y) for x, y in strict)
    checks['Magor5_positive_minima_partition'] = (
        positive <= minima and minima == positive | {opposite(x) for x in positive}
        and not positive & {opposite(x) for x in positive})
    m6b_failures = [(name(x), [name(v) for v in positive if (v, x) in arrows])
                    for x in elements if height[x] == 1
                    and len([v for v in positive if (v, x) in arrows]) != 1]
    checks['Magor6b_unique_positive_origin'] = not m6b_failures
    def interval_codim(z, x):
        domain = [y for y in elements if (y == z or (z, y) in strict)
                  and (y == x or (y, x) in strict)]
        local = heights(domain, {(a, b) for a, b in strict if a in domain and b in domain})
        return local[x]
    m6a_queries, m6a_failures = [], []
    for z, x in sorted(strict):
        codim = interval_codim(z, x) if codimension == 'interval' else height[x] - height[z]
        if codim == 2:
            first = [e for e in elements if (z, e) in arrows and (e, x) in arrows]
            second = [e for e in elements if (opposite(z), e) in arrows and (e, x) in arrows]
            query = {'z': name(z), 'x': name(x), 'same_sign_intermediates': [name(e) for e in first],
                     'opposite_sign_intermediates': [name(e) for e in second]}
            m6a_queries.append(query)
            if len(first) != 1 or not second:
                m6a_failures.append(query)
    checks['Magor6a_unique_and_opposite_intermediate'] = not m6a_failures
    boundaries = {}
    for x in [x for x in elements if x[0] == 'f' and x[2] == 1]:
        selected = [e for e in elements if e[0] == 'e' and (e, x) in arrows]
        endpoints = {source[e] for e in selected} | {source[opposite(e)] for e in selected}
        degrees = {v: {'out': sum(source[e] == v for e in selected),
                       'in': sum(source[opposite(e)] == v for e in selected)} for v in sorted(endpoints)}
        vertices = [y for y in qelements if y[0] == 'v' and (y, orbit(x)) in qstrict]
        proper = [y for y in qelements if (y, orbit(x)) in qstrict]
        comparabilities = {(a, b) for a, b in qstrict if a in proper and b in proper}
        adjacent = {a: {b for b in proper if (a, b) in comparabilities or (b, a) in comparabilities}
                    for a in proper}
        remaining, components = set(proper), []
        while remaining:
            seen, todo = set(), {next(iter(remaining))}
            while todo:
                a = todo.pop()
                if a in seen:
                    continue
                seen.add(a); todo |= adjacent[a] - seen
            remaining -= seen; components.append(sorted(name(a) for a in seen))
        repeated = sorted({e[1] for e in selected if opposite(e) in selected})
        loops = sorted({e[1] for e in selected if source[e] == source[opposite(e)]})
        isolated = sorted(v[1] for v in vertices if v[1] not in endpoints)
        cycle = bool(proper) and len(components) == 1 and all(len(adjacent[a]) == 2 for a in proper)
        boundaries[name(x)] = {'oriented_edges': [name(e) for e in selected], 'vertex_degrees': degrees,
            'extra_isolated_vertices': isolated, 'quotient_components': components,
            'both_orientations_of_edges': repeated, 'loops': loops,
            'order_complex_vertices': len(proper), 'order_complex_edges': len(comparabilities),
            'order_complex_H1_rank': len(comparabilities) - len(proper) + len(components),
            'order_complex_is_cycle': cycle,
            'finite_regular_boundary_criterion': len(components) == 1 and not loops and not repeated}
    return {'checks': checks, 'valid': all(checks.values()), 'codimension_reading': codimension,
        'oriented_elements': len(elements), 'orbit_elements': len(qelements),
        'maximum_dimension': max(height.values(), default=-1),
        'Magor2b_unsigned_target_holds': not unsigned_failures,
        'Magor2b_unsigned_target_failures': unsigned_failures,
        'Magor6a_queries': m6a_queries, 'Magor6a_failures': m6a_failures,
        'Magor6b_failures': m6b_failures, 'boundaries': boundaries}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--executor', required=True,
                        help='Actual executing agent identity, including /root task path.')
    parser.add_argument('--exposure', required=True,
                        help='Actual proof/source exposure of this execution; not the original code-construction stage.')
    args = parser.parse_args()
    started = datetime.now(timezone.utc).isoformat()
    cases = {
        'empty': model([], {}, {}),
        'one_loop_graph': model(['u'], {'l': ('u', 'u')}, {}),
        'one_nonloop_graph': model(['u', 'v'], {'a': ('u', 'v')}, {}),
        'both_orientations_counterexample': model(['u', 'v'], {'a': ('u', 'v')}, {'F': [('a', 1), ('a', -1)]}),
        'regular_digon': model(['u', 'v'], {'a': ('u', 'v'), 'b': ('u', 'v')}, {'F': [('a', 1), ('b', -1)]}),
        'regular_triangle': model(['u', 'v', 'w'], {'a': ('u', 'v'), 'b': ('v', 'w'), 'c': ('w', 'u')}, {'F': [('a', 1), ('b', 1), ('c', 1)]}),
        'one_loop_boundary': model(['u'], {'l': ('u', 'u')}, {'F': [('l', 1)]}),
        'extra_direct_vertex': model(['u', 'v', 'w'], {'a': ('u', 'v'), 'b': ('u', 'v')}, {'F': [('a', 1), ('b', -1)]}, {'F': [('w', 1)]}),
    }
    outputs = {key: evaluate(value) for key, value in cases.items()}
    assert all(value['valid'] for value in outputs.values())
    assert outputs['one_loop_graph']['Magor2b_unsigned_target_holds']
    assert not outputs['one_nonloop_graph']['Magor2b_unsigned_target_holds']
    counter = outputs['both_orientations_counterexample']['boundaries']['f:F+']
    assert counter['order_complex_H1_rank'] == 0
    assert len(counter['quotient_components']) == 1 and counter['loops'] == []
    assert counter['both_orientations_of_edges'] == ['a'] and not counter['order_complex_is_cycle']
    for key in ['regular_digon', 'regular_triangle']:
        boundary = outputs[key]['boundaries']['f:F+']
        assert boundary['order_complex_is_cycle'] and boundary['order_complex_H1_rank'] == 1
    direct_difference = evaluate(cases['extra_direct_vertex'], 'dimension_difference')
    assert not direct_difference['valid'] and direct_difference['Magor6a_failures']
    assert outputs['extra_direct_vertex']['boundaries']['f:F+']['extra_isolated_vertices'] == ['w']
    # Exhaust every nonempty oriented-edge subset on two vertices, two parallel
    # underlying edges and two loops; evaluate axioms, not a copied formula.
    pool = {'a': ('u', 'v'), 'b': ('u', 'v'), 'lu': ('u', 'u'), 'lv': ('v', 'v')}
    oriented = [(e, s) for e in pool for s in (1, -1)]
    enumerated, valid, regular = 0, 0, 0
    for n in range(1, len(oriented) + 1):
        for subset in combinations(oriented, n):
            used = {e: pool[e] for e, _ in subset}
            result = evaluate(model(['u', 'v'], used, {'F': list(subset)}))
            boundary = result['boundaries']['f:F+']
            degree_condition = all(d['in'] == d['out'] == 1 for d in boundary['vertex_degrees'].values())
            assert result['valid'] == degree_condition
            if result['valid']:
                assert boundary['order_complex_is_cycle'] == boundary['finite_regular_boundary_criterion']
                valid += 1
                regular += boundary['order_complex_is_cycle']
            enumerated += 1
    output = {'started_utc': started, 'completed_utc': datetime.now(timezone.utc).isoformat(),
        'executor': args.executor, 'execution_exposure': args.exposure,
        'program_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'construction_scope': 'Finite models only; initial C04/C05 proof completed16:49:01UTC and code/first run16:51:06.890246UTC before supplied target-proof reading. C02 branch tests do not claim independent proof reconstruction. The executor and execution_exposure fields describe this current run separately.',
        'cases': outputs, 'extra_vertex_dimension_difference_reading': direct_difference,
        'exhaustive_two_vertex_oriented_subsets': {'tested': enumerated, 'valid_Magor_models': valid,
            'regular_two_cell_boundaries': regular, 'degree_and_regularity_equivalences_checked': True},
        'all_assertions_passed': True}
    path = Path(__file__).with_name('oriented_lowdim_control_results.json')
    path.write_text(json.dumps(output, indent=2, sort_keys=True) + '\n')
    print(json.dumps({'output': str(path), 'named_cases': len(outputs),
        'exhaustive_subsets': enumerated, 'valid_models': valid, 'regular_boundaries': regular,
        'all_assertions_passed': True, 'completed_utc': output['completed_utc']}))


if __name__ == '__main__':
    main()
