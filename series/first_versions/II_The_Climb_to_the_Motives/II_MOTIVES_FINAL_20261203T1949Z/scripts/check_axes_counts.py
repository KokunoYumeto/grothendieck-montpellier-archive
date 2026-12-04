"""Independent exact-integer replay of the supplied Fermat-septic counts.

The source statement is the Axes manuscript, Theorem 12.1 and Corollary
13.2. This script uses no source-paper code and does not prove algebraicity.
It checks the character enumeration, constant terms, covariance, and
the restricted tensor-square count appearing in those statements.
"""
from collections import Counter
from itertools import product
from math import comb
from pathlib import Path
import json


def convolve(a, b):
    out = Counter()
    for x, nx in a.items():
        for y, ny in b.items():
            out[tuple(i + j for i, j in zip(x, y))] += nx * ny
    return out


def main():
    spectrum = Counter({(0, 0, 0): 1})
    characters = 0
    for a in product(range(1, 7), repeat=6):
        if sum(a) % 7:
            continue
        characters += 1
        weight = tuple(sum((s * x) % 7 for x in a) // 7 - 3 for s in (1, 2, 4))
        spectrum[weight] += 1
    scalar = Counter()
    for weight, multiplicity in spectrum.items():
        scalar[(sum(weight),)] += multiplicity
    covariance = [[sum(n * u[i] * u[j] for u, n in spectrum.items())
                   for j in range(3)] for i in range(3)]
    a_power, t_power = Counter({(0, 0, 0): 1}), Counter({(0,): 1})
    counts = []
    for n in range(1, 4):
        a_power, t_power = convolve(a_power, spectrum), convolve(t_power, scalar)
        counts.append({'n': n, 'A_n': a_power[(0, 0, 0)], 'T_n': t_power[(0,)]})
    selected = Counter({u: n for u, n in spectrum.items() if sum(u) == 0})
    restricted_square = sum(n * selected[tuple(-v for v in u)] for u, n in selected.items())
    report = {
        'character_count': characters,
        'total_middle_rank': sum(spectrum.values()),
        'scalar_coefficients_minus3_to3': [scalar[(i,)] for i in range(-3, 4)],
        'covariance_numerator': covariance,
        'tensor_counts': counts,
        'fixed_T_tensor_T_specialization_rank': restricted_square,
        'T_tensor_T_rank': sum(selected.values()) ** 2,
        'ordinary_sixfold_primitive_algebraic_rank': comb(6, 3) ** 2 - comb(6, 2) ** 2,
        'supersingular_sixfold_primitive_algebraic_rank': comb(12, 6) - comb(12, 4),
        'scope': 'Integer character and linear-algebra counts only; no algebraicity or geometric existence test.'
    }
    assert characters == 6666
    assert report['scalar_coefficients_minus3_to3'] == [108, 630, 1485, 2221, 1485, 630, 108]
    assert covariance == [[2370, 474, 474], [474, 2370, 474], [474, 474, 2370]]
    assert counts == [
        {'n': 1, 'A_n': 1861, 'T_n': 2221},
        {'n': 2, 'A_n': 5149687, 'T_n': 10160419},
        {'n': 3, 'A_n': 18633305359, 'T_n': 55335415375}]
    assert restricted_square == 3484921
    assert report['T_tensor_T_rank'] == 4932841
    assert report['ordinary_sixfold_primitive_algebraic_rank'] == 175
    assert report['supersingular_sixfold_primitive_algebraic_rank'] == 429
    report['outcome'] = 'all asserted counts passed'
    target = Path(__file__).resolve().parents[1] / 'audit' / 'axes_count_check.json'
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
