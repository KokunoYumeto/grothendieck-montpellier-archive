#!/usr/bin/env python3
"""Definition-based exhaustive control for SA21-B-gluing-not-L3.

This verifies the statement-defined three-object model, not a random
search. The mathematical derivation predates this program. All indexed
covers are handled symbolically in the proof; this enumerates every set
of distinct subfigures, including zero and the empty cover of zero.
"""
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


def join_sets(family):
    return frozenset().union(*family)


def partial_order(domain, relation):
    return (all((x, x) in relation for x in domain)
            and all(x == y for x, y in relation if (y, x) in relation)
            and all((x, z) in relation for x, y in relation
                    for yy, z in relation if y == yy))


def run(actor, exposure):
    started = datetime.now(timezone.utc).isoformat()
    atoms = ('x', 'y', 'q')
    identity = {(x, x) for x in atoms}
    incidence = identity | {('x', 'y')}
    refinement = incidence | {('q', 'y')}
    atom_compat = identity | {('x', 'y'), ('y', 'x')}
    past = {x: frozenset(y for y in atoms if (y, x) in incidence) for x in atoms}
    figures = tuple(frozenset(s) for s in powerset(atoms)
                    if all(past[x] <= frozenset(s) for x in s)
                    and all((x, y) in atom_compat for x in s for y in s))
    zero = frozenset()
    X, Q, Y = past['x'], past['q'], past['y']
    names = {zero: '0', X: 'X', Q: 'Q', Y: 'Y'}
    assert set(figures) == set(names)
    ordered_figures = (zero, X, Q, Y)

    def ref(P, F):
        return all(any((x, y) in refinement for y in F) for x in P)

    def compatible(F, G):
        return any(F <= H and G <= H for H in figures)

    def disjoint(F, G):
        return compatible(F, G) and not (F & G)

    def restrict(P, H):
        return frozenset(x for x in P if any((x, y) in refinement for y in H))

    def carrier(x, F):
        candidates = [y for y in atoms if past[y] <= F and (x, y) in refinement]
        if not candidates:
            return None
        least = [a for a in candidates if all((a, y) in incidence for y in candidates)]
        assert len(least) == 1, (x, F, candidates, least)
        return least[0]

    fig_inc = {(F, G) for F in figures for G in figures if F <= G}
    fig_ref = {(F, G) for F in figures for G in figures if ref(F, G)}
    assert partial_order(atoms, incidence) and partial_order(atoms, refinement)
    assert incidence <= refinement
    assert partial_order(figures, fig_inc) and partial_order(figures, fig_ref)
    assert fig_inc <= fig_ref
    bounded_families = []
    for family in powerset(figures):
        bounds = [F for F in figures if all(P <= F for P in family)]
        if bounds:
            J = join_sets(family)
            assert J in figures and all(J <= F for F in bounds)
            bounded_families.append((family, J))
    elementary = tuple(F for F in figures if F and all(
        J != F or F in family for family, J in bounded_families))
    assert set(elementary) == set(past.values())
    assert all(not (E <= J) or any(E <= F for F in family)
               for E in elementary for family, J in bounded_families)
    assert all(join_sets(E for E in elementary if E <= F) == F for F in figures)
    assert all(compatible(F, G) == all(compatible(E, H)
               for E in elementary if E <= F for H in elementary if H <= G)
               for F in figures for G in figures)
    assert all(ref(F, G) == all(any(ref(E, H) for H in elementary if H <= G)
               for E in elementary if E <= F) for F in figures for G in figures)
    carrier_table = []
    for x in atoms:
        for F in ordered_figures:
            if ref(past[x], F):
                c = carrier(x, F)
                assert c is not None
                carrier_table.append({'object': x, 'target': names[F], 'carrier': c})
    assert all(not (ref(P, F) and compatible(P, F)) or P <= F
               for P in figures for F in figures)
    rho = {(x, y) for x in atoms for y in atoms
           if ref(past[x], past[y]) and carrier(x, past[y]) == y}
    assert partial_order(atoms, rho)
    assert rho == identity | {('q', 'y')}
    places = tuple(p for p in atoms if all(x == p for x in atoms if (x, p) in refinement))
    U = {x: frozenset(p for p in places if (p, x) in rho) for x in atoms}
    ell = {F: frozenset(p for p in places if ref(past[p], F)) for F in figures}
    assert all(U[x] for x in atoms)
    assert all(disjoint(F, G) == (not F or not G) for F in figures for G in figures)
    assert all(disjoint(F, G) == all(disjoint(past[p], past[q])
               for p in ell[F] for q in ell[G]) for F in figures for G in figures)
    for F in figures:
        for G in figures:
            K = F & G
            assert K in figures
            if all(disjoint(past[p], past[q])
                   for p in ell[F] - ell[K] for q in ell[G] - ell[K]):
                assert compatible(F, G)
    refinement_pairs = [(P, F) for F in figures for P in figures if ref(P, F)]
    for P, F in refinement_pairs:
        for H in figures:
            if H <= F:
                R = restrict(P, H)
                assert R in figures and R <= P and ref(R, H)
        separators = [H for H in figures if disjoint(H, P) and not disjoint(H, F)]
        assert not separators or any(ref(H, F) for H in separators)
    for F in figures:
        for G in figures:
            if disjoint(F, G):
                assert all(disjoint(P, R) for P in figures if ref(P, F)
                           for R in figures if ref(R, G))
    failures = {'C': [], 'D': [], 'L3': []}
    for F in figures:
        for G in figures:
            if compatible(F, G):
                K = F & G
                for P in figures:
                    for R in figures:
                        if ref(P, F) and ref(R, G):
                            A, B = restrict(P, K), restrict(R, K)
                            datum = [names[z] for z in (F, G, P, R, A, B)]
                            if compatible(A, B) and not compatible(P, R):
                                failures['C'].append(datum)
                            if disjoint(A, B) and not disjoint(P, R):
                                failures['D'].append(datum)
    for x in atoms:
        for y in atoms:
            if x != y and compatible(past[x], past[y]):
                for p in U[x]:
                    for q in U[y]:
                        if not disjoint(past[p], past[q]):
                            failures['L3'].append([x, y, p, q])
    assert all(failures.values())
    assert ['X', 'Y', 'X', 'Q', 'X', '0'] in failures['C']
    assert ['X', 'Y', 'X', 'Q', 'X', '0'] in failures['D']
    assert ['x', 'y', 'x', 'q'] in failures['L3']

    cover_rows, cover_details = [], []
    for F in ordered_figures:
        totals = {'parent': names[F], 'covers': 0, 'assignments': 0,
                  'matching': 0, 'matching_and_compatible': 0, 'unique_glues': 0}
        for cover in powerset(H for H in ordered_figures if H <= F):
            if join_sets(cover) != F:
                continue
            totals['covers'] += 1
            detail = {'parent': names[F], 'cover': [names[H] for H in cover],
                      'assignments': 0, 'matching': 0, 'gluing_counts': []}
            choices = [tuple(P for P in ordered_figures if ref(P, H)) for H in cover]
            for assignment in itertools.product(*choices):
                totals['assignments'] += 1
                detail['assignments'] += 1
                matching = all(restrict(assignment[i], cover[i] & cover[j])
                               == restrict(assignment[j], cover[i] & cover[j])
                               for i in range(len(cover)) for j in range(len(cover)))
                if not matching:
                    continue
                totals['matching'] += 1
                detail['matching'] += 1
                pairwise = all(compatible(P, R) for P in assignment for R in assignment)
                assert pairwise
                totals['matching_and_compatible'] += int(pairwise)
                glues = [P for P in ordered_figures if ref(P, F)
                         and all(restrict(P, H) == R for H, R in zip(cover, assignment))]
                detail['gluing_counts'].append(len(glues))
                assert len(glues) == 1, (F, cover, assignment, glues)
                totals['unique_glues'] += 1
            cover_details.append(detail)
        cover_rows.append(totals)
    totals = {key: sum(r[key] for r in cover_rows) for key in
              ('covers', 'assignments', 'matching', 'matching_and_compatible', 'unique_glues')}
    assert totals == {'covers': 10, 'assignments': 34, 'matching': 26,
                      'matching_and_compatible': 26, 'unique_glues': 26}
    finished = datetime.now(timezone.utc).isoformat()
    return {'status': 'PASS', 'actor': actor, 'exposure': exposure,
            'started_utc': started, 'finished_utc': finished,
            'program_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'model': {'atoms': atoms, 'figures': {names[F]: sorted(F) for F in ordered_figures},
                      'incidence': sorted(incidence), 'refinement': sorted(refinement),
                      'rho': sorted(rho), 'places': places,
                      'open_shadows': {x: sorted(U[x]) for x in atoms}},
            'verified': ['prime core At1--7', 'L1', 'L2 on all figures',
                         'CL(spac) on all figures', 'At supp on all refinements',
                         'D0', 'all matching finite distinct-cover assignments have unique gluing',
                         'C fails', 'D fails', 'L3 fails'],
            'carrier_table': carrier_table, 'bounded_incidence_families': len(bounded_families),
            'refinement_pairs': len(refinement_pairs), 'failure_witnesses': failures,
            'cover_convention': 'Sets of distinct subfigures, including zero members and the empty cover of zero; every local refinement assignment is enumerated before matching.',
            'cover_rows': cover_rows, 'cover_details': cover_details, 'totals': totals,
            'scope_limit': 'Infinite indexing and repetitions are justified by the written top-member argument; this finite program does not enumerate infinite families.'}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--actor', required=True)
    parser.add_argument('--exposure', required=True)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    result = run(args.actor, args.exposure)
    args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({key: result[key] for key in
                     ('status', 'actor', 'started_utc', 'finished_utc', 'totals')}, indent=2))


if __name__ == '__main__':
    main()
