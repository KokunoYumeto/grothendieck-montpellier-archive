"""Definition-based controls for the corrected At-star representation.

Finite checks support, but do not replace, the arbitrary-set proof.
Written after the separate proof and root/supplied-proof comparison;
before reading the inherited literal-program bodies for these examples.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from datetime import datetime, timezone
from pathlib import Path


def subsets(items):
    seq = tuple(items)
    return [frozenset(c) for n in range(len(seq) + 1)
            for c in itertools.combinations(seq, n)]


def union(items):
    return frozenset().union(*items)


def support(phi):
    return union(phi)


def residual(phi, cell):
    return cell - union(c for c in phi if c < cell)


def least_containing(phi, point):
    candidates = [c for c in phi if point in c]
    least = [c for c in candidates if all(c <= d for d in candidates)]
    return least[0] if len(least) == 1 else None


def admissible(phi):
    return (all(c and residual(phi, c) for c in phi)
            and all(least_containing(phi, p) is not None
                    for p in support(phi)))


def principal(phi, cell):
    return frozenset(c for c in phi if c <= cell)


def ref_preorder(phi, psi):
    if not support(phi) <= support(psi):
        return False
    return all(not (least_containing(phi, p) <= least_containing(phi, q))
               or least_containing(psi, p) <= least_containing(psi, q)
               for p in support(phi) for q in support(phi))


def ref_residual(phi, psi):
    if not support(phi) <= support(psi):
        return False
    carrier = {}
    for cell in phi:
        targets = [d for d in psi if residual(phi, cell) <= residual(psi, d)]
        if len(targets) != 1:
            return False
        carrier[cell] = targets[0]
    return all(not c <= d or carrier[c] <= carrier[d] for c in phi for d in phi)


def conditions(points, atlas):
    global_family = union(atlas)
    occurrences = {a: [principal(phi, a) for phi in atlas if a in phi]
                   for a in global_family}
    canonical = {a: occurrences[a][0] for a in global_family}
    bounded = [fam for fam in subsets(atlas)
               if any(all(phi <= bound for phi in fam) for bound in atlas)]
    consistency = all(all(v == vals[0] for v in vals)
                      for vals in occurrences.values())
    membership = all(canonical[a] in atlas for a in global_family)
    condition3 = all(not a <= b or ref_residual(canonical[a], canonical[b])
                     for a in global_family for b in global_family)
    condition4 = all(
        not all(canonical[a] | canonical[b] in atlas for a in phi for b in psi)
        or phi | psi in atlas for phi in atlas for psi in atlas)
    separated = all(p == q or any((p in a) != (q in a) for a in global_family)
                    for p in points for q in points)
    return {
        '1_bounded_unions': frozenset() in atlas and all(union(fam) in atlas for fam in bounded),
        '2_consistency': consistency,
        '2_membership': membership,
        '3_ambient_refinement': condition3,
        '4_compatibility_detection': condition4,
        '5_admissible_separating_support': admissible(global_family)
            and support(global_family) == points and separated,
        'bounded_distinct_families': len(bounded),
    }


def join_in_poset(objects, le, family):
    bounds = [x for x in objects if all(le(a, x) for a in family)]
    least = [x for x in bounds if all(le(x, y) for y in bounds)]
    return least[0] if len(least) == 1 else None


def nonzero_irreducibles(objects, le, zero):
    return [x for x in objects if x != zero and all(
        join_in_poset(objects, le, fam) != x or x in fam
        for fam in subsets(objects))]


def run():
    checks = []

    def check(name, value):
        if not value:
            raise AssertionError(name)
        checks.append(name)

    points = frozenset(('a', 'b'))
    cells = [c for c in subsets(points) if c]
    figures = [phi for phi in subsets(cells) if admissible(phi)]
    check('seven ambient figures on two points', len(figures) == 7)
    for i, phi in enumerate(figures):
        for j, psi in enumerate(figures):
            check(f'ambient definitions agree {i},{j}',
                  ref_preorder(phi, psi) == ref_residual(phi, psi))
    a, b = frozenset(('a',)), points
    u = frozenset((a, b))
    empty = frozenset()
    h0 = frozenset((empty, u))
    hp = frozenset((empty, frozenset((a,)), u))
    c0, cp = conditions(points, h0), conditions(points, hp)
    for k in ('1_bounded_unions', '2_consistency', '3_ambient_refinement',
              '4_compatibility_detection', '5_admissible_separating_support'):
        check('shortened list: ' + k, c0[k])
    check('missing canonical membership', not c0['2_membership'])
    check('typed At-star3 unavailable at omitted principal', principal(u, a) not in h0)
    for k, v in cp.items():
        if isinstance(v, bool):
            check('corrected control: ' + k, v)
    check('literal atlas has one irreducible',
          len(nonzero_irreducibles(h0, lambda x, y: x <= y, empty)) == 1)
    check('corrected atlas has two irreducibles',
          len(nonzero_irreducibles(hp, lambda x, y: x <= y, empty)) == 2)
    global_cells = union(hp)
    point_cells = {p: least_containing(global_cells, p) for p in points}
    check('global least-cell map bijective', set(point_cells.values()) == set(global_cells)
          and len(set(point_cells.values())) == len(points))
    for cell in global_cells:
        check('canonical inverse recovers cell ' + ''.join(sorted(cell)),
              {point_cells[p] for p in cell} == {d for d in global_cells if d <= cell})
    ce = conditions(frozenset(), frozenset((empty,)))
    check('empty pair satisfies all five', all(v for v in ce.values()))

    objects = ('0', 'r', 's', 't', '1')
    atoms = frozenset(('r', 's', 't'))
    le = lambda x, y: x == y or x == '0' or y == '1'
    families = subsets(objects)
    joins = {fam: join_in_poset(objects, le, fam) for fam in families}
    check('M3 all32 joins exist', len(joins) == 32 and all(v is not None for v in joins.values()))
    check('M3 exact irreducibles', set(nonzero_irreducibles(objects, le, '0')) == set(atoms))
    deployment = {x: frozenset(a for a in atoms if le(a, x)) for x in objects}
    check('M3 all figures generated', all(joins[deployment[x]] == x for x in objects))
    compatible = lambda x, y: any(le(x, z) and le(y, z) for z in objects)
    check('M3 At3 all ordered pairs', all(
        compatible(x, y) == all(compatible(a, b) for a in deployment[x] for b in deployment[y])
        for x in objects for y in objects))
    check('M3 refinement partialorder', all(le(x, x) for x in objects)
          and all(not (le(x, y) and le(y, x)) or x == y for x in objects for y in objects)
          and all(not (le(x, y) and le(y, z)) or le(x, z)
                  for x in objects for y in objects for z in objects))
    check('M3 At4 all ordered pairs', all(
        le(x, y) == all(any(le(a, b) for b in deployment[y]) for a in deployment[x])
        for x in objects for y in objects))
    carriers = {}
    for a in atoms:
        for f in objects:
            if le(a, f):
                candidates = [b for b in deployment[f] if le(a, b)]
                least = [b for b in candidates if all(le(b, c) for c in candidates)]
                check(f'M3 At5 carrier {a},{f}', least == [a])
                carriers[a, f] = least[0]
    check('M3 At6', all(not (compatible(a, b) and le(a, b)) or le(a, b)
                       for a in atoms for b in atoms))
    rho = {(a, b) for a in atoms for b in atoms if le(a, b) and carriers[a, b] == b}
    check('M3 internal refinement equality', rho == {(a, a) for a in atoms})
    check('M3 At7', all((a, c) in rho for a, b in rho for bb, c in rho if bb == b))
    failures = [(a, sorted(fam)) for a in sorted(atoms) for fam in families
                if le(a, joins[fam]) and not any(le(a, x) for x in fam)]
    check('M3 bounded-prime failure', ('r', ['s', 't']) in failures)
    shadows = {a: frozenset(b for b in atoms if le(b, a)) for a in atoms}
    atlas = frozenset(frozenset(shadows[a] for a in deployment[f]) for f in objects)
    m3conditions = conditions(atoms, atlas)
    check('M3 forward image fails bounded unions', not m3conditions['1_bounded_unions'])
    check('M3 forward cells admissible', all(admissible(phi) for phi in atlas))
    check('M3 no missing-membership confusion', m3conditions['2_membership'])
    return {
        'status': 'PASS', 'assertions': len(checks), 'checks': checks,
        'ambient_figures': len(figures), 'ambient_refinement_pairs_compared': len(figures) ** 2,
        'shortened_atlas': c0, 'corrected_atlas': cp, 'empty_atlas': ce,
        'M3': {'figures': len(objects), 'distinct_join_families': len(families),
               'carrier_domains': len(carriers), 'refinement_pairs': sum(le(x,y) for x in objects for y in objects),
               'rho_pairs': len(rho), 'bounded_prime_failures': failures,
               'forward_conditions': m3conditions},
        'limits': 'Finite witnesses and definition controls only; no finite certificate for the arbitrary-set groupoid equivalence or infinite no-L1 example.'
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--executor', required=True)
    parser.add_argument('--exposure', required=True)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('atstar_control_results.json'))
    args = parser.parse_args()
    start = datetime.now(timezone.utc).isoformat()
    result = run()
    result.update({'executor': args.executor, 'exposure': args.exposure,
                   'started_utc': start, 'finished_utc': datetime.now(timezone.utc).isoformat(),
                   'program_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()})
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps({k: result[k] for k in ('status', 'assertions', 'started_utc', 'finished_utc')}))
