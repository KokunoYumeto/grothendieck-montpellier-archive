"""Exact finite controls, constructed directly from cellular definitions.

These computations test named proof steps. They are not formal verification
of the manifold, surgery, or germ-extension theorems.
"""
from fractions import Fraction as F
from itertools import product, combinations
from pathlib import Path
import datetime, hashlib, json, math

ROOT = Path(__file__).resolve().parents[1]


def rank_mod_two(columns, row_count):
    basis = {}
    for col in columns:
        v = sum((int(x) % 2) << i for i, x in enumerate(col))
        while v:
            i = v.bit_length() - 1
            if i in basis:
                v ^= basis[i]
            else:
                basis[i] = v
                break
    return len(basis)


def base_cells(kind, n=0, order=2):
    """Return cells and the integral cellular boundary on the given CW model."""
    if kind == 'lens3':
        cells = {('b', k): k for k in range(4)}
        boundary = {c: {} for c in cells}
        boundary[('b', 2)] = {('b', 1): order}
    elif kind == 'sphere3':
        cells = {('b', 0): 0, ('b', 3): 3}
        boundary = {c: {} for c in cells}
    elif kind == 'torus':
        cells = {('T',) + c: k for k in range(n + 1)
                 for c in combinations(range(n), k)}
        boundary = {c: {} for c in cells}
    else:
        raise ValueError(kind)
    return cells, boundary


def relative_cube_complex(kind, r, marking='all', n=0, order=2):
    """Form the full product cell boundary, then quotient marked cells.

    Each interval has vertices 0,1 and oriented edge 2 with d(2)=1-0.
    'all' marks any boundary face; 'bottom' marks the zero vertex of the
    first interval only. No suspension formula is used to build the complex.
    """
    bdeg, bd = base_cells(kind, n, order)
    deg = {}
    for b, z in product(bdeg, product(range(3), repeat=r)):
        if marking == 'all' and any(i != 2 for i in z):
            continue
        if marking == 'bottom' and z[0] == 0:
            continue
        deg[(b, z)] = bdeg[b] + sum(i == 2 for i in z)
    differential = {}
    for c in deg:
        b, z = c
        terms = {}
        for a, coeff in bd[b].items():
            if (a, z) in deg:
                terms[(a, z)] = terms.get((a, z), 0) + coeff
        for j, v in enumerate(z):
            if v != 2:
                continue
            sign = (-1) ** (bdeg[b] + sum(i == 2 for i in z[:j]))
            for endpoint, coeff in [(1, 1), (0, -1)]:
                zz = z[:j] + (endpoint,) + z[j + 1:]
                target = (b, zz)
                if target in deg:
                    terms[target] = terms.get(target, 0) + sign * coeff
        differential[c] = {a: k for a, k in terms.items() if k}
    for c, terms in differential.items():
        square = {}
        for a, k in terms.items():
            for b, ell in differential[a].items():
                square[b] = square.get(b, 0) + k * ell
        assert all(v == 0 for v in square.values())
    dim = max(deg.values(), default=0)
    groups = {k: [c for c in deg if deg[c] == k] for k in range(dim + 2)}
    ranks = {}
    for k in range(dim + 2):
        rows = groups.get(k - 1, [])
        cols = [[differential[c].get(a, 0) for a in rows] for c in groups[k]]
        ranks[k] = rank_mod_two(cols, len(rows))
    betti = {k: len(groups[k]) - ranks[k] - ranks.get(k + 1, 0)
             for k in range(dim + 1)}
    return betti, deg, differential


def permutation_multiply(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def inverse(a):
    return tuple(a.index(i) for i in range(len(a)))


def power(a, n):
    out = tuple(range(len(a)))
    for _ in range(n):
        out = permutation_multiply(out, a)
    return out


def main():
    out = {'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
           'who': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C3; root',
           'scope': 'Exact finite cellular, rational, and finite-group controls; no formal proof of the general topological results.'}
    cells = []
    for order in [2, 3, 4, 5, 6, 9]:
        full, _, _ = relative_cube_complex('lens3', 1, order=order)
        bottom, _, _ = relative_cube_complex('lens3', 1, 'bottom', order=order)
        two, _, _ = relative_cube_complex('lens3', 2, order=order)
        assert full[3] == (1 if order % 2 == 0 else 0)
        assert all(v == 0 for v in bottom.values())
        assert two[4] == full[3] and two[5] == 1
        cells.append({'lens_order': order, 'full_boundary_H3_mod2': full[3],
                      'bottom_only_betti': bottom, 'double_interval_H4_mod2': two[4],
                      'double_interval_top_mod2': two[5]})
    sphere, _, _ = relative_cube_complex('sphere3', 1)
    assert sphere[3] == 0 and sphere[4] == 1
    out['moving_end_cellular'] = cells
    out['sphere3_relative_betti'] = sphere
    out['expected_failed_boundary_control'] = {
        'RP3_full_boundary_H3': cells[0]['full_boundary_H3_mod2'],
        'RP3_bottom_only_H3': cells[0]['bottom_only_betti'][3],
        'reason': 'The inclusion of the bottom alone gives an acyclic relative complex, whereas fixing both ends gives H3=F2.'}

    tori = []
    for r in [1, 2, 3, 4]:
        betti, deg, diff = relative_cube_complex('torus', r, n=4)
        for k, v in betti.items():
            expected = math.comb(4, k-r) if 0 <= k-r <= 4 else 0
            assert v == expected
        tori.append({'intervals': r, 'H3_mod2': betti.get(3, 0),
                     'H4_mod2': betti.get(4, 0), 'betti': betti,
                     'all_relative_differentials_zero': all(not d for d in diff.values())})
    assert [x['H3_mod2'] for x in tori[:3]] == [6, 4, 1]
    assert [x['H4_mod2'] for x in tori[1:]] == [6, 4, 1]
    out['aspherical_torus_degree_controls'] = tori

    a = F(1, 5)
    def collar(t, s):
        return (1-2*a)*t+a*s if t <= s else t-a*s
    def uncollar(y, s):
        return (y-a*s)/(1-2*a) if y <= (1-a)*s else y+a*s
    total = 0
    for i, j in product(range(41), repeat=2):
        s, t = F(i, 40), F(j, 40)
        y = collar(t, s)
        assert a*s <= y <= 1-a*s
        assert uncollar(y, s) == t
        yy = a*s + (1-2*a*s)*t
        assert collar(uncollar(yy, s), s) == yy
        assert collar(0, s) == a*s and collar(1, s) == 1-a*s
        assert (1-2*a)*s+a*s == s-a*s
        total += 2
    out['joint_PL_collar'] = {'exact_inverse_checks': total,
                              'seam_and_two_end_faces_checked': True,
                              'a': str(a), 'bilinear_control_mixed_coefficient': str(-2*a)}

    def h(x):
        return x if abs(x) <= 1 else 2*x-(1 if x > 0 else -1)
    dilation = []
    for denominator in [2, 4, 8, 16, 32]:
        s = F(1, denominator)
        correct = h(s)/s
        wrong = s*h(1/s)
        assert correct == 1 and wrong == 2-s
        dilation.append({'s': str(s), 'correct_at_1': str(correct), 'reversed_at_1': str(wrong)})
    out['global_origin_germ_dilation'] = dilation

    x, y = (1, 0, 2), (0, 2, 1)
    delta1 = permutation_multiply(x, inverse(y))
    delta2 = permutation_multiply(power(x, 2), inverse(power(y, 2)))
    square = power(delta1, 2)
    assert delta2 != square
    assert permutation_multiply(x, y) != permutation_multiply(y, x)
    out['expected_failed_cross_commutation_control'] = {
        'x': x, 'y': y, 'delta_2': delta2, 'delta_1_squared': square,
        'explanation': 'The finite-word difference need not be a homomorphism without the cross-commutation proved in rho(H_D).'}

    ranges = []
    for sphere_n, maximum_i in [(3, 2), (4, 3)]:
        pairs = [(i, i+1) for i in range(maximum_i+1)]
        assert all(i < sphere_n and j < sphere_n+1 for i, j in pairs)
        ranges.append({'sphere': sphere_n, 'claimed_i': list(range(maximum_i+1)),
                       'source_and_target_degrees': pairs,
                       'first_unlicensed_target_degree': sphere_n+1})
    out['strict_PL_range_controls'] = ranges
    out['script_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    destination = ROOT/'records/C3_casson_controls'
    destination.mkdir(exist_ok=True)
    p = destination/'RESULTS.json'
    with p.open('x') as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(json.dumps({'path': str(p), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest(),
                      'utc': out['utc'], 'all_assertions_passed': True}, indent=2))


if __name__ == '__main__':
    main()
