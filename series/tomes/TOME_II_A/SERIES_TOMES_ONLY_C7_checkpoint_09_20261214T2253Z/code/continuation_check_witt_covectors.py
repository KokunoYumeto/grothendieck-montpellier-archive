#!/usr/bin/env python3
"""Bounded definition controls for the independent WC01--08 derivation.

Integer Witt operations are recovered by triangular ghost recursion, not
copied from a source implementation. The F4 dual-number ring and length-two
Witt laws are implemented independently for the scheme-action counterexample.
These controls are not formal verification or a substitute for the proof.
"""
from __future__ import annotations

from datetime import datetime, timezone
from itertools import product
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def ghost(x, p):
    return tuple(
        sum(p**j * x[j] ** (p ** (m - j)) for j in range(m + 1))
        for m in range(len(x))
    )


def inverse_ghost(b, p):
    x = []
    for m, bm in enumerate(b):
        numerator = bm - sum(
            p**j * x[j] ** (p ** (m - j)) for j in range(m)
        )
        denominator = p**m
        assert numerator % denominator == 0, (p, b, m, numerator)
        x.append(numerator // denominator)
    return tuple(x)


def add_int(x, y, p):
    return inverse_ghost(tuple(a + b for a, b in zip(ghost(x, p), ghost(y, p))), p)


def mul_int(x, y, p):
    return inverse_ghost(tuple(a * b for a, b in zip(ghost(x, p), ghost(y, p))), p)


def scalar_int(c, x, p):
    return inverse_ghost(tuple(c * a for a in ghost(x, p)), p)


def subtract_int(x, y, p):
    return inverse_ghost(tuple(a - b for a, b in zip(ghost(x, p), ghost(y, p))), p)


def reduce_coords(x, modulus):
    return tuple(a % modulus for a in x)


def add_mod(x, y, p, modulus=None):
    return reduce_coords(add_int(x, y, p), p if modulus is None else modulus)


def shift(x):
    return (0,) + tuple(x)


def fixed_shift(x):
    return (0,) + tuple(x[:-1])


def coordinate_frobenius(x, p):
    return tuple(a**p for a in x)


def integer_and_prime_field_controls():
    cases = []
    for p, n in [(2, 4), (3, 3), (5, 2), (7, 2)]:
        vectors = list(product(range(p), repeat=n))
        fv_tests = 0
        t_addition_tests = 0
        for x in vectors:
            px = reduce_coords(scalar_int(p, x, p), p)
            vf = reduce_coords(fixed_shift(coordinate_frobenius(x, p)), p)
            assert px == vf
            fv_tests += 1
        for x in vectors:
            for y in vectors:
                lhs = add_mod(shift(x), shift(y), p)
                rhs = shift(add_mod(x, y, p))
                assert lhs == rhs
                t_addition_tests += 1
        h2_tests = 0
        wrong_h2_counterexamples = []
        ghost_false_positives = []
        for x1, x2 in product(range(-3, 4), repeat=2):
            x = (x1, x2)
            h = subtract_int(scalar_int(p, x, p),
                             fixed_shift(coordinate_frobenius(x, p)), p)
            corrected = p * x2 - p ** (p - 1) * x1**p
            printed = p * x2 - p ** (p - 1) * x1
            assert h[0] == p * x1 and h[1] == corrected
            assert all(a % p == 0 for a in h)
            h2_tests += 1
            if h[1] != printed and not wrong_h2_counterexamples:
                wrong_h2_counterexamples.append({
                    "input": list(x), "actual_h2": h[1], "printed_h2": printed
                })
        for a, b in product(range(p), repeat=2):
            fa, fb = (a, 0), (b, 0)
            fsum = ((a + b) % p, 0)
            sumf = add_mod(fa, fb, p)
            # The ghost homomorphism test must pass even when f fails.
            assert reduce_coords(ghost(fsum, p), p) == reduce_coords(ghost(sumf, p), p)
            if fsum != sumf and not ghost_false_positives:
                ghost_false_positives.append({
                    "a": a, "b": b,
                    "f_of_sum": list(fsum), "sum_of_f": list(sumf),
                    "common_ghosts": list(reduce_coords(ghost(fsum, p), p))
                })
        assert wrong_h2_counterexamples
        assert ghost_false_positives
        assert 2**p != 2  # F on W1 over Z fails additivity at (1,1).
        cases.append({
            "p": p, "length": n,
            "FV_equals_p_tests": fv_tests,
            "T_additivity_tests": t_addition_tests,
            "integral_h2_tests": h2_tests,
            "wrong_h2_rejected": wrong_h2_counterexamples,
            "unrestricted_ghost_detection_refuted": ghost_false_positives,
            "integral_coordinate_F_additivity_refuted": {"F(1+1)": 2**p, "F(1)+F(1)": 2},
        })
    return cases


# F4 = F2[a]/(a^2+a+1), encoded in two bits.
def f4_add(x, y):
    return x ^ y


def f4_mul(x, y):
    out = 0
    while y:
        if y & 1:
            out ^= x
        y >>= 1
        x <<= 1
        if x & 4:
            x ^= 7
    return out


def f4_pow(x, n):
    out = 1
    while n:
        if n & 1:
            out = f4_mul(out, x)
        x = f4_mul(x, x)
        n >>= 1
    return out


# A = F4[e]/(e^2), represented by (constant, coefficient_of_e).
AZERO = (0, 0)
AONE = (1, 0)
EPS = (0, 1)


def aadd(x, y):
    return (f4_add(x[0], y[0]), f4_add(x[1], y[1]))


def amul(x, y):
    return (f4_mul(x[0], y[0]),
            f4_add(f4_mul(x[0], y[1]), f4_mul(x[1], y[0])))


def apow(x, n):
    out = AONE
    while n:
        if n & 1:
            out = amul(out, x)
        x = amul(x, x)
        n >>= 1
    return out


# Length-two Witt laws for p=2, independently expanded from w0=x, w1=x^2+2y.
def wadd(x, y):
    return (aadd(x[0], y[0]),
            aadd(aadd(x[1], y[1]), amul(x[0], y[0])))


def wmul(x, y):
    return (amul(x[0], y[0]),
            aadd(amul(apow(x[0], 2), y[1]), amul(apow(y[0], 2), x[1])))


def wfrob(x):
    return tuple(apow(a, 2) for a in x)


def wzero():
    return (AZERO, AZERO)


def g(x):
    # 1+V(F^2-1); signs coincide in the last coordinate in characteristic 2.
    return (x[0], aadd(x[1], aadd(apow(x[0], 4), x[0])))


def rho(scalar, x):
    # sigma^{-1}=sigma on W2(F4).
    return wmul(wfrob(scalar), x)


def rho_prime(scalar, x):
    # g^{-1}=g on W2, since N^2=0 and the image of N is killed by 2.
    return g(rho(scalar, g(x)))


def finite_field_and_dual_number_controls():
    field = [(a, 0) for a in range(4)]
    algebra = list(product(range(4), repeat=2))
    field_witt = list(product(field, repeat=2))
    algebra_witt = list(product(algebra, repeat=2))
    assert f4_mul(2, 2) == 3 and f4_add(3, f4_add(2, 1)) == 0
    assert all(f4_pow(a, 4) == a for a in range(4))
    assert f4_pow(2, 2) != 2  # Residue Frobenius is a nonidentity automorphism.
    assert EPS != AZERO and apow(EPS, 2) == AZERO
    # C has injective T transitions; C' kills this nonzero W1 element in one step.
    t_of_eps = (AZERO, EPS)
    tf_of_eps = (AZERO, apow(EPS, 2))
    assert t_of_eps != wzero() and tf_of_eps == wzero()

    for x in algebra_witt:
        assert g(g(x)) == x
    g_add_tests = 0
    for x in algebra_witt:
        for y in algebra_witt:
            assert g(wadd(x, y)) == wadd(g(x), g(y))
            g_add_tests += 1

    agreement_tests = 0
    for scalar in field_witt:
        for x in field_witt:
            assert g(x) == x
            assert rho(scalar, x) == rho_prime(scalar, x)
            agreement_tests += 1

    controls = [
        (EPS, AZERO), (AONE, EPS), ((2, 1), (3, 2)),
        (AZERO, EPS), ((3, 3), (1, 2)),
    ]
    module_axiom_tests = 0
    for action in (rho, rho_prime):
        for a in field_witt:
            for b in field_witt:
                for x in controls:
                    assert action(wadd(a, b), x) == wadd(action(a, x), action(b, x))
                    assert action(wmul(a, b), x) == action(a, action(b, x))
                    module_axiom_tests += 2
        for x in controls:
            assert action((AONE, AZERO), x) == x

    teich_alpha = ((2, 0), AZERO)
    point = (EPS, AZERO)
    old = rho(teich_alpha, point)
    new = rho_prime(teich_alpha, point)
    assert old != new
    assert old[0] == new[0] and old[1] == AZERO and new[1] == EPS
    return {
        "base_field": "F4 = F2[a]/(a^2+a+1)",
        "test_algebra": "F4[e]/(e^2)",
        "g_inverse_points_checked": len(algebra_witt),
        "g_additivity_pairs_checked": g_add_tests,
        "actions_agree_on_all_F4_points_for_all_W2_F4_scalars": agreement_tests,
        "scalar_addition_and_multiplication_axiom_checks": module_axiom_tests,
        "unmarked_uniqueness_control": {
            "a": 2, "F(a)": f4_pow(2, 2), "nonidentity": True
        },
        "nonperfect_comparison_control": {
            "T(e)": t_of_eps, "TF(e)": tf_of_eps,
            "nonzero_in_C_but_zero_in_C_prime": True
        },
        "point_value_uniqueness_counterexample": {
            "scalar": teich_alpha, "point": point,
            "rho": old, "rho_prime": new,
            "different_second_coordinate": "e"
        },
    }


def main():
    result = {
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "worker": "/root/witt_covectors",
        "model": "GPT-6 Astra Pro (OpenAI)",
        "effort": "not independently exposed to this worker",
        "kind": "bounded computations from definitions, same-model worker",
        "human_expert_review": "none recorded",
        "integer_and_prime_field": integer_and_prime_field_controls(),
        "F4_dual_numbers": finite_field_and_dual_number_controls(),
        "limitations": [
            "Finite computations do not prove the universal polynomial identities.",
            "The symbolic statement-led derivation supplies the arbitrary-prime and arbitrary-length proofs.",
            "No existing proof or physical source was read before freezing that derivation.",
            "No formal proof assistant or human expert review is claimed."
        ],
    }
    doc = ROOT / "records/CONTINUATION_WITT_COVECTORS_BLIND.md"
    result["frozen_derivation_sha256"] = hashlib.sha256(doc.read_bytes()).hexdigest()
    result["program_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    target = ROOT / "checks/CONTINUATION_WITT_COVECTORS.json"
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "output": str(target),
        "prime_cases": len(result["integer_and_prime_field"]),
        "all_controls_passed": True,
        "g_additivity_pairs": result["F4_dual_numbers"]["g_additivity_pairs_checked"],
        "point_uniqueness_counterexample": True,
    }, indent=2))


if __name__ == "__main__":
    main()
