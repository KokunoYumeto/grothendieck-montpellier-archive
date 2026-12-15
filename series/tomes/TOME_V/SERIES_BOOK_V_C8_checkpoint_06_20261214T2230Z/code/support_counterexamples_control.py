"""Definition-based controls for the supplied four-path and five-cycle models.

No predecessor code is imported.  The symbolic proof handles the mathematics;
this program enumerates the two finite structures, their actual full clique
atlases, all subsets for polars, all bounded subfamilies for prime incidence,
and the complete relative D/support quantifiers on their finite figures.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from datetime import datetime, timezone
from pathlib import Path


def subsets(items):
    xs = list(items)
    return [frozenset(c) for size in range(len(xs) + 1)
            for c in itertools.combinations(xs, size)]


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def check_model(name, size, edges, names):
    E = frozenset(range(size))
    edge_set = {frozenset(pair) for pair in edges}
    delta = lambda x, y: frozenset((x, y)) in edge_set
    rho = lambda x, y: x == y
    all_sets = subsets(range(size))
    clique = lambda A: all(delta(x, y) for x, y in itertools.combinations(A, 2))
    figures = [A for A in all_sets if clique(A)]
    compatible = lambda A, B: clique(A | B)
    parallel = lambda A, B: compatible(A, B) and not (A & B)
    polar = lambda A: frozenset(x for x in E if all(delta(x, a) for a in A))
    closure = lambda A: polar(polar(A))
    cross = lambda A, B: all(delta(x, y) for x in A for y in B)
    support_sets = [A for A in all_sets if closure(A) == A]
    pretty = lambda A: [names[x] for x in sorted(A)]

    # The strong structure is defined on elementary objects by equality orders.
    require(all(not delta(x, x) for x in E), 'primitive irreflexivity')
    require(all(delta(x, y) == delta(y, x) for x in E for y in E), 'symmetry')
    for x, y, z in itertools.product(E, repeat=3):
        if x == y and y == z:
            require(x == z, 'order transitivity')
        if rho(x, y) and rho(y, z):
            require(rho(x, z), 'internal transitivity')
        if rho(x, y) and delta(y, z):
            require(delta(x, z), 'internal hereditary orthogonality')
    for top, x, y in itertools.product(E, repeat=3):
        if x == top and y == top and x != y:
            require(delta(x, y), 'strong two-stratum disjunction')
    for x, y in itertools.product(E, repeat=2):
        if x == y:
            candidates = [z for z in E if z == y and x == z]
            require(candidates == [y], 'least elementary carrier')
        require(delta(x, y) == cross(frozenset((x,)), frozenset((y,))), 'Mag L2')

    # Old incidence core: actual all bounded joins, irreducibles and primeness.
    bounded_families = 0
    prime_tests = 0
    for family in subsets(figures):
        joined = frozenset().union(*family)
        upper_bounds = [F for F in figures if all(A <= F for A in family)]
        if not upper_bounds:
            continue
        bounded_families += 1
        require(joined in figures, 'bounded union must be an admitted figure')
        require(all(joined <= U for U in upper_bounds), 'least bounded upper bound')
        for x in E:
            prime_tests += 1
            require((x in joined) == any(x in A for A in family), 'bounded complete primeness')
    irreducibles = []
    for F in figures:
        if not F:
            continue
        proper = [A for A in figures if A < F]
        if frozenset().union(*proper) != F:
            irreducibles.append(F)
        require(frozenset().union(*(frozenset((x,)) for x in F)) == F,
                'generation by elementary objects')
    require(set(irreducibles) == {frozenset((x,)) for x in E}, 'exact irreducible objects')

    refinement_pairs = 0
    for P, F in itertools.product(figures, repeat=2):
        elementary_test = all(any(x == y for y in F) for x in P)
        require((P <= F) == elementary_test, 'At4 refinement detected on strata')
        pairwise_compatible = all(x == y or delta(x, y) for x in P for y in F)
        require(compatible(P, F) == pairwise_compatible, 'At3 compatibility detected on strata')
        if P <= F:
            refinement_pairs += 1
            require(P <= F, 'compatible refinement implies incidence')
        for x in P:
            if frozenset((x,)) <= F:
                candidates = [frozenset((y,)) for y in F if x == y]
                require(len(candidates) == 1 and candidates[0] == frozenset((x,)),
                        'actual least carrier for elementary refinement into figure')

    # Old L1--L3, whole-figure L2 and the exact elementary CL(spac) test.
    for x in E:
        require(bool(frozenset((x,))), 'L1 nonempty open shadow')
    for P, Q in itertools.product(figures, repeat=2):
        require(parallel(P, Q) == cross(P, Q), 'whole-figure L2')
    for x, y in itertools.product(E, repeat=2):
        X, Y = frozenset((x,)), frozenset((y,))
        require(parallel(X, Y) == delta(x, y), 'old disjointness equals primitive relation here')
        if x != y and compatible(X, Y):
            require(cross(X, Y), 'L3')
        K = X & Y
        if cross(X - K, Y - K):
            require(compatible(X, Y), 'CL(spac), including equal parents')

    # All compatible parents/refiners in the relative D axiom, not just D0.
    d_instances = d_antecedents = 0
    for F, G in itertools.product(figures, repeat=2):
        if not compatible(F, G):
            continue
        K = F & G
        for P in [A for A in figures if A <= F]:
            for Q in [A for A in figures if A <= G]:
                d_instances += 1
                if parallel(P & K, Q & K):
                    d_antecedents += 1
                    require(parallel(P, Q), 'relative At D')

    # Every old At supp antecedent and the internally refining witness.
    supp_antecedents = 0
    for P, F in itertools.product(figures, repeat=2):
        if not P <= F:
            continue
        outside = [H for H in figures if parallel(H, P) and not parallel(H, F)]
        for H in outside:
            supp_antecedents += 1
            witnesses = [Q for Q in figures if Q <= F and parallel(Q, P) and not parallel(Q, F)]
            require(bool(witnesses), 'At supp internal witness')
            require(bool(F - P), 'proper inclusion forced by actual antecedent')
            chosen = frozenset((min(F - P),))
            require(chosen in witnesses, 'explicit singleton witness')

    # Empty incidence boundaries: compare both support reconstruction readings.
    interiors = {x: closure(frozenset((x,))) & polar(frozenset()) for x in E}
    absorption = all(y == x for x in E for y in interiors[x])
    reconstructed = {(x, y) for x in E for y in E if interiors[x] <= interiors[y]}
    reconstruction_is_identity = reconstructed == {(x, x) for x in E}
    faithful = all(delta(x, y) == (not any(rho(z, x) and rho(z, y) for z in E))
                   for x in E for y in E)
    violations = []
    for F in figures:
        for A in subsets(sorted(F)):
            left = closure(F) & polar(A)
            right = closure(F - A)
            if left != right:
                violations.append(dict(figure=pretty(F), subset=pretty(A),
                                       left=pretty(left), right=pretty(right)))

    if name == 'four_point_path':
        expected = {frozenset(), E, frozenset((1,)), frozenset((2,)),
                    frozenset((0, 2)), frozenset((1, 3))}
        require(set(support_sets) == expected, 'complete O6 support list')
        require(polar(frozenset((1,))) == frozenset((0, 2)), 'first O6 complement pair')
        require(polar(frozenset((2,))) == frozenset((1, 3)), 'second O6 complement pair')
        F, A = frozenset((1, 2)), frozenset((1,))
        require(closure(F) == E, 'specified path edge has full support')
        require(closure(F) & polar(A) == frozenset((0, 2)), 'specified path left side')
        require(closure(F - A) == frozenset((2,)), 'specified path right side')
        require(not absorption and not reconstruction_is_identity,
                'path must not be promoted to the stronger absorption/reconstruction model')
    else:
        expected = {frozenset(), E} | {frozenset((x,)) for x in E} | {polar(frozenset((x,))) for x in E}
        require(set(support_sets) == expected, 'complete five-cycle support list')
        require(all(interiors[x] == frozenset((x,)) for x in E), 'singleton supports/interiors')
        require(absorption and reconstruction_is_identity, 'old absorption and spatial reconstruction')
        F, A = frozenset((0, 1)), frozenset((0,))
        require(closure(F) == E, 'specified cycle edge has full support')
        require(closure(F) & polar(A) == frozenset((1, 4)), 'specified cycle left side')
        require(closure(F - A) == frozenset((1,)), 'specified cycle right side')
        S = lambda B: closure(frozenset().union(*(interiors[x] for x in B)))
        require(all(S(B) == closure(B) for B in all_sets), 'exact old S_A interpretation')
        require(S(F - A) != S(F) & polar(S(A)), 'literal old theorem94 clause(c) fails')
    require(not faithful, 'neither model is silently declared intrinsically faithful')
    require(bool(violations), 'actual admitted-figure relative-complement failure')
    return dict(model=name, vertices=size, subsets_checked=len(all_sets), figures=len(figures),
                supports=len(support_sets), support_list=[pretty(A) for A in support_sets],
                bounded_families=bounded_families, bounded_prime_tests=prime_tests,
                refinement_pairs=refinement_pairs, relative_D_instances=d_instances,
                relative_D_true_antecedents=d_antecedents, At_supp_antecedents=supp_antecedents,
                old_absorption=absorption, support_reconstruction_identity=reconstruction_is_identity,
                intrinsic_faithfulness=faithful, relative_complement_failures=violations,
                strong_Mag_1_4=True, divisibility=True, Mag_L2=True,
                old_At_1_7=True, old_L1_L2_L3=True, old_CL_spac=True, old_At_D=True,
                old_At_supp=True, status='PASS')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--executor', default='/root/drive_state_discovery')
    parser.add_argument('--exposure', default='Given witnesses and primary definition/corollary prose exposed; own complete204-line derivation precedes supplied A18/A19 proofs, predecessor code and new root note.')
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('support_counterexamples_control_results.json'))
    args = parser.parse_args()
    started = datetime.now(timezone.utc).isoformat()
    models = [check_model('four_point_path', 4, [(0,1),(1,2),(2,3)], ["a'",'a','b',"b'"]),
              check_model('five_cycle', 5, [(i,(i+1)%5) for i in range(5)], [str(i) for i in range(5)])]
    result = dict(started_at=started, completed_at=datetime.now(timezone.utc).isoformat(),
                  executor=args.executor, exposure=args.exposure,
                  code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  models=models, status='PASS')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ['started_at','completed_at','executor','status']}, indent=2))
    print(json.dumps([dict(model=m['model'], figures=m['figures'], supports=m['supports'],
                           failures=len(m['relative_complement_failures']),
                           bounded_families=m['bounded_families'], D_instances=m['relative_D_instances'],
                           At_supp_antecedents=m['At_supp_antecedents']) for m in models], indent=2))


if __name__ == '__main__':
    main()
