#!/usr/bin/env python3
"""Complete finite definition control for identity primitive subdivision."""
import argparse
import hashlib
import itertools
import json
from datetime import datetime, timezone
from pathlib import Path


def powerset(items):
    items = tuple(items)
    for mask in range(1 << len(items)):
        yield tuple(items[i] for i in range(len(items)) if mask & (1 << i))


def union(family):
    return frozenset().union(*family)


def run(actor, exposure):
    started = datetime.now(timezone.utc).isoformat()
    atoms = ('a', 'x')
    incidence = {('a', 'a'), ('x', 'x'), ('a', 'x')}
    past = {x: frozenset(a for a in atoms if (a, x) in incidence) for x in atoms}
    figures = tuple(frozenset(F) for F in powerset(atoms)
                    if all(past[x] <= frozenset(F) for x in F))
    zero, A, T = frozenset(), past['a'], past['x']
    names = {zero: '0', A: 'A', T: 'T'}
    assert set(figures) == set(names)
    sub = lambda P, F: P == F
    derived = lambda P, F: any(P <= H and sub(H, F) for H in figures)
    compatible = lambda P, F: any(P <= H and F <= H for H in figures)
    disjoint = lambda P, F: compatible(P, F) and not (P & F)
    assert all(derived(P, F) == (P <= F) for P in figures for F in figures)
    assert all(compatible(P, F) for P in figures for F in figures)
    families = tuple(powerset(figures))
    assert all(union(family) in figures for family in families)
    elementary = tuple(E for E in figures if E and all(
        union(family) != E or E in family for family in families))
    assert set(elementary) == set(past.values())
    assert all(not (E <= union(family)) or any(E <= F for F in family)
               for E in elementary for family in families)
    assert all(union(E for E in elementary if E <= F) == F for F in figures)
    primitive_pairs = [(P, F) for P in figures for F in figures if sub(P, F)]
    derived_pairs = [(P, F) for P in figures for F in figures if derived(P, F)]
    assert len(primitive_pairs) == 3 and len(derived_pairs) == 6
    assert all(disjoint(H, P) == disjoint(H, F)
               for P, F in primitive_pairs for H in figures)
    restrictions, c6_rows = {}, []
    for Fp, F in primitive_pairs:
        for G in figures:
            if G <= F:
                candidates = [Gp for Gp in figures if Gp <= Fp and sub(Gp, G)]
                assert len(candidates) == 1
                Gp = candidates[0]
                formula = frozenset(x for x in Fp if derived(past[x], G))
                assert formula == Gp
                restrictions[Fp, F, G] = Gp
                c6_rows.append({'parent': names[F], 'subdivision': names[Fp],
                                'subfigure': names[G], 'induced': names[Gp]})
    c6_joins = 0
    for Fp, F in primitive_pairs:
        for family in powerset(G for G in figures if G <= F):
            c6_joins += 1
            assert restrictions[Fp, F, union(family)] == union(
                restrictions[Fp, F, G] for G in family)
    c7_rows = []
    for F in figures:
        for G in figures:
            if G <= F:
                for Gp in figures:
                    if sub(Gp, G):
                        candidates = [Fp for Fp in figures if sub(Fp, F)
                                      and Gp <= Fp and restrictions[Fp, F, G] == Gp]
                        assert len(candidates) == 1
                        c7_rows.append({'parent': names[F], 'boundary': names[G],
                                        'prescribed': names[Gp], 'extension': names[candidates[0]]})
    for m in elementary:
        for H in figures:
            assert not (m <= H and sub(H, m)) or H == m
            assert not (sub(m, H) and H <= m) or H == m
    c8_rows, assignments, matching = [], 0, 0
    for F in figures:
        for cover in powerset(G for G in figures if G <= F):
            if union(cover) != F:
                continue
            choices = [tuple(P for P in figures if sub(P, G)) for G in cover]
            row = {'parent': names[F], 'cover': [names[G] for G in cover],
                   'assignments': 0, 'matching': 0, 'gluing_joins': []}
            for pieces in itertools.product(*choices):
                assignments += 1
                row['assignments'] += 1
                if not all(restrictions[P, G, G & H] == restrictions[Q, H, G & H]
                           for G, P in zip(cover, pieces) for H, Q in zip(cover, pieces)):
                    continue
                matching += 1
                row['matching'] += 1
                Fp = union(pieces)
                assert Fp in figures and sub(Fp, F)
                assert all(restrictions[Fp, F, G] == P for G, P in zip(cover, pieces))
                row['gluing_joins'].append(names[Fp])
            c8_rows.append(row)
    polar = {F: frozenset(H for H in figures if disjoint(H, F)) for F in figures}
    cosupport_pairs = [(P, F) for P in figures for F in figures
                       if derived(P, F) and polar[P] == polar[F]]
    extra = set(cosupport_pairs) - set(primitive_pairs)
    assert extra == {(A, T)}
    assert len(c6_rows) == 6 and c6_joins == 14 and len(c7_rows) == 6
    assert len(c8_rows) == assignments == matching == 8
    finished = datetime.now(timezone.utc).isoformat()
    return {'status': 'PASS', 'actor': actor, 'exposure': exposure,
            'started_utc': started, 'finished_utc': finished,
            'program_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'figures': {names[F]: sorted(F) for F in figures},
            'primitive_pairs': [[names[P], names[F]] for P, F in primitive_pairs],
            'derived_pairs': [[names[P], names[F]] for P, F in derived_pairs],
            'cosupports': {names[F]: sorted(names[H] for H in polar[F]) for F in figures},
            'cosupport_pairs': [[names[P], names[F]] for P, F in cosupport_pairs],
            'extra_cosupport_pairs': [[names[P], names[F]] for P, F in extra],
            'verified': ['prime incidence core', 'literal C5 preservation',
                         'C6 existence/uniqueness/stratum formula/all finite join families',
                         'all C7_0 extension inputs', 'provisional C8_0 cycles',
                         'all distinct-cover final C8 gluing assignments',
                         'cosupport-defined relation strictly extends primitive subdivision'],
            'counts': {'C6_inputs': len(c6_rows), 'C6_join_families': c6_joins,
                       'C7_inputs': len(c7_rows), 'C8_covers': len(c8_rows),
                       'C8_assignments': assignments, 'C8_matching': matching},
            'C6_table': c6_rows, 'C7_table': c7_rows, 'C8_table': c8_rows,
            'count_convention': 'Distinct-cover members, zero allowed, empty cover of zero included.',
            'scope_limit': 'All arbitrary-index/repeated-cover and arbitrary-join statements are proved by identity of every induced map; the finite program does not enumerate infinite families.'}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--actor', required=True)
    parser.add_argument('--exposure', required=True)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    result = run(args.actor, args.exposure)
    args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({key: result[key] for key in ('status', 'actor', 'started_utc',
                     'finished_utc', 'counts', 'extra_cosupport_pairs')}, indent=2))


if __name__ == '__main__':
    main()
