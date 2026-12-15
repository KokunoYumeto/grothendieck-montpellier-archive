"""Construct the specified three-by-four actor monoid from its defining equation."""
from itertools import product
from pathlib import Path
import json

L = ((0, -1), (2, 1), (0, 1))


def augmentation(f):
    n = len(f)
    return tuple(tuple(int(f[j] == i) - int(f[0] == i)
                       for j in range(1, n)) for i in range(1, n))


def transpose(a):
    return tuple(zip(*a))


def matrix_product(a, b):
    return tuple(tuple(sum(a[i][h] * b[h][j] for h in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def compose(f, g):
    return tuple(f[g[i]] for i in range(len(g)))


def actor_product(x, y):
    return compose(x[0], y[0]), compose(y[1], x[1])


def main():
    actors = []
    for sigma in product(range(3), repeat=3):
        a = augmentation(sigma)
        for tau in product(range(4), repeat=4):
            if matrix_product(transpose(augmentation(tau)), L) == matrix_product(L, a):
                actors.append((sigma, tau))
    identity = (tuple(range(3)), tuple(range(4)))
    constants = [((i,) * 3, (j,) * 4) for i in range(3) for j in range(4)]
    ordered = [identity] + constants + sorted(set(actors) - {identity} - set(constants))
    assert set(ordered) == set(actors) and len(ordered) == 23
    index = {x: i for i, x in enumerate(ordered)}
    table = [[index[actor_product(x, y)] for y in ordered] for x in ordered]
    assert table[0] == list(range(23))
    assert [row[0] for row in table] == list(range(23))
    checked = 0
    for a, b, c in product(range(23), repeat=3):
        assert table[table[a][b]][c] == table[a][table[b][c]]
        checked += 1
    for i, j, h, ell in product(range(3), range(4), range(3), range(4)):
        assert table[1 + 4*i + j][1 + 4*h + ell] == 1 + 4*i + ell
    for m in range(23):
        for b in range(1, 13):
            assert 1 <= table[m][b] <= 12
            assert 1 <= table[b][m] <= 12
    target = Path(__file__).parent
    definition = {
        'row_labels': [0, 1, 2],
        'column_labels': [0, 1, 2, 3],
        'L': L,
        'augmentation_matrix': 'For f on {0,...,r}, A_f[i,j] = [f(j)=i]-[f(0)=i], 1<=i,j<=r.',
        'actor_condition': 'transpose(A_tau) L = L A_sigma',
        'actor_product': '(sigma,tau)*(sigma2,tau2)=(sigma composed with sigma2,tau2 composed with tau)',
        'numbering': 'Identity at 0; constant pairs lexicographically at 1,...,12; other pairs lexicographically thereafter.',
        'actors': ordered,
        'multiplication_table': table,
    }
    (target / 'even_hopf23_definition.json').write_text(json.dumps(definition, indent=2) + '\n')
    summary = {
        'defining_pairs_examined': 3**3 * 4**4,
        'elements': len(ordered),
        'constant_band_elements': len(constants),
        'associativity_triples_checked': checked,
        'identity_checked': True,
        'rectangular_band_products_checked': 3*4*3*4,
        'two_sided_band_ideal_checked': True,
        'homology_or_homotopy_computed': False,
    }
    (target / 'enumeration_result.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
