#!/usr/bin/env python3
"""Finite algebra controls; no GT membership or universal tame claim."""

from collections import deque
from pathlib import Path
import json


IDENTITY = (1, 0, 0, 1)


def matrix_mul(a, b, modulus):
    return tuple(
        sum(a[2 * i + k] * b[2 * k + j] for k in range(2)) % modulus
        for i in range(2)
        for j in range(2)
    )


def matrix_inverse(a, modulus):
    x, y, z, t = a
    assert (x * t - y * z) % modulus == 1
    return (t % modulus, -y % modulus, -z % modulus, x % modulus)


def matrix_power(a, n, modulus):
    result = IDENTITY
    while n:
        if n & 1:
            result = matrix_mul(result, a, modulus)
        a = matrix_mul(a, a, modulus)
        n >>= 1
    return result


def finite_interchange():
    # Explicit numerical realization of the supplied finite interchange.
    u8 = (1, 1, 0, 1)
    l8 = (1, 0, 7, 1)
    a = matrix_power(u8, 2, 8)
    l_squared = matrix_power(l8, 2, 8)
    r = tuple(-entry % 8 for entry in matrix_mul(u8, l8, 8))
    c = matrix_mul(
        matrix_mul(
            matrix_mul(a, l_squared, 8), matrix_inverse(a, 8), 8
        ),
        matrix_inverse(l_squared, 8),
        8,
    )
    assert c == (5, 0, 0, 5)
    assert c != IDENTITY and matrix_power(c, 2, 8) == IDENTITY
    assert matrix_power(r, 3, 8) == IDENTITY

    s3 = (0, 2, 1, 0)
    u3 = (1, 1, 0, 1)
    generators = [
        (a, s3),
        (r, u3),
        (matrix_inverse(a, 8), matrix_inverse(s3, 3)),
        (matrix_inverse(r, 8), matrix_inverse(u3, 3)),
    ]
    mapping = {IDENTITY: IDENTITY}
    queue = deque([IDENTITY])
    checked_edges = 0
    while queue:
        x = queue.popleft()
        y = mapping[x]
        for g, h in generators:
            xx = matrix_mul(x, g, 8)
            yy = matrix_mul(y, h, 3)
            if xx in mapping:
                assert mapping[xx] == yy
            else:
                mapping[xx] = yy
                queue.append(xx)
            checked_edges += 1

    image = set(mapping.values())
    sl2_f3 = {
        (a, b, c, d)
        for a in range(3)
        for b in range(3)
        for c in range(3)
        for d in range(3)
        if (a * d - b * c) % 3 == 1
    }
    assert image == sl2_f3
    assert mapping[c] == (2, 0, 0, 2)
    kernel_size = sum(value == IDENTITY for value in mapping.values())
    return {
        "domain_order": len(mapping),
        "image_order": len(image),
        "kernel_order": kernel_size,
        "generator_edges_checked": checked_edges,
        "commutator_mod_8": list(c),
        "commutator_image_mod_3": list(mapping[c]),
        "scope": (
            "The complete finite Cayley graph is checked for the explicit "
            "assignment U^2 -> S and R -> U. No assertion about GT membership."
        ),
    }


def norm(z, p, family):
    a, b = z
    return (a * a + b * b - (a * b if family == 3 else 0)) % p


def quadratic_mul(z, w, p, family):
    a, b = z
    c, d = w
    return (
        (a * c - b * d) % p,
        (a * d + b * c - (b * d if family == 3 else 0)) % p,
    )


def quadratic_power(z, n, p, family):
    result = (1, 0)
    while n:
        if n & 1:
            result = quadratic_mul(result, z, p, family)
        z = quadratic_mul(z, z, p, family)
        n >>= 1
    return result


def conjugate(z, p, family):
    a, b = z
    return ((a - b if family == 3 else a) % p, -b % p)


def residue_power_controls():
    primes = [5, 7, 11, 13, 17, 19, 23, 29, 31]
    rows = []
    total_elements = 0
    branch_counts = {"cubic_split": 0, "cubic_inert": 0,
                     "harmonic_split": 0, "harmonic_inert": 0}
    for p in primes:
        for family, exponent, discriminant, name in [
            (3, 3, -3, "cubic"),
            (4, 2, -4, "harmonic"),
        ]:
            legendre = pow(discriminant % p, (p - 1) // 2, p)
            assert legendre in [1, p - 1]
            chi = 1 if legendre == 1 else -1
            order = p - chi
            assert order % exponent == 0
            group = {
                (a, b)
                for a in range(p)
                for b in range(p)
                if norm((a, b), p, family) == 1
            }
            assert len(group) == order
            actual_power_image = {
                quadratic_power(z, exponent, p, family) for z in group
            }
            exponent_test = {
                z for z in group
                if quadratic_power(z, order // exponent, p, family) == (1, 0)
            }
            assert actual_power_image == exponent_test
            assert len(actual_power_image) == order // exponent
            for z in group:
                cz = conjugate(z, p, family)
                assert quadratic_mul(z, cz, p, family) == (1, 0)
                assert (z in exponent_test) == (cz in exponent_test)
            branch = "split" if chi == 1 else "inert"
            branch_counts[f"{name}_{branch}"] += 1
            rows.append({
                "prime": p,
                "family": name,
                "quadratic_character": chi,
                "branch": branch,
                "norm_one_order": order,
                "power": exponent,
                "power_image_order": len(actual_power_image),
                "residue_test_exponent": order // exponent,
            })
            total_elements += len(group)
    return {
        "groups_checked": len(rows),
        "norm_one_elements_checked": total_elements,
        "branch_counts": branch_counts,
        "cases": rows,
        "scope": (
            "Exact enumeration of finite quadratic residue algebras and "
            "independent comparison of power images with the stated exponent "
            "tests. No GT values were sampled and no universal tame truth is inferred."
        ),
    }


def main():
    result = {
        "status": "PASS",
        "model": "GPT-6 Astra (OpenAI), ChatGPT Pro mode",
        "finite_interchange": finite_interchange(),
        "residue_power_criteria": residue_power_controls(),
        "global_claims_certified_by_enumeration": False,
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "status": result["status"],
        "finite_interchange": result["finite_interchange"],
        "residue_groups": result["residue_power_criteria"]["groups_checked"],
        "residue_elements": result["residue_power_criteria"]["norm_one_elements_checked"],
        "branches": result["residue_power_criteria"]["branch_counts"],
        "output": str(output),
    }, indent=2))


if __name__ == "__main__":
    main()
