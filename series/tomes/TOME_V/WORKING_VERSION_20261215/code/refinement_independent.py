"""Finite checks from the definitions for the Book V refinement proposition.

No inherited proof or control program is imported.  All figures, joins,
irreducibles, carriers, polars and axiom instances are recomputed here.
"""
from __future__ import annotations

from datetime import datetime, timezone
from itertools import combinations, product
from pathlib import Path
import json


def subsets(seq):
    seq = tuple(seq)
    for r in range(len(seq) + 1):
        for choice in combinations(seq, r):
            yield frozenset(choice)


def closure(names, edges):
    result = set(edges) | {(x, x) for x in names}
    while True:
        more = {(x, z) for x, y in result for y2, z in result if y == y2}
        if more <= result:
            return frozenset(result)
        result |= more


class Model:
    def __init__(self, name, names, incidence_edges, refinement_edges, delta_pairs):
        self.name = name
        self.names = tuple(names)
        self.le = closure(names, incidence_edges)
        self.ref = closure(names, list(incidence_edges) + list(refinement_edges))
        self.delta = frozenset((x, y) for a, b in delta_pairs for x, y in [(a, b), (b, a)])
        self.down = {x: frozenset(y for y in names if (y, x) in self.le) for x in names}
        self.comp = frozenset((x, y) for x, y in product(names, repeat=2)
                             if all((a, b) in self.delta
                                    for a in self.down[x] - self.down[y]
                                    for b in self.down[y] - self.down[x]))
        self.figures = tuple(s for s in subsets(names)
                             if all(self.down[x] <= s for x in s)
                             and all((x, y) in self.comp for x, y in product(s, repeat=2)))
        self.figure_set = frozenset(self.figures)
        self.places = frozenset(x for x in names
                                if all(y == x for y in names if (y, x) in self.ref))
        self.internal = frozenset((x, y) for x, y in self.ref
                                  if {z for z in self.down[y] if (x, z) in self.ref} == {y})
        self.internal_places = {x: frozenset(p for p in self.places if (p, x) in self.internal)
                                for x in names}

    def compatible(self, p, q):
        return p | q in self.figure_set

    def parallel(self, p, q):
        return self.compatible(p, q) and not p & q

    def refines(self, p, f):
        return all(any((x, y) in self.ref for y in f) for x in p)

    def restrict(self, p, f):
        return frozenset(x for x in p if self.refines(self.down[x], f))

    def shadow(self, f):
        return frozenset(p for p in self.places if self.refines(self.down[p], f))

    def polar(self, p):
        return frozenset(h for h in self.figures if self.parallel(h, p))

    def event_polar(self, p):
        return frozenset(e for e in self.names
                         if all(self.parallel(self.down[e], self.down[d]) for d in p))

    def subdivision(self, p, f):
        return self.refines(p, f) and self.polar(p) == self.polar(f)

    def maximal(self, p, f):
        return self.refines(p, f) and not any(p < q and self.refines(q, f) for q in self.figures)

    def checks(self):
        failures = {}
        counts = {}

        def verify(key, instances):
            bad = []
            count = 0
            for condition, data in instances:
                count += 1
                if not condition:
                    bad.append(data)
            counts[key] = count
            if bad:
                failures[key] = bad

        def order(relation, items):
            return (all((x, x) in relation for x in items)
                    and all(x == y for x, y in relation if (y, x) in relation)
                    and all((x, z) in relation for x, y in relation
                            for y2, z in relation if y == y2))

        verify('Mag1_orders_and_extension', [(order(self.le, self.names)
                                             and order(self.ref, self.names)
                                             and self.le <= self.ref, None)])
        verify('Mag2_elementary_carriers', [
            (len([z for z in candidates
                  if all((z, w) in self.le for w in candidates)]) == 1, [x, y])
            for x, y in self.ref
            for candidates in [{z for z in self.down[y] if (x, z) in self.ref}]
        ])
        verify('Mag3a_symmetric_irreflexive', [
            (all(x != y and (y, x) in self.delta for x, y in self.delta), None)
        ])
        verify('Mag3b_internal_heredity', [
            ((xp, yp) in self.delta, [x, y, xp, yp])
            for x, y in self.delta for xp in self.names for yp in self.names
            if (xp, x) in self.internal and (yp, y) in self.internal
        ])
        verify('Mag4_distinct_incident_strata', [
            ((y, z) in self.delta, [x, y, z])
            for x in self.names for y, z in product(self.down[x], repeat=2) if y != z
        ])
        verify('binary_conflict_event_structure', [
            (all((x, x) in self.comp for x in self.names)
             and all((y, x) in self.comp for x, y in self.comp)
             and all((xp, y) not in self.comp
                     for x, y in product(self.names, repeat=2) if (x, y) not in self.comp
                     for xp in self.names if (x, xp) in self.le), None)
        ])
        verify('Mag_derived_whole_disjointness', [
            (self.parallel(self.down[x], self.down[y]) ==
             all((xp, yp) in self.delta for xp in self.down[x] for yp in self.down[y]),
             [x, y]) for x, y in product(self.names, repeat=2)
        ])
        verify('At5_compatible_refinement_is_incidence', [
            ((x, y) in self.le, [x, y]) for x, y in self.ref if (x, y) in self.comp
        ])
        verify('At7_internal_transitivity', [
            ((x, z) in self.internal, [x, y, z])
            for x, y in self.internal for y2, z in self.internal if y == y2
        ])

        # Derive joins directly by checking all upper bounds in the figure order.
        joins = []
        for family in subsets(self.figures):
            upper = [q for q in self.figures if all(p <= q for p in family)]
            if upper:
                least = [q for q in upper if all(q <= u for u in upper)]
                joins.append((family, least[0] if len(least) == 1 else None))
        verify('C1_all_bounded_joins', [(join is not None, None) for family, join in joins])
        irreducible = frozenset(p for p in self.figures if p and
                               all(p in family for family, join in joins if join == p))
        verify('exact_completely_join_irreducibles', [
            (irreducible == frozenset(self.down.values()), None)
        ])
        verify('C2_irreducible_deployment', [
            (frozenset().union(*(m for m in irreducible if m <= p)) == p, self.show(p))
            for p in self.figures
        ])
        verify('bounded_join_primeness', [
            (not m <= join or any(m <= p for p in family), self.show(m))
            for family, join in joins if join is not None for m in irreducible
        ])
        verify('C3_pairwise_stratum_compatibility', [
            (self.compatible(p, q) == all((x, y) in self.comp for x in p for y in q),
             [self.show(p), self.show(q)]) for p, q in product(self.figures, repeat=2)
        ])
        figure_ref = frozenset((p, q) for p, q in product(self.figures, repeat=2)
                              if self.refines(p, q))
        verify('At4_figure_order_extension', [
            (order(figure_ref, self.figures)
             and all((p, q) in figure_ref for p, q in product(self.figures, repeat=2) if p <= q),
             None)
        ])
        verify('figure_carriers', [
            (len([y for y in choices if all((y, z) in self.le for z in choices)]) == 1,
             [x, self.show(f)])
            for x in self.names for f in self.figures if self.refines(self.down[x], f)
            for choices in [{y for y in f if (x, y) in self.ref}]
        ])
        verify('relative_restriction_is_figure', [
            (self.restrict(p, f) in self.figure_set, [self.show(p), self.show(f)])
            for p, f in product(self.figures, repeat=2)
        ])
        verify('L1_internal_places', [(bool(self.internal_places[x]), x) for x in self.names])
        verify('L2_elementary_disjointness_by_places', [
            (self.parallel(self.down[x], self.down[y]) ==
             all(self.parallel(self.down[p], self.down[q])
                 for p in self.shadow(self.down[x]) for q in self.shadow(self.down[y])), [x, y])
            for x, y in product(self.names, repeat=2)
        ])
        verify('L3_compatible_distinct_interiors', [
            (self.parallel(self.down[p], self.down[q]), [x, y, p, q])
            for x, y in self.comp if x != y
            for p in self.internal_places[x] for q in self.internal_places[y]
        ])
        verify('internal_place_cover', [
            (self.shadow(f) == frozenset().union(*(self.internal_places[x] for x in f)),
             self.show(f)) for f in self.figures
        ])
        relative = [(f, g, p, q, f & g)
                    for f, g in product(self.figures, repeat=2) if self.compatible(f, g)
                    for p in self.figures if self.refines(p, f)
                    for q in self.figures if self.refines(q, g)]
        verify('C_relative_compatibility', [
            (not self.compatible(self.restrict(p, k), self.restrict(q, k))
             or self.compatible(p, q), [self.show(z) for z in [f, g, p, q]])
            for f, g, p, q, k in relative
        ])
        verify('D_relative_disjointness', [
            (not self.parallel(self.restrict(p, k), self.restrict(q, k))
             or self.parallel(p, q), [self.show(z) for z in [f, g, p, q]])
            for f, g, p, q, k in relative
        ])
        verify('D0_hereditary_disjointness', [
            (not self.parallel(f, g) or self.parallel(p, q),
             [self.show(z) for z in [f, g, p, q]])
            for f, g, p, q, k in relative
        ])
        at13_instances = [(p, f, h) for p, f in figure_ref for h in self.figures
                          if self.parallel(h, p) and not self.parallel(h, f)]
        verify('At13_figure_witness', [
            (any(self.refines(r, f) and self.parallel(r, p) and not self.parallel(r, f)
                 for r in self.figures), [self.show(z) for z in [p, f, h]])
            for p, f, h in at13_instances
        ])
        verify('At13_stronger_lieu_witness', [
            (any(self.refines(self.down[r], f) and self.parallel(self.down[r], p)
                 and not self.parallel(self.down[r], f) for r in self.places),
             [self.show(z) for z in [p, f, h]]) for p, f, h in at13_instances
        ])
        verify('typed_polar_translation', [
            (self.polar(p) == frozenset(h for h in self.figures if h <= self.event_polar(p)),
             self.show(p)) for p in self.figures
        ])
        verify('subdivision_maximality_equivalence', [
            (self.subdivision(p, f) == self.maximal(p, f), [self.show(p), self.show(f)])
            for p, f in figure_ref
        ])
        return {'counts': counts, 'failures': failures,
                'passes': sorted(set(counts) - set(failures))}

    def show(self, f):
        return ''.join(x for x in self.names if x in f) or '0'

    def serial(self):
        return {
            'name': self.name,
            'events': self.names,
            'incidence_order': sorted(self.le),
            'refinement_order': sorted(self.ref),
            'primitive_disjointness_unordered': sorted([x, y] for x, y in self.delta if x < y),
            'compatibility': sorted(self.comp),
            'figures': [self.show(f) for f in self.figures],
            'places': sorted(self.places),
            'internal_places': {x: sorted(v) for x, v in self.internal_places.items()},
            'figure_polars': {self.show(f): sorted(self.show(h) for h in self.polar(f))
                              for f in self.figures},
            'subdivisions': sorted([self.show(p), self.show(f)] for p, f in product(self.figures, repeat=2)
                                   if self.subdivision(p, f)),
            'maximal_refinements': sorted([self.show(p), self.show(f)] for p, f in product(self.figures, repeat=2)
                                         if self.maximal(p, f)),
            'checks': self.checks(),
        }


def main():
    started = datetime.now(timezone.utc).isoformat()
    r0 = Model('two_conflicting_events_identity', ('a', 'b'), [], [], [])
    r1 = Model('two_conflicting_events_added_refinement', ('a', 'b'), [], [('a', 'b')], [])
    chain = Model('chain_without_L1', ('a', 'A'), [('a', 'A')], [], [('a', 'A')])

    # In both six-event models the two displayed incidence chains are fixed.
    # p and q are separate incidence atoms, internally refining A and B.
    common_delta = [('a', 'A'), ('b', 'B'), ('a', 'p'), ('b', 'q'),
                    ('p', 'q'), ('p', 'B'), ('A', 'q')]
    d0 = Model('primitive_delta_hidden_0', ('a', 'A', 'b', 'B', 'p', 'q'),
               [('a', 'A'), ('b', 'B')], [('p', 'A'), ('q', 'B')], common_delta)
    d1 = Model('primitive_delta_hidden_1', ('a', 'A', 'b', 'B', 'p', 'q'),
               [('a', 'A'), ('b', 'B')], [('p', 'A'), ('q', 'B')], common_delta + [('A', 'B')])
    models = [r0, r1, chain, d0, d1]
    results = [m.serial() for m in models]

    for result in results:
        failure_keys = set(result['checks']['failures'])
        expected = {'L1_internal_places', 'subdivision_maximality_equivalence'} if result['name'] == chain.name else set()
        if failure_keys != expected:
            raise AssertionError((result['name'], result['checks']['failures']))
    assert r0.le == r1.le and r0.comp == r1.comp and r0.figures == r1.figures
    assert r0.delta == r1.delta and r0.ref != r1.ref and r0.places != r1.places
    assert not r0.subdivision(frozenset('a'), frozenset('b'))
    assert r1.subdivision(frozenset('a'), frozenset('b'))
    assert d0.le == d1.le and d0.ref == d1.ref and d0.comp == d1.comp
    assert d0.figures == d1.figures and d0.delta != d1.delta
    assert all(d0.polar(f) == d1.polar(f) for f in d0.figures)
    assert chain.subdivision(frozenset('a'), frozenset(('a', 'A')))
    assert not chain.maximal(frozenset('a'), frozenset(('a', 'A')))
    output = {
        'actor': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C6',
        'started_utc': started,
        'completed_utc': datetime.now(timezone.utc).isoformat(),
        'source_scope': 'Selected statement/definitions only; no inherited proof or code imported.',
        'typed_reading': 'The uncertain left argument in the primary compatibility display is read as its bound multistrate variable.',
        'models': results,
        'conclusions': {
            'refinement_subdivision_lieux_not_determined': True,
            'primitive_disjointness_not_determined_even_with_L1_L2_L3_C_D_At13': True,
            'At13_alone_does_not_imply_subdivision_maximality': True,
            'negative_control_without_L1_fails_maximality_exactly_as_predicted': True,
        },
    }
    target = Path(__file__).with_name('refinement_independent_results.json')
    target.write_text(json.dumps(output, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({
        'output': str(target),
        'models': len(results),
        'checks_per_model': {r['name']: len(r['checks']['counts']) for r in results},
        'expected_failures': {r['name']: r['checks']['failures'] for r in results if r['checks']['failures']},
        'conclusions': output['conclusions'],
    }, indent=2))


if __name__ == '__main__':
    main()
