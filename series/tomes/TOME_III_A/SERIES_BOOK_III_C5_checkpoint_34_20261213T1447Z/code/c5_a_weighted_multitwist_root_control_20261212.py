"""Finite homology control from the intersection pairing, with no worker code.

This checks a concrete counterexample, not a general profinite theorem.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import hashlib
import json

IDENTITY = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'


def identity(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def multiply(a, b, p):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b))) % p
                       for j in range(len(b[0]))) for i in range(len(a)))


def transpose(a):
    return tuple(zip(*a))


def power(a, n, p):
    result = identity(len(a))
    for _ in range(n):
        result = multiply(result, a, p)
    return result


def transvection(curve, pairing, p):
    # Column-vector convention: z -> z + (curve^T J z) curve.
    form = tuple(sum(curve[k] * pairing[k][j] for k in range(len(curve)))
                 for j in range(len(curve)))
    return tuple(tuple((int(i == j) + curve[i] * form[j]) % p
                       for j in range(len(curve))) for i in range(len(curve)))


parser = argparse.ArgumentParser()
parser.add_argument('--output', type=Path, required=True)
args = parser.parse_args()
assert not args.output.exists()
pairing = ((0, 1, 0, 0), (-1, 0, 0, 0), (0, 0, 0, 1), (0, 0, -1, 0))
swap = ((0, 0, 1, 0), (0, 0, 0, 1), (1, 0, 0, 0), (0, 1, 0, 0))
first_curve, second_curve = (1, 0, 0, 0), (0, 0, 1, 0)
checks = []


def check(name, condition):
    assert condition, name
    checks.append(name)


p = 5
a = transvection(first_curve, pairing, p)
b = transvection(second_curve, pairing, p)
j5 = tuple(tuple(x % p for x in row) for row in pairing)
for name, matrix in [('first transvection', a), ('second transvection', b), ('handle swap', swap)]:
    check(name + ' preserves intersection', multiply(multiply(transpose(matrix), j5, p), matrix, p) == j5)
check('swap has order two', power(swap, 2, p) == identity(4))
check('swap exchanges first and second twist', multiply(multiply(swap, a, p), swap, p) == b)
check('twists commute', multiply(a, b, p) == multiply(b, a, p))
weighted = multiply(a, power(b, 2, p), p)
conjugate = multiply(multiply(swap, weighted, p), swap, p)
check('conjugate has interchanged weights', conjugate == multiply(power(a, 2, p), b, p))
full_group = {multiply(power(a, i, p), power(b, k, p), p) for i in range(p) for k in range(p)}
check('full twist image has rank two', len(full_group) == 25)
check('swap normalizes full twist image', {multiply(multiply(swap, t, p), swap, p) for t in full_group} == full_group)
equal = multiply(a, b, p)
check('equal-weight positive control centralizes', multiply(multiply(swap, equal, p), swap, p) == equal)
check('weighted cyclic image has order five', len({power(weighted, i, p) for i in range(p)}) == 5)

p2 = 2
a2 = transvection(first_curve, pairing, p2)
b2 = transvection(second_curve, pairing, p2)
powered_image = {identity(4), b2}
swapped_powered_image = {multiply(multiply(swap, t, p2), swap, p2) for t in powered_image}
check('powered subgroup image computed from its two generators', power(a2, 2, p2) == identity(4) and power(b2, 2, p2) == identity(4))
negative = {
    'unequal multitwist commutes with the swap': conjugate == weighted,
    'swap normalizes the unequal cyclic subgroup': conjugate in {power(weighted, i, p) for i in range(p)},
    'separately powered twist subgroup is invariant under the swap': swapped_powered_image == powered_image,
    'distinct handle twists become the same modulo two': a2 == b2,
}
assert not any(negative.values())
result = {'identity': IDENTITY, 'executed_at_utc': datetime.now(timezone.utc).isoformat(),
          'code_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          'method': 'Symplectic transvections derived from an explicit intersection pairing; finite group images modulo five and modulo two.',
          'positive_checks': checks, 'negative_controls': negative,
          'weighted_matrix_mod5': weighted, 'conjugated_matrix_mod5': conjugate,
          'worker_control_code_or_proof_read': False,
          'prior_exposure': 'Printed restricted-Magnus statement/proof and worker outcome messages; source-aware root derivation.',
          'scope': 'Concrete unequal-weight and unequal-ideal counterexamples, with an equal-weight positive control; no general profinite theorem certified by computation.'}
with args.output.open('x') as stream:
    stream.write(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
