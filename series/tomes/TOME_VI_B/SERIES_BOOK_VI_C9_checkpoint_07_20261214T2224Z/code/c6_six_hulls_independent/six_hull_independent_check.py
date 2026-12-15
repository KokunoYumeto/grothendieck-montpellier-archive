#!/usr/bin/env python3
"""Statement-only check of the six supplied hulls, with at most five extra actors.

Reads only the two neutral definition JSON files. No project checker is imported.
The normalized contracted bar complex is constructed from its defining formula.
All rational ranks use exact integer elimination; binary ranks use bit vectors.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, gcd
from pathlib import Path
import json


PERMS = list(permutations(range(4)))
INV = [tuple(p.index(i) for i in range(4)) for p in PERMS]
ID = tuple(range(4))


def actor(x):
    return tuple(x[0]), tuple(x[1])


def compose(x, y):
    s, t = x
    a, b = y
    return tuple(s[a[i]] for i in range(4)), tuple(b[t[i]] for i in range(4))


def aug(f):
    return tuple(tuple(int(f[j + 1] == i + 1) - int(f[0] == i + 1)
                       for j in range(3)) for i in range(3))


def multiply(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))


def transpose(a):
    return tuple(zip(*a))


def encode(f):
    return sum(f[i] * 4 ** i for i in range(4))


@lru_cache(None)
def transforms(x):
    s, t = x
    sp = [encode(tuple(p[s[q[i]]] for i in range(4)))
          for p, q in zip(PERMS, INV)]
    tp = [encode(tuple(p[t[q[i]]] for i in range(4)))
          for p, q in zip(PERMS, INV)]
    return tuple(sp[i] * 256 + tp[j] for i in range(24) for j in range(24)) + \
        tuple(tp[i] * 256 + sp[j] for i in range(24) for j in range(24))


@lru_cache(None)
def canonical(xs):
    ts = [transforms(x) for x in xs]
    return min(tuple(sorted(t[i] for t in ts)) for i in range(1152))


def rank_q(cols):
    """Exact column rank over Q, using primitive integer elimination."""
    basis = {}
    for col in cols:
        v = {i: int(c) for i, c in col.items() if c}
        while v:
            p = max(v)
            if p not in basis:
                g = 0
                for c in v.values():
                    g = gcd(g, abs(c))
                if v[p] < 0:
                    g = -g
                basis[p] = {i: c // g for i, c in v.items()}
                break
            b = basis[p]
            g = gcd(abs(v[p]), abs(b[p]))
            a, c = b[p] // g, v[p] // g
            v = {i: a * z for i, z in v.items()}
            for i, z in b.items():
                v[i] = v.get(i, 0) - c * z
                if not v[i]:
                    del v[i]
            if v:
                g = 0
                for z in v.values():
                    g = gcd(g, abs(z))
                if g > 1:
                    v = {i: z // g for i, z in v.items()}
    return len(basis)


def rank_mod(cols, prime):
    if prime == 2:
        basis = {}
        for col in cols:
            v = sum(1 << i for i, c in col.items() if c % 2)
            while v:
                p = v.bit_length() - 1
                if p not in basis:
                    basis[p] = v
                    break
                v ^= basis[p]
        return len(basis)
    basis = {}
    for col in cols:
        v = {i: c % prime for i, c in col.items() if c % prime}
        while v:
            p = max(v)
            if p not in basis:
                inv = pow(v[p], -1, prime)
                basis[p] = {i: c * inv % prime for i, c in v.items()}
                break
            b = basis[p]
            c = v[p]
            for i, z in b.items():
                value = (v.get(i, 0) - c * z) % prime
                if value:
                    v[i] = value
                else:
                    v.pop(i, None)
    return len(basis)


def add(d, i, c):
    if c:
        d[i] = d.get(i, 0) + c
        if not d[i]:
            del d[i]


def bar_columns(xs, table, degree):
    """C_n = V tensor N^tensor(n) tensor U; all bases integral."""
    k = len(xs)
    if not k:
        return []
    row = [aug(x[0]) for x in xs]
    col = [aug(x[1]) for x in xs]
    lookup = {x: i for i, x in enumerate(xs)}
    products = [[lookup.get(compose(a, b)) for b in xs] for a in xs]
    words = list(product(range(k), repeat=degree - 1))
    target_words = {w: i for i, w in enumerate(words)}

    def index(j, word, i):
        return (target_words[word] * 3 + j) * 3 + i

    cols = []
    for word in product(range(k), repeat=degree):
        for j in range(3):
            for i in range(3):
                d = {}
                for h in range(3):
                    add(d, index(h, word[1:], i), col[word[0]][h][j])
                for r in range(degree - 1):
                    c = products[word[r]][word[r + 1]]
                    if c is not None:
                        w = word[:r] + (c,) + word[r + 2:]
                        add(d, index(j, w, i), (-1) ** (r + 1))
                for h in range(3):
                    add(d, index(j, word[:-1], h),
                        (-1) ** degree * row[word[-1]][h][i])
                cols.append(d)
    return cols


def check_complex(left, right):
    """Confirm adjacent differentials compose to zero over Z."""
    for col in right:
        image = {}
        for j, c in col.items():
            for i, d in left[j].items():
                add(image, i, c * d)
        assert not image


def alpha(form, x, y):
    j, i = x[1][0], y[0][0]
    return form[j - 1][i - 1] if i and j else 0


def local_cyclic(a, actors, table, forms):
    seen, powers = {}, []
    x = 0
    while x not in seen:
        seen[x] = len(powers)
        powers.append(x)
        x = table[x][a]
    start, period = seen[x], len(powers) - seen[x]

    def pwr(n):
        return powers[n] if n < len(powers) else powers[start + (n - start) % period]

    n = ((start + period - 1) // period) * period
    e, g = pwr(n), pwr(n + 1)
    group = [e]
    for _ in range(1, period):
        group.append(table[group[-1]][g])
    assert table[group[-1]][g] == e
    assert len(set(group)) == period
    assert all(table[e][h] == table[h][e] == h for h in group)
    residues = [sum(alpha(f, actors[h], actors[g]) for h in group) % period
                for f in forms]
    return dict(preperiod=start, period=period, identity=e, generator=g,
                residues=residues)


def validate(obj, forms=True):
    xs = [actor(x) for x in obj['actors']]
    table = obj['multiplication']
    assert xs[0] == (ID, ID)
    assert len(set(xs)) == len(xs)
    assert xs[1:17] == [(tuple([i] * 4), tuple([j] * 4))
                       for i in range(4) for j in range(4)]
    assert len(table) == len(xs) and all(len(r) == len(xs) for r in table)
    for i, x in enumerate(xs):
        for j, y in enumerate(xs):
            assert xs[table[i][j]] == compose(x, y)
    for i in range(1, 17):
        for j in range(len(xs)):
            assert 1 <= table[i][j] <= 16
            assert 1 <= table[j][i] <= 16
    if forms:
        for x in xs:
            for f in obj['forms']:
                f = tuple(map(tuple, f))
                assert multiply(transpose(aug(x[1])), f) == multiply(f, aug(x[0]))
    return xs, table


def census(obj):
    name = obj['name']
    xs, table = validate(obj)
    cyclic = [local_cyclic(i, xs, table, obj['forms']) for i in range(len(xs))]
    allowed = [i for i in range(17, len(xs)) if not any(cyclic[i]['residues'])]
    deleted = [i for i in range(17, len(xs)) if any(cyclic[i]['residues'])]
    eligible, closed_hist, dimension_hist = [], Counter(), Counter()
    tested = 0
    for k in range(min(5, len(allowed)) + 1):
        for sub in combinations(allowed, k):
            tested += 1
            chosen = set(sub)
            if any(table[i][j] >= 17 and table[i][j] not in chosen for i in sub for j in sub):
                continue
            closed_hist[17 + k] += 1
            ex = tuple(xs[i] for i in sub)
            r = rank_q(bar_columns(ex, None, 1))
            b2 = 9 - r
            dimension_hist[b2] += 1
            assert b2 >= 2
            if b2 == 2:
                eligible.append(sub)
    orbit_dict = defaultdict(list)
    for sub in eligible:
        key = canonical(tuple(sorted(xs[i] for i in sub)))
        orbit_dict[key].append(sub)
    orbits = [dict(representative=list(min(v)), size=len(v), key=list(k))
              for k, v in sorted(orbit_dict.items())]
    return dict(name=name, order=len(xs), candidate_bound_before_deletion=sum(
        comb(len(xs) - 17, k) for k in range(min(5, len(xs) - 17) + 1)),
        tested_subsets=tested, allowed=allowed, deleted=deleted,
        cyclic_obstructions={str(i): cyclic[i] for i in deleted},
        closed_order_histogram=dict(sorted(closed_hist.items())),
        rational_b2_histogram=dict(sorted(dimension_hist.items())),
        eligible_count=len(eligible), orbit_count=len(orbits),
        eligible_order_histogram=dict(sorted(Counter(17 + len(s) for s in eligible).items())),
        orbit_order_histogram=dict(sorted(Counter(17 + len(o['representative']) for o in orbits).items())),
        eligible_masks=[sum(1 << (i - 17) for i in sub) for sub in eligible],
        orbits=orbits)


def homology(obj, record, image_keys):
    actors = [actor(x) for x in obj['actors']]
    positive = []
    gate = Counter()
    for count, orbit in enumerate(record['orbits'], 1):
        xs = tuple(actors[i] for i in orbit['representative'])
        k = len(xs)
        d1 = bar_columns(xs, None, 1)
        d2 = bar_columns(xs, None, 2)
        d3 = bar_columns(xs, None, 3)
        check_complex(d1, d2)
        check_complex(d2, d3)
        rq1, rq2 = rank_q(d1), rank_q(d2)
        r21, r22, r23 = rank_mod(d1, 2), rank_mod(d2, 2), rank_mod(d3, 2)
        rational_b2, rational_b3 = 9 - rq1, 9 * k - rq1 - rq2
        binary = [9 - r21, 9 * k - r21 - r22, 9 * k * k - r22 - r23]
        assert rational_b2 == 2
        assert rational_b3 >= 0 and min(binary) >= 0
        orbit['rational_d1_d2_ranks'] = [rq1, rq2]
        orbit['rational_b2_b3'] = [rational_b2, rational_b3]
        orbit['binary_d1_d2_d3_ranks'] = [r21, r22, r23]
        orbit['binary_b2_b3_b4'] = binary
        is_image = tuple(orbit['key']) in image_keys
        if binary[0] == 2 and binary[1] == 0 and binary[2] > 0:
            positive.append(orbit['representative'])
        if is_image:
            rq3 = rank_q(d3)
            orbit['rational_d3_rank'] = rq3
            orbit['rational_b4'] = 9 * k * k - rq2 - rq3
            orbit['gate'] = 'designated_image'
        elif rational_b3:
            orbit['gate'] = 'positive_rational_H3'
        elif binary[2] == 0:
            orbit['gate'] = 'zero_H4_via_F2'
            orbit['rational_b4'] = 0
        else:
            for prime in [3, 5, 101]:
                a, b = rank_mod(d2, prime), rank_mod(d3, prime)
                if 9 * k * k - a - b == 0:
                    orbit['gate'] = f'zero_H4_via_F{prime}'
                    orbit['screening_ranks'] = [prime, a, b]
                    orbit['rational_b4'] = 0
                    break
            else:
                rq3 = rank_q(d3)
                orbit['rational_d3_rank'] = rq3
                orbit['rational_b4'] = 9 * k * k - rq2 - rq3
                orbit['gate'] = 'zero_H4_exact' if orbit['rational_b4'] == 0 \
                    else 'UNRESOLVED_COUNTEREXAMPLE'
        gate[orbit['gate']] += 1
        if count % 50 == 0:
            print(f"{record['name']}: homology {count}/{record['orbit_count']}", flush=True)
    record['binary_positive_profile_representatives'] = positive
    record['binary_positive_profile_count'] = len(positive)
    record['rational_gate_counts'] = dict(gate)


def image_check(obj):
    xs, table = validate(obj, forms=False)
    extra = tuple(xs[17:])
    restrictions = []
    for opposite in [False, True]:
        column_maps = [x[0 if opposite else 1] for x in xs if x == (ID, ID) or x in extra]
        preserved = []
        for pair in combinations(range(4), 2):
            if all(set(t[i] for i in pair).issubset(pair) for t in column_maps):
                nonconstant = [list(t) for t in column_maps if t[pair[0]] != t[pair[1]]]
                assert nonconstant == [list(ID)]
                preserved.append(list(pair))
        restrictions.append(dict(opposite=opposite, preserved_pairs=preserved,
                                 nonconstant_outside_profile_is_identity=True))
    return dict(name=obj['name'], order=len(xs),
                canonical_key=list(canonical(tuple(sorted(extra)))),
                outside_actors=[[list(s), list(t)] for s, t in extra],
                two_column_checks=restrictions)


def certify_saved_result(output):
    """Check the target assertions and certificate consistency, without new ranks."""
    expected = {
        'H137': (332, 168, 4), 'H169': (570, 157, 0),
        'H172': (708, 367, 0), 'H188': (332, 168, 4),
        'H222': (7, 4, 0), 'H225': (7, 4, 0),
    }
    image_keys = {tuple(x['canonical_key']) for x in output['images']}
    for h in output['hulls']:
        assert (h['eligible_count'], h['orbit_count'],
                h['binary_positive_profile_count']) == expected[h['name']]
        assert len(h['eligible_masks']) == len(set(h['eligible_masks'])) == h['eligible_count']
        assert len(h['orbits']) == h['orbit_count']
        assert sum(o['size'] for o in h['orbits']) == h['eligible_count']
        positive_keys = set()
        present_image_keys = set()
        for o in h['orbits']:
            q = len(o['representative'])
            assert q <= 5
            mask = sum(1 << (i - 17) for i in o['representative'])
            assert mask in h['eligible_masks']
            a, b = o['rational_d1_d2_ranks']
            assert o['rational_b2_b3'] == [9 - a, 9 * q - a - b]
            x, y, z = o['binary_d1_d2_d3_ranks']
            assert o['binary_b2_b3_b4'] == [9 - x, 9 * q - x - y, 9 * q * q - y - z]
            key = tuple(o['key'])
            binary = o['binary_b2_b3_b4']
            if binary[0] == 2 and binary[1] == 0 and binary[2] > 0:
                positive_keys.add(key)
                assert q == 3
            if key in image_keys:
                present_image_keys.add(key)
                assert o['rational_b2_b3'] == [2, 0]
                assert o['rational_b4'] == 1
                assert binary == [2, 0, 1]
                assert a == 7 and b == 20 and o['rational_d3_rank'] == 60
            else:
                assert o['rational_b2_b3'][1] > 0 or binary[2] == 0
        assert positive_keys == present_image_keys
    print('All saved rank certificates, both target census assertions, and the rational gate verified.',
          flush=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--definitions', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--stage', choices=['census', 'homology', 'all', 'verify'], default='all')
    args = p.parse_args()
    hulls = json.loads((args.definitions / 'six_rank_two_hulls_neutral_definition.json').read_text())['hulls']
    images = json.loads((args.definitions / 'rank_two_eight_images_definition.json').read_text())['images']
    assert len(hulls) == 6 and len(images) == 8
    if args.stage in ['census', 'all']:
        output = dict(method='Independent exact construction from two neutral definitions',
                      orbit_actions=1152, maximum_extra_actors=5,
                      images=[image_check(x) for x in images], hulls=[])
        for h in hulls:
            result = census(h)
            output['hulls'].append(result)
            print(h['name'], 'allowed', len(result['allowed']), 'tested', result['tested_subsets'],
                  'eligible', result['eligible_count'], 'orbits', result['orbit_count'], flush=True)
            args.output.write_text(json.dumps(output, separators=(',', ':')) + '\n')
    else:
        output = json.loads(args.output.read_text())
    if args.stage in ['homology', 'all']:
        keys = {tuple(x['canonical_key']) for x in output['images']}
        for h, result in zip(hulls, output['hulls']):
            homology(h, result, keys)
            print(h['name'], 'binary positive', result['binary_positive_profile_count'],
                  'rational gate', result['rational_gate_counts'], flush=True)
            args.output.write_text(json.dumps(output, separators=(',', ':')) + '\n')
    if args.stage != 'census':
        certify_saved_result(output)
    print('Saved', args.output, flush=True)


if __name__ == '__main__':
    main()
