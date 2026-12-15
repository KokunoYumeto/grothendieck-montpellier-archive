#!/usr/bin/env python3
"""Definition-based controls for the separate radical/CM intersection proof.

Finite affine group calculations and exact quotient-ring identities only.
The proof of the infinite joint commutator subgroup and the field degrees
is in C6_radical_CM_intersection_fresh.tex; this program does not replace it.
No target proof or other worker's script is read by this program.
"""

from collections import deque
from hashlib import sha256
from itertools import product
from math import gcd, lcm
from pathlib import Path
import json

import sympy as sp


PRIMES = (2, 3, 5, 7)


def parity(u, q):
    """Quadratic character of positive sqrt(q), for u == 1 mod 12."""
    assert u % 12 == 1
    if q == 2:
        return ((u * u - 1) // 8) % 2
    # u == 1 mod 4 removes the sign in the odd quadratic Gauss sum.
    return int(pow(u % q, (q - 1) // 2, q) != 1)


def finite_control(modulus):
    cyclotomic_modulus = lcm(modulus, 8, 12, 5, 28)
    units = tuple(u for u in range(cyclotomic_modulus)
                  if gcd(u, cyclotomic_modulus) == 1 and u % 12 == 1)
    identity = (1, (0,) * len(PRIMES))

    def multiply(left, right):
        u, t = left
        v, s = right
        return ((u * v) % cyclotomic_modulus,
                tuple((a + u * b) % modulus for a, b in zip(t, s)))

    def inverse(element):
        u, t = element
        v = pow(u, -1, cyclotomic_modulus)
        return (v, tuple((-v * a) % modulus for a in t))

    def commutator(left, right):
        result = multiply(multiply(multiply(left, right), inverse(left)),
                          inverse(right))
        assert result[0] == 1
        assert result[1] == tuple(
            ((1 - right[0]) * a + (left[0] - 1) * b) % modulus
            for a, b in zip(left[1], right[1]))
        return result[1]

    representatives = tuple((u, tuple(parity(u, q) for q in PRIMES))
                            for u in units)
    translations = tuple((1, tuple(2 if i == j else 0
                                   for i in range(len(PRIMES))))
                         for j in range(len(PRIMES)))

    generators = set()
    witnesses = {}
    for left in representatives:
        assert multiply(left, inverse(left)) == identity
        for right in representatives:
            vector = commutator(left, right)
            generators.add(vector)
            witnesses.setdefault(vector, [left, right])
        for right in translations:
            generators.add(commutator(left, right))

    # These are complete generators for this finite derived subgroup:
    # the translations generate its abelian normal subgroup and the
    # representatives cover the abelian quotient.  Scalar conjugation
    # preserves every additive subgroup of (Z/modulus)^4.
    generated = {(0,) * len(PRIMES)}
    queue = deque(generated)
    while queue:
        vector = queue.popleft()
        for generator in generators:
            candidate = tuple((a + b) % modulus
                              for a, b in zip(vector, generator))
            if candidate not in generated:
                generated.add(candidate)
                queue.append(candidate)

    coordinate_targets = [tuple(x for x in range(modulus)
                                if x % gcd(modulus, d) == 0)
                          for d in (24, 24, 12, 12)]
    expected = set(product(*coordinate_targets))
    assert generated == expected

    # A proper correlated subgroup has all the same one-coordinate
    # projections.  It must fail this joint comparison.
    correlated = {row for row in expected
                  if row[2] % 24 == row[3] % 24}
    assert correlated < expected
    for j in range(len(PRIMES)):
        assert {row[j] for row in correlated} == {
            row[j] for row in expected}
    assert (0, 0, 12, 0) in generated
    assert (0, 0, 12, 0) not in correlated

    raw = json.dumps(sorted(generated), separators=(",", ":")).encode()
    return {
        "radical_modulus": modulus,
        "cyclotomic_modulus": cyclotomic_modulus,
        "primes": PRIMES,
        "unit_count": len(units),
        "representative_pair_count": len(units) ** 2,
        "distinct_commutator_generators": len(generators),
        "derived_subgroup_order": len(generated),
        "predicted_product_order": len(expected),
        "correlated_negative_order": len(correlated),
        "coordinate_quotient_orders": [
            (modulus // 2) // len(values) for values in coordinate_targets],
        "joint_witness_5_not_7": witnesses.get((0, 0, 12, 0)),
        "derived_subgroup_sha256": sha256(raw).hexdigest(),
        "derived_subgroup": sorted(generated),
    }


def quotient_control(name, generators, relations, maps, expected_orders,
                     commute_pairs, base_elements, extra_relations):
    basis = sp.groebner(relations, *generators, order="lex", domain=sp.QQ)

    def normal(expression):
        return sp.expand(basis.reduce(sp.expand(expression))[1])

    def act(expression, mapping):
        return normal(expression.subs(mapping, simultaneous=True))

    def compose(left, right):
        return {x: act(right[x], left) for x in generators}

    identity = {x: x for x in generators}
    powers = {}
    records = {}
    for label, mapping in maps.items():
        for relation in relations:
            assert act(relation, mapping) == 0, (name, label, relation)
        for element in base_elements:
            assert normal(act(element, mapping) - element) == 0
        power = identity
        snapshots = [identity]
        order = None
        for exponent in range(1, expected_orders[label] + 1):
            power = compose(mapping, power)
            snapshots.append(power)
            if all(normal(power[x] - x) == 0 for x in generators):
                order = exponent
                break
        assert order == expected_orders[label], (name, label, order)
        powers[label] = snapshots
        records[label] = {
            "order": order,
            "images": {str(x): str(normal(mapping[x])) for x in generators},
        }

    for left, right in commute_pairs:
        ab = compose(maps[left], maps[right])
        ba = compose(maps[right], maps[left])
        assert all(normal(ab[x] - ba[x]) == 0 for x in generators)

    for left, a, right, b in extra_relations:
        assert all(normal(powers[left][a][x] - powers[right][b][x]) == 0
                   for x in generators)

    # Enumerate the automorphisms generated by the explicit maps.
    # The field-degree proofs remain separate mathematical input.
    def key(mapping):
        return tuple(str(normal(mapping[x])) for x in generators)

    seen = {key(identity)}
    queue = deque([identity])
    while queue:
        current = queue.popleft()
        for mapping in maps.values():
            nxt = compose(mapping, current)
            encoded = key(nxt)
            if encoded not in seen:
                seen.add(encoded)
                queue.append(nxt)

    return {
        "name": name,
        "defining_relations": [str(r) for r in relations],
        "fixed_base_elements": [str(x) for x in base_elements],
        "maps": records,
        "commuting_pairs": commute_pairs,
        "extra_power_relations": extra_relations,
        "generated_automorphism_count": len(seen),
    }


def field_controls():
    ii, a, ss, delta, c, b, gamma = sp.symbols("ii a s delta c b gamma")
    eighth_two = quotient_control(
        "Q(i, 2^(1/8)) / Q(i)", (a, ii),
        [a**8 - 2, ii**2 + 1],
        {"sigma": {a: (1 + ii) * a**5 / 2, ii: ii}},
        {"sigma": 8}, [], [ii], [])
    assert eighth_two["generated_automorphism_count"] == 8

    auxiliary_three = quotient_control(
        "Q(sqrt(-3), delta) / Q(sqrt(-3))", (delta, ss, ii),
        [delta**4 - 2 - ss, ss**2 - 3, ii**2 + 1],
        {
            "a": {delta: ii * delta, ss: ss, ii: ii},
            "b": {delta: delta**3 * (2 - ss), ss: -ss, ii: -ii},
        }, {"a": 4, "b": 2}, [("a", "b")], [ii * ss], [])
    assert auxiliary_three["generated_automorphism_count"] == 8

    multiplier = (1 - ii) * (c**2 - 1) / 2
    auxiliary_four = quotient_control(
        "Q(i, c, sqrt(2), gamma) / Q(i)", (gamma, b, c, ii),
        [gamma**2 - (c**3 + c) * b / 2,
         b**2 - 2, c**4 - 3, ii**2 + 1],
        {
            "sigma": {gamma: multiplier * gamma, b: b, c: ii * c, ii: ii},
            "tau": {gamma: ii * gamma, b: -b, c: c, ii: ii},
        }, {"sigma": 8, "tau": 4}, [("sigma", "tau")], [ii],
        [("sigma", 4, "tau", 2)])
    assert auxiliary_four["generated_automorphism_count"] == 16

    # The positive-root identity gamma/delta = 3^(1/8) is reduced
    # to gamma^2 = c * delta^2, delta^2 = (sqrt(3)+1)/sqrt(2).
    exact_identity_checks = {
        "eta_square": sp.rem((ss + 1)**2 - 2 * (2 + ss), ss**2 - 3, ss),
        "sigma_multiplier_norm": sp.rem(
            sp.expand((1 - ii)**2 * (ss - 1) * (-ss - 1) / 4 - ii),
            ss**2 - 3, ss),
    }
    exact_identity_checks["sigma_multiplier_norm"] = sp.rem(
        exact_identity_checks["sigma_multiplier_norm"], ii**2 + 1, ii)
    assert all(value == 0 for value in exact_identity_checks.values())
    return [eighth_two, auxiliary_three, auxiliary_four]


def main():
    result = {
        "scope": "Exact finite affine-group and quotient-ring controls; not a substitute for the infinite-field proof.",
        "finite_affine_controls": [finite_control(m) for m in (48, 72, 120)],
        "field_automorphism_controls": field_controls(),
        "all_assertions_passed": True,
        "sympy_version": sp.__version__,
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "all_assertions_passed": True,
        "finite_affine_controls": [
            {key: value for key, value in row.items()
             if key != "derived_subgroup"}
            for row in result["finite_affine_controls"]],
        "field_automorphism_counts": {
            row["name"]: row["generated_automorphism_count"]
            for row in result["field_automorphism_controls"]},
        "output": str(output),
    }, indent=2))


if __name__ == "__main__":
    main()
