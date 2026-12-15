#!/usr/bin/env python3
"""Exact source-aware controls retained from the complete-two derivation.

The source proof and the mathematical reconstruction were read/written
before these controls.  This is not a statement-only independent proof.
The calculations are the ones run in-session before the note's freeze.
"""

from itertools import product
from pathlib import Path
import json

import sympy as sp


def mm(a, b, modulus):
    return tuple(
        sum(a[2 * i + k] * b[2 * k + j] for k in range(2)) % modulus
        for i in range(2)
        for j in range(2)
    )


def inv(a, modulus):
    return (a[3] % modulus, -a[1] % modulus,
            -a[2] % modulus, a[0] % modulus)


def pw(a, exponent, modulus):
    result = (1, 0, 0, 1)
    for _ in range(exponent):
        result = mm(result, a, modulus)
    return result


def comm(a, b, modulus):
    return mm(mm(mm(a, b, modulus), inv(a, modulus), modulus),
              inv(b, modulus), modulus)


def main():
    result = {"exposure": "source-aware, after supplied proof",
              "polynomial_factorizations": []}
    x = sp.symbols("X")
    polynomials = [
        (2, 1 + x, 1 + x),
        (4, 1 + x**2 + x**3, 1 + x + x**2 + x**3),
        (8, 1 + x**4 + x**6 + x**7,
         1 + x + x**3 + x**4 + x**5 + x**6 + x**7),
    ]
    for n, a_n, unit in polynomials:
        remainder = sp.rem(a_n**2 + 1 - x**(2 * n - 1) * unit, x**n - 2)
        assert remainder == 0
        result["polynomial_factorizations"].append({
            "n": n, "a_n": str(a_n), "unit": str(unit),
            "valuation": 2 * n - 1, "remainder": str(remainder),
        })

    identity = (1, 0, 0, 1)
    u = (1, 1, 0, 1)
    lower = (1, 0, -1, 1)
    a = pw(u, 2, 16)
    b = pw(lower, 2, 16)
    c = comm(a, b, 16)
    assert c == (13, 8, 8, 5)
    assert mm(c, a, 16) == mm(a, c, 16)
    assert mm(c, b, 16) == mm(b, c, 16)
    assert pw(c, 2, 16) == (9, 0, 0, 9)
    assert pw(c, 4, 16) == identity
    result["modulo_16"] = {
        "commutator": c, "square": pw(c, 2, 16),
        "fourth_power": pw(c, 4, 16),
        "centralizes_both_generators": True,
    }

    u = tuple(t % 3 for t in u)
    lower = tuple(t % 3 for t in lower)
    s = mm(mm(u, lower, 3), u, 3)
    r = tuple(-t % 3 for t in mm(u, lower, 3))
    j = mm(mm(u, s, 3), inv(u, 3), 3)
    quaternion = {identity}
    todo = [identity]
    while todo:
        a = todo.pop()
        for b in (s, j):
            c = mm(a, b, 3)
            if c not in quaternion:
                quaternion.add(c)
                todo.append(c)
    sl2 = {
        t for t in product(range(3), repeat=4)
        if (t[0] * t[3] - t[1] * t[2]) % 3 == 1
    }
    assert len(quaternion) == 8
    assert len(sl2) == 24
    assert {
        mm(mm(u, a, 3), inv(u, 3), 3) for a in quaternion
    } == quaternion
    ell = {
        mm(a, pw(u, exponent, 3), 3): exponent
        for a in quaternion for exponent in range(3)
    }
    assert len(ell) == 24
    assert ell[lower] == 1
    assert ell[r] == 2
    assert all(
        ell[mm(a, b, 3)] == (ell[a] + ell[b]) % 3
        for a in sl2 for b in sl2
    )
    centralizer = {a for a in sl2 if mm(a, r, 3) == mm(r, a, 3)}
    claimed = {
        tuple(sign * t % 3 for t in pw(r, exponent, 3))
        for sign in (1, -1) for exponent in range(3)
    }
    assert centralizer == claimed
    result["modulo_3"] = {
        "sl2_order": len(sl2),
        "quaternion_order": len(quaternion),
        "quaternion_elements": sorted(quaternion),
        "quotient_homomorphism_pair_checks": len(sl2)**2,
        "centralizer_R_order": len(centralizer),
        "centralizer_R_elements": sorted(centralizer),
        "ell_U": ell[u], "ell_L": ell[lower], "ell_R": ell[r],
    }
    result["all_assertions_passed"] = True
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"output": str(output), "all_assertions_passed": True}))


if __name__ == "__main__":
    main()
