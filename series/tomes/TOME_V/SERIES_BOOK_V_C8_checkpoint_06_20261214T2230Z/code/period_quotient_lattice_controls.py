"""Finite controls for the quotient-isogeny obstruction, from subgroup sets.

This enumerates every cyclic subgroup and every invertible 2x2 matrix over
the listed residue rings. It does not replace the all-moduli proof or prove
the cardinality theorem. The implementation uses set images, not the proof's
three-generator reduction.
"""
from pathlib import Path
from itertools import product
from math import gcd
import datetime
import hashlib
import json


def action(a, v, n):
    return ((a[0]*v[0]+a[1]*v[1]) % n,
            (a[2]*v[0]+a[3]*v[1]) % n)


def image(a, subgroup, n):
    return frozenset(action(a, v, n) for v in subgroup)


def cyclic(v, n):
    return frozenset(((i*v[0]) % n, (i*v[1]) % n) for i in range(n))


def main():
    rows = []
    total = 0
    for n in (2, 3, 4, 5, 6, 7, 8, 9, 10, 12):
        subgroups = set(cyclic(v, n) for v in product(range(n), repeat=2))
        matrices = [a for a in product(range(n), repeat=4)
                    if gcd(a[0]*a[3]-a[1]*a[2], n) == 1]
        stabilizer = {a for a in matrices
                      if all(image(a, h, n) == h for h in subgroups)}
        scalars = {(u, 0, 0, u) for u in range(n) if gcd(u, n) == 1}
        assert stabilizer == scalars
        # An integral shear and its inverse transport every quotient lattice's
        # residue subgroup; recover the original subgroup by the inverse map.
        shear = (1, 2 % n, 0, 1)
        inverse = (1, (-2) % n, 0, 1)
        assert all(image(inverse, image(shear, h, n), n) == h for h in subgroups)
        rows.append({'modulus': n, 'cyclic_subgroups': len(subgroups),
                     'invertible_matrices': len(matrices),
                     'common_stabilizer': [list(a) for a in sorted(stabilizer)],
                     'scalar_units': len(scalars),
                     'integral_shear_inverse_check': True})
        total += len(matrices)

    # A deliberately incomplete axes-only test accepts this nonscalar unit.
    n = 5
    wrong = (1, 0, 0, 2)
    axes = [cyclic((1, 0), n), cyclic((0, 1), n)]
    diagonal = cyclic((1, 1), n)
    assert all(image(wrong, h, n) == h for h in axes)
    assert image(wrong, diagonal, n) != diagonal
    # In the descent construction, an additive integral isomorphism need not
    # preserve the product-algebra idempotents that identify a common block.
    e1, e2 = (1, 0), (0, 1)
    additive_shear = (1, 1, 0, 1)
    ae1 = action(additive_shear, e1, 101)
    ae2 = action(additive_shear, e2, 101)
    product_of_images = (ae1[0]*ae2[0], ae1[1]*ae2[1])
    assert product_of_images != (0, 0)
    result = {
        'completed_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope': 'Exact exhaustive finite residue-ring controls only; the general '
                 'quotient-lattice, field, transport and cardinal arguments are in the proof.',
        'matrices_tested': total, 'moduli': rows,
        'negative_control_axes_only': {'modulus': 5, 'matrix': wrong,
                                     'passes_axes': True, 'fails_diagonal': True},
        'negative_control_additive_descent': {'matrix': additive_shear,
                                              'images_product': product_of_images,
                                              'fails_product_algebra': True},
        'all_checks_passed': True,
    }
    destination = Path(__file__).resolve().parents[1] / 'records/work_in_progress/period_quotient_lattice_controls.json'
    destination.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'result': str(destination), 'matrices_tested': total,
                      'moduli': len(rows), 'all_checks_passed': True}))


if __name__ == '__main__':
    main()
