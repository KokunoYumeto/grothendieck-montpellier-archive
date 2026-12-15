#!/usr/bin/env python3
"""Definition-based finite controls for the gentle eighth-root argument.

No target proof or other program is read. All calculations use finite
matrix multiplication, group closure, and the displayed word definitions.
Actual arithmetic inputs remain outside the scope of this control.
"""

import json
from math import isqrt


def ident(d):
    return tuple(int(i == j) for i in range(d) for j in range(d))


def mul(a, b, modulus):
    d = isqrt(len(a))
    return tuple(
        sum(a[d * i + k] * b[d * k + j] for k in range(d)) % modulus
        for i in range(d)
        for j in range(d)
    )


def add(a, b, modulus):
    return tuple((x + y) % modulus for x, y in zip(a, b))


def scale(a, k, modulus):
    return tuple(k * x % modulus for x in a)


def elementary(d, i, j):
    return tuple(int(r == i and c == j) for r in range(d) for c in range(d))


def inv(a, modulus):
    d = isqrt(len(a))
    if d == 2:
        assert (a[0] * a[3] - a[1] * a[2]) % modulus == 1
        return (a[3] % modulus, -a[1] % modulus,
                -a[2] % modulus, a[0] % modulus)
    assert d == 4
    identity = ident(d)
    assert all(a[d * i + i] % modulus == 1 for i in range(d))
    assert all(a[d * i + j] % modulus == 0
               for i in range(d) for j in range(i))
    z = add(a, scale(identity, -1, modulus), modulus)
    answer, power = identity, identity
    for k in range(1, d):
        power = mul(power, z, modulus)
        answer = add(answer, scale(power, (-1) ** k, modulus), modulus)
    assert mul(a, answer, modulus) == identity
    return answer


def power(a, exponent, modulus):
    if exponent < 0:
        a = inv(a, modulus)
        exponent = -exponent
    answer = ident(isqrt(len(a)))
    while exponent:
        if exponent & 1:
            answer = mul(answer, a, modulus)
        a = mul(a, a, modulus)
        exponent //= 2
    return answer


def comm(a, b, modulus):
    return mul(mul(mul(a, b, modulus), inv(a, modulus), modulus),
               inv(b, modulus), modulus)


def generated(generators, modulus):
    d = isqrt(len(generators[0]))
    steps = list(generators) + [inv(g, modulus) for g in generators]
    answer, queue = {ident(d)}, [ident(d)]
    for current in queue:
        for step in steps:
            candidate = mul(current, step, modulus)
            if candidate not in answer:
                answer.add(candidate)
                queue.append(candidate)
    return answer


def ut4_centralizer_control():
    cases = 0
    for modulus in (2, 3, 4, 5, 8, 9, 16):
        identity = ident(4)
        a = add(identity, elementary(4, 0, 1), modulus)
        b = add(add(identity, elementary(4, 1, 2), modulus),
                elementary(4, 2, 3), modulus)
        k = comm(a, b, modulus)
        prescribed = add(
            add(identity, elementary(4, 0, 2), modulus),
            scale(elementary(4, 0, 3), -1, modulus), modulus)
        assert k == prescribed
        for coefficient in range(modulus):
            for central in range(modulus):
                z = add(identity, scale(elementary(4, 0, 3),
                                        central, modulus), modulus)
                w = mul(power(k, coefficient, modulus), z, modulus)
                actual = comm(w, b, modulus)
                expected = add(identity, scale(elementary(4, 0, 3),
                                               coefficient, modulus),
                               modulus)
                assert actual == expected
                assert (actual == identity) == (coefficient == 0)
                cases += 1
    return cases


def signed_mod16_control():
    modulus, identity = 16, ident(2)
    x, y = (1, 2, 0, 1), (1, 0, 14, 1)
    ell, s = (1, 0, 15, 1), (0, 1, 15, 0)
    k = comm(x, y, modulus)
    assert k == (13, 8, 8, 5)
    group = generated([x, y], modulus)
    assert len(group) == 256
    commutators = {comm(a, b, modulus) for a in group for b in group}
    assert commutators == {power(k, j, modulus) for j in range(4)}
    assert len(commutators) == 4
    triple_cases = 0
    for c in commutators:
        for a in group:
            assert comm(c, a, modulus) == identity
            triple_cases += 1
    allowed_unipotents = []
    for d in range(modulus):
        candidate = (1, d, 0, 1)
        if mul(candidate, ell, modulus) == mul(ell, candidate, modulus):
            allowed_unipotents.append(d)
    assert allowed_unipotents == [0]
    residues = {}
    for m in range(4):
        beta = mul(mul(power(x, -2 * m, modulus),
                       power(y, -2 * m, modulus), modulus),
                   power(k, -2 * m * m, modulus), modulus)
        expected_beta = ((1 + 8 * m * m) % modulus, -4 * m % modulus,
                         4 * m % modulus, (1 + 8 * m * m) % modulus)
        assert beta == expected_beta
        w = inv(beta, modulus)
        assert mul(w, s, modulus) == mul(s, w, modulus)
        assert w == ((1 + 8 * m * m) % modulus, 4 * m % modulus,
                     -4 * m % modulus, (1 + 8 * m * m) % modulus)
        residues[m] = w
    assert len(set(residues.values())) == 4
    for a in range(4):
        for b in range(4):
            assert mul(residues[a], residues[b], modulus) == residues[(a + b) % 4]
    for m, w in residues.items():
        assert (w[1] // 4) % 4 == m
        assert (w == identity) == (m == 0)
    return {
        "group_order": len(group),
        "all_pair_commutators": len(group) ** 2,
        "derived_subgroup_order": len(commutators),
        "third_commutator_cases": triple_cases,
        "upper_unipotent_candidates": modulus,
        "permitted_unipotent_parameters": allowed_unipotents,
        "residue_word_cases": len(residues),
        "character_product_cases": 16,
        "residues": {str(m): list(w) for m, w in residues.items()},
    }, k, residues


def norm_lifting_control(residues):
    coarse = {
        (a, b) for a in range(16) for b in range(16)
        if a % 4 == 1 and b % 4 == 0 and (a * a + b * b) % 16 == 1
    }
    lifted = {
        (a % 16, b % 16) for a in range(32) for b in range(32)
        if a % 4 == 1 and b % 4 == 0 and (a * a + b * b) % 32 == 1
    }
    assert len(coarse) == 8
    assert lifted == {(w[0], w[1]) for w in residues.values()}
    assert len(lifted) == 4
    return {"norm_equation_only_mod16": len(coarse),
            "residues_surviving_mod32": len(lifted)}


def adverse_controls(k):
    identity = ident(4)
    modulus = 5
    a = add(identity, elementary(4, 0, 1), modulus)
    b = add(add(identity, elementary(4, 1, 2), modulus),
            elementary(4, 2, 3), modulus)
    c = comm(a, b, modulus)
    noncentral = comm(c, b, modulus)
    assert noncentral != identity
    # The commutator is central in every class-two quotient, whereas this
    # finite class-three image detects that it does not centralize y.
    first = {
        "name": "class_two_centrality_is_not_a_true_centralizer",
        "modulus": modulus,
        "detected_third_commutator_entry_14": noncentral[3],
        "rejected": True,
    }
    # beta=[x,y] has zero abelian coordinates but a nontrivial signed q_16.
    assert k != ident(2)
    second = {
        "name": "zero_abelianization_does_not_force_beta_mod16_identity",
        "q16_commutator": list(k),
        "rejected": True,
    }
    # Every lift of (a,b)=(1,4) modulo 16 has norm 17 modulo 32.
    assert (1 * 1 + 4 * 4) % 16 == 1
    obstruction = {
        ((1 + 16 * a) ** 2 + (4 + 16 * b) ** 2) % 32
        for a in range(2) for b in range(2)
    }
    assert obstruction == {17}
    third = {
        "name": "norm_one_mod16_does_not_equal_integral_norm_one_image",
        "false_residue": [1, 4],
        "all_mod32_lift_norms": sorted(obstruction),
        "rejected": True,
    }
    return [first, second, third]


def main():
    ut4_cases = ut4_centralizer_control()
    signed, k, residues = signed_mod16_control()
    lifting = norm_lifting_control(residues)
    adverse = adverse_controls(k)
    report = {
        "status": "PASS",
        "scope": "Finite definition controls; accepted arithmetic interfaces are not tested.",
        "ut4_centralizer_extraction_cases": ut4_cases,
        "signed_mod16": signed,
        "norm_lifting": lifting,
        "adverse_cases": adverse,
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
