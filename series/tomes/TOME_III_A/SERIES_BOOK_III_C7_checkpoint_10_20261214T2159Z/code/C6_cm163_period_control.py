"""Exact, source-aware coefficient check for native 101.108.

All arithmetic is in Z[X]/(X^163-1).  No numerical embeddings, inherited
program, external package, or precomputed coefficient array is used.
The target proof was read before this program was written; this is not
an independent target-unseen proof procedure.
"""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import math

P = 163
assert all(P % d for d in range(2, math.isqrt(P) + 1))


def one():
    return [1] + [0] * (P - 1)


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def mul(a, b):
    out = [0] * P
    aa = [(i, v) for i, v in enumerate(a) if v]
    bb = [(j, w) for j, w in enumerate(b) if w]
    for i, v in aa:
        for j, w in bb:
            out[(i + j) % P] += v * w
    return out


def monomial(a):
    out = [0] * P
    out[a % P] = 1
    return out


def period(indices):
    out = [0] * P
    for a in indices:
        out[a] += 1
    return out


def product_of_symmetric_binomials(exponents):
    out = one()
    totals = []
    for a in exponents:
        out = [out[(t - a) % P] + out[(t + a) % P]
               for t in range(P)]
        totals.append(sum(out))
    assert totals == [2 ** j for j in range(1, len(exponents) + 1)]
    return out, totals


def coset_coefficients(vector, cosets):
    values = [vector[0]]
    for coset in cosets:
        on_coset = {vector[a] for a in coset}
        assert len(on_coset) == 1
        values.append(next(iter(on_coset)))
    return values


order_two = next(n for n in range(1, P) if pow(2, n, P) == 1)
order_eight = next(n for n in range(1, P) if pow(8, n, P) == 1)
assert order_two == 162 and order_eight == 54
assert pow(8, 27, P) == P - 1
powers = [pow(8, j, P) for j in range(27)]
h0 = {pow(8, j, P) for j in range(54)}
assert h0 == set(powers) | {(-a) % P for a in powers}
cosets = [{pow(2, i, P) * a % P for a in h0} for i in range(3)]
assert all(len(c) == 54 for c in cosets)
assert set.union(*cosets) == set(range(1, P))
assert all(not (cosets[i] & cosets[j])
           for i in range(3) for j in range(i))
periods = [period(c) for c in cosets]

period_table = {}
for i, j in [(0, 0), (1, 1), (0, 1)]:
    vector = mul(periods[i], periods[j])
    period_table[f"{i},{j}"] = {
        "coefficients_at_zero_H0_H1_H2": coset_coefficients(vector, cosets),
        "complete_coefficient_vector": vector,
    }

assert period_table["0,0"]["coefficients_at_zero_H0_H1_H2"] == [54,20,17,16]
assert period_table["1,1"]["coefficients_at_zero_H0_H1_H2"] == [54,16,20,17]
assert period_table["0,1"]["coefficients_at_zero_H0_H1_H2"] == [0,17,16,21]

product_results = []
for i in range(3):
    exponents = [pow(2, i, P) * a % P for a in powers]
    prod, totals = product_of_symmetric_binomials(exponents)
    shifted_period = periods[(i + 1) % 3][:]
    shifted_period[0] += 5
    square = mul(shifted_period, shifted_period)
    certificate = add(prod, square)
    # A constant coefficient vector is a multiple of Phi_163(X).
    assert len(set(certificate)) == 1
    multiple = certificate[0]
    assert multiple == (2 ** 27 + 59 ** 2) // P == 823443
    assert sum(certificate) == P * multiple
    product_results.append({
        "i": i,
        "exponents": exponents,
        "product_coefficients_at_zero_H0_H1_H2":
            coset_coefficients(prod, cosets),
        "complete_product_vector": prod,
        "complete_square_vector": square,
        "coefficient_difference_multiple_of_Phi163": multiple,
        "all_163_coefficients_agree": True,
        "partial_product_augmentations": totals,
    })

assert product_results[0]["product_coefficients_at_zero_H0_H1_H2"] == [
    823364, 823427, 823413, 823426
]

# Explicit unit inverse, tested at a=1; its proof and Galois translates
# establish the formula for every nonzero a, without a norm assumption.
eta = 2
inverse_one_plus_eta = [0] * P
for r in range(81):
    inverse_one_plus_eta[(eta * (2 * r + 1)) % P] -= 1
unit_product = mul(add(one(), monomial(eta)), inverse_one_plus_eta)
unit_difference = [x - y for x, y in zip(unit_product, one())]
assert set(unit_difference) == {-1}

result = {
    "executed_utc": datetime.now(timezone.utc).isoformat(),
    "scope": "Native 101.108; exact source-aware integer coefficient audit",
    "prime": P,
    "order_of_2": order_two,
    "order_of_8": order_eight,
    "pow2_54": pow(2, 54, P),
    "pow2_81": pow(2, 81, P),
    "pow8_27": pow(8, 27, P),
    "first_27_powers_of_8": powers,
    "cosets": [sorted(c) for c in cosets],
    "period_table": period_table,
    "product_results": product_results,
    "explicit_unit_inverse_difference_multiple_of_Phi163": -1,
    "result": "PASS",
    "independence": "Target proof read first; no independent-procedure claim",
    "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
out = Path(__file__).with_suffix(".json")
out.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({
    k: result[k] for k in [
        "executed_utc", "scope", "order_of_2", "order_of_8",
        "pow2_54", "pow2_81", "pow8_27", "result", "program_sha256"
    ]
}, indent=2))
print("period table:", {
    k: v["coefficients_at_zero_H0_H1_H2"] for k, v in period_table.items()
})
print("three product coefficients:", [
    r["product_coefficients_at_zero_H0_H1_H2"] for r in product_results
])
print("three full Phi163 multiples:", [
    r["coefficient_difference_multiple_of_Phi163"] for r in product_results
])
