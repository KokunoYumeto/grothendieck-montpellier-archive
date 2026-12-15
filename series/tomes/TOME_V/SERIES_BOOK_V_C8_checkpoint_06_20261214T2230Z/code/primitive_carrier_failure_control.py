#!/usr/bin/env python3
"""Definition-based finite verification of the six-figure primitive model."""
import argparse
import hashlib
import itertools
import json
from datetime import datetime, timezone
from pathlib import Path


def subsets(items):
    items = tuple(items)
    for mask in range(1 << len(items)):
        yield tuple(items[i] for i in range(len(items)) if mask & (1 << i))


def union(items):
    return frozenset().union(*items)


def run(actor, exposure):
    started = datetime.now(timezone.utc).isoformat()
    strata = ('d', 'a', 'y', 'z')
    le = lambda x, y: x == y or x == 'd'
    compatible = lambda x, y: not ({x, y} in ({'a', 'y'}, {'a', 'z'}))
    principal = {x: frozenset(y for y in strata if le(y, x)) for x in strata}
    figures = tuple(frozenset(S) for S in subsets(strata)
                    if all(principal[x] <= frozenset(S) for x in S)
                    and all(compatible(x, y) for x in S for y in S))
    O, D, A, Y, Z, B = (frozenset(), principal['d'], principal['a'],
                       principal['y'], principal['z'], frozenset(('d', 'y', 'z')))
    names = {O: '0', D: 'D', A: 'A', Y: 'Y', Z: 'Z', B: 'B'}
    assert set(figures) == set(names)
    fcomp = lambda P, F: any(P <= H and F <= H for H in figures)
    disjoint = lambda P, F: fcomp(P, F) and not (P & F)
    sub = lambda P, F: P == F or (P == A and F in (Y, Z, B))
    primitive_pairs = tuple((P, F) for P in figures for F in figures if sub(P, F))
    derived = lambda P, F: any(P <= H and sub(H, F) for H in figures)
    assert all(sub(F, F) for F in figures)
    assert all(not (sub(P, F) and sub(F, P)) or P == F for P in figures for F in figures)
    assert all(not (sub(P, F) and sub(F, H)) or sub(P, H)
               for P in figures for F in figures for H in figures)
    assert all(not (derived(P, F) and derived(F, P)) or P == F
               for P in figures for F in figures)
    assert all(not (derived(P, F) and derived(F, H)) or derived(P, H)
               for P in figures for F in figures for H in figures)
    bounded_joins = 0
    for F in figures:
        for family in subsets(P for P in figures if P <= F):
            bounded_joins += 1
            U = union(family)
            upper = [H for H in figures if all(P <= H for P in family)]
            least = [H for H in upper if all(H <= K for K in upper)]
            assert least == [U] and U <= F
            for E in principal.values():
                assert not E <= U or any(E <= P for P in family)
    elementary = tuple(E for E in figures if E and all(
        union(family) != E or E in family
        for family in subsets(P for P in figures if P <= E)))
    assert set(elementary) == set(principal.values())
    assert all(union(E for E in elementary if E <= F) == F for F in figures)
    assert all(fcomp(P, F) == all(compatible(x, y) for x in P for y in F)
               for P in figures for F in figures)
    pending, components = set(strata), []
    while pending:
        component = {next(iter(pending))}
        while True:
            expanded = component | {x for x in pending
                                    if any(le(x, y) or le(y, x) for y in component)}
            if expanded == component:
                break
            component = expanded
        pending -= component
        components.append(frozenset(component))
    assert components == [frozenset(strata)]
    assert all(compatible(x, y) for C in components for E in components
               if C != E for x in C for y in E)
    component_inputs = 0
    for pieces in itertools.product(*(tuple(F for F in figures if F <= C)
                                      for C in components)):
        component_inputs += 1
        glued = union(pieces)
        assert glued in figures
        assert all(glued & C == P for C, P in zip(components, pieces))
    assert all(disjoint(P, F) == (not P or not F) for P in figures for F in figures)
    assert all(disjoint(H, P) == disjoint(H, F)
               for P, F in primitive_pairs for H in figures)
    restrictions, c6_rows, join_families = {}, [], 0
    for P, F in primitive_pairs:
        for G in figures:
            if G <= F:
                candidates = [H for H in figures if H <= P and sub(H, G)]
                assert len(candidates) == 1
                H = candidates[0]
                assert H == frozenset(x for x in P if derived(principal[x], G))
                restrictions[P, F, G] = H
                c6_rows.append([names[P], names[F], names[G], names[H]])
        for family in subsets(G for G in figures if G <= F):
            join_families += 1
            assert restrictions[P, F, union(family)] == union(
                restrictions[P, F, G] for G in family)
    c7_rows, witness_count = [], 0
    for F in figures:
        for G in figures:
            if G <= F:
                for H in figures:
                    if sub(H, G):
                        extensions = [P for P in figures if sub(P, F)
                                      and restrictions[P, F, G] == H]
                        assert extensions
                        witness_count += len(extensions)
                        c7_rows.append([names[F], names[G], names[H],
                                        [names[P] for P in extensions]])
    for m in elementary:
        for H in figures:
            assert not (m <= H and sub(H, m)) or H == m
            assert not (sub(m, H) and H <= m) or H == m
    assert derived(A, B)
    carrier_candidates = [x for x in strata if x in B and derived(A, principal[x])]
    least_carriers = [x for x in carrier_candidates
                      if all(le(x, y) for y in carrier_candidates)]
    assert carrier_candidates == ['y', 'z'] and not least_carriers
    overlap = Y & Z
    assert overlap == D and union((Y, Z)) == B
    assert restrictions[A, Y, D] == restrictions[Z, Z, D] == D
    upper_bounds = [F for F in figures if A <= F and Z <= F]
    gluings = [P for P in figures if sub(P, B)
               and restrictions[P, B, Y] == A and restrictions[P, B, Z] == Z]
    assert not upper_bounds and not gluings
    assert restrictions[A, B, Y] & restrictions[A, B, Z] == A
    assert restrictions[A, B, D] == D and A != D
    assert len(primitive_pairs) == 9
    assert sum(derived(P, F) for P in figures for F in figures) == 20
    assert (bounded_joins, component_inputs, len(c6_rows), join_families,
            len(c7_rows), witness_count) == (62, 6, 28, 110, 22, 28)
    finished = datetime.now(timezone.utc).isoformat()
    return {'status': 'PASS', 'actor': actor, 'exposure': exposure,
            'started_utc': started, 'finished_utc': finished,
            'program_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'figures': {names[F]: sorted(F) for F in figures},
            'primitive_pairs': [[names[P], names[F]] for P, F in primitive_pairs],
            'derived_pairs': [[names[P], names[F]] for P in figures for F in figures if derived(P, F)],
            'counts': {'bounded_join_families_by_parent': bounded_joins,
                       'C4bis_prescriptions': component_inputs, 'C6_inputs': len(c6_rows),
                       'C6_join_families': join_families, 'C7_inputs': len(c7_rows),
                       'C7_extension_witnesses': witness_count},
            'C6_rows_source_parent_boundary_restriction': c6_rows,
            'C7_rows_parent_boundary_prescription_extensions': c7_rows,
            'carrier_candidates_at_a_B': carrier_candidates, 'least_carriers': least_carriers,
            'matching_C8_witness': {'parent': 'B', 'cover': ['Y', 'Z'], 'pieces': ['A', 'Z'],
                                    'common_restriction': 'D', 'upper_bounds': [], 'gluings': []},
            'verified': ['prime C1--C3 and bounded primeness', 'C4 and full C4bis',
                         'C5 cosupport preservation', 'literal C6abc', 'every C7_0 input',
                         'both provisional C8_0 cycles', 'At5 failure', 'final C8 existence failure'],
            'count_convention': 'Each distinct bounded family is counted once per parent; empty families included. C6 join families are counted once per primitive pair. C7 input counts are separate from extension-witness counts.',
            'scope_limit': 'Arbitrary indexed joins follow from the complete written proof; the finite program enumerates distinct finite families only. No verdict on other original assertions is made.'}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--actor', required=True)
    parser.add_argument('--exposure', required=True)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    result = run(args.actor, args.exposure)
    args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({key: result[key] for key in ('status', 'actor', 'started_utc',
                     'finished_utc', 'counts', 'carrier_candidates_at_a_B')}, indent=2))


if __name__ == '__main__':
    main()
