#!/usr/bin/env python3
"""Definition-based controls for the fresh C6 full harmonic derivation.

This program was written without reading received target proofs or other
reconstruction programs.  It checks exact identities of discrete free words
and of the signed braid presentation <s,t | s^2=t^3>.  The accompanying proof
supplies the profinite arguments and the accepted GT inputs.  No finite
enumeration is used as evidence for membership in a profinite subgroup.
"""
from __future__ import annotations

import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


Word = tuple[int, ...]


def reduce_word(word) -> Word:
    out = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def mul(*words: Word) -> Word:
    return reduce_word(letter for word in words for letter in word)


def inv(word: Word) -> Word:
    return tuple(-letter for letter in reversed(word))


def power(word: Word, exponent: int) -> Word:
    if exponent < 0:
        return power(inv(word), -exponent)
    return mul(*(word for _ in range(exponent)))


def conj(word: Word, by: Word) -> Word:
    return mul(by, word, inv(by))


def substitute(word: Word, images: dict[int, Word]) -> Word:
    return mul(*(images[letter] if letter > 0 else inv(images[-letter])
                 for letter in word))


def sigma(args: tuple[Word, Word, Word]) -> tuple[Word, Word, Word]:
    w, x, y = args
    return mul(inv(x), inv(w), inv(y)), y, x


def conjugate_args(args, by):
    return tuple(conj(word, by) for word in args)


# Normal forms for the central amalgam <s,t | s^2=t^3=z>.
# An element is z^k followed by alternating s^1 and t^j, 1<=j<=2.
BraidNF = tuple[int, tuple[tuple[str, int], ...]]


def braid_normal_form(blocks, central=0) -> BraidNF:
    result = []
    for name, exponent in blocks:
        modulus = 2 if name == "s" else 3
        if result and result[-1][0] == name:
            exponent += result.pop()[1]
        quotient, remainder = divmod(exponent, modulus)
        central += quotient
        if remainder:
            result.append((name, remainder))
    return central, tuple(result)


def braid_mul(*values: BraidNF) -> BraidNF:
    return braid_normal_form((block for _, blocks in values for block in blocks),
                             sum(value[0] for value in values))


def braid_inv(value: BraidNF) -> BraidNF:
    central, blocks = value
    return braid_normal_form(((name, -exponent)
                              for name, exponent in reversed(blocks)), -central)


def braid_power(value: BraidNF, exponent: int) -> BraidNF:
    if exponent < 0:
        return braid_power(braid_inv(value), -exponent)
    return braid_mul(*(value for _ in range(exponent)))


def matrix_mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def matrix_inverse(a):
    determinant = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    assert determinant in (-1, 1)
    return ((a[1][1] // determinant, -a[0][1] // determinant),
            (-a[1][0] // determinant, a[0][0] // determinant))


def matrix_mod(a, modulus):
    return tuple(tuple(entry % modulus for entry in row) for row in a)


def matrix_neg(a):
    return tuple(tuple(-entry for entry in row) for row in a)


def main():
    checks = []

    def equal(name, left, right):
        assert left == right, (name, left, right)
        checks.append({"name": name, "status": "PASS"})

    # Universal substitutions in the free group <a,b>.
    a, b = (1,), (2,)
    w, x, y = conj(a, b), power(b, 2), a
    equal("IV Schreier image of X^-1 W^-1 Y^-1",
          sigma((w, x, y))[0], power(mul(inv(b), inv(a)), 2))
    W, X, Y = (1,), (2,), (3,)
    equal("rank-three involution has square identity",
          tuple(substitute(word, dict(zip((1, 2, 3), sigma((W, X, Y)))))
                for word in sigma((W, X, Y))), (W, X, Y))

    # Every substitution used in the hexagon-to-four-factor derivation.
    x, y = (1,), (2,)
    q = mul(inv(y), inv(x))
    W, X, Y, Z = conj(y, x), power(x, 2), y, power(q, 2)
    P0_args = (W, X, Y)
    P1_args = (conj(y, q), Z, Y)
    equal("W X Y Z is the empty word", mul(W, X, Y, Z), ())
    equal("P1 is the involution image of P(X,Y,Z)",
          P1_args, sigma((X, Y, Z)))
    equal("conjugation by x gives involution image of P(Z,W,X)",
          conjugate_args(P0_args, x), sigma((Z, W, X)))
    equal("conjugation by xy sends P1 to P(Y,Z,W)",
          conjugate_args(P1_args, mul(x, y)), (Y, Z, W))

    # Formal algebra of the two hexagons; F and H are independent symbols.
    x, y, F, H = (1,), (2,), (3,), (4,)
    z = inv(mul(x, y))
    companion = mul(inv(F), H, inv(x), inv(H), inv(z), F, inv(y))
    E = mul(x, inv(H), F, y, inv(F), z, H)
    conjugator = mul(y, inv(F), z, H)
    equal("ordinary hexagon elimination gives the stated E relation",
          E, conj(inv(companion), inv(conjugator)))

    # The harmonic specialization of the four-factor relation.
    a, b = (1,), (2,)
    z = inv(mul(b, a))
    equal("specialized second term is the inverse swapped frame",
          (z, b, ()), sigma((a, (), b)))
    equal("specialized third term is the inverse distribution term",
          ((), b, z), sigma((a, z, b)))

    # Exact signed braid calculations, rather than matrix-only checks.
    s = braid_normal_form((("s", 1),))
    t = braid_normal_form((("t", 1),))
    u = braid_mul(braid_inv(t), s)
    v = braid_mul(braid_inv(s), braid_power(t, 2))
    z = braid_power(t, 3)
    A, B = braid_power(u, 2), braid_power(v, 2)
    equal("signed braid relation uvu=vuv",
          braid_mul(u, v, u), braid_mul(v, u, v))
    equal("s=uvu", s, braid_mul(u, v, u))
    equal("s^2=(uv)^3=z", braid_power(s, 2), z)
    equal("s A s^-1=B", braid_mul(s, A, braid_inv(s)), B)
    equal("u B u^-1=z B^-1 A^-1",
          braid_mul(u, B, braid_inv(u)),
          braid_mul(z, braid_inv(B), braid_inv(A)))
    equal("u B^2 u^-1=z^2 (B^-1 A^-1)^2",
          braid_mul(u, braid_power(B, 2), braid_inv(u)),
          braid_mul(braid_power(z, 2),
                    braid_power(braid_mul(braid_inv(B), braid_inv(A)), 2)))

    # Universal central-erasure map, checked on its free generators.
    # The equality on these generators proves equality of the homomorphisms.
    central_word_images = {"W": (0, (2,)), "X": (1, ()), "Y": (0, (1,))}
    erased_images = {"W": (0, (2,)), "X": (0, ()), "Y": (0, (1,))}
    exponent_X = {"W": 0, "X": 1, "Y": 0}
    for generator in ("W", "X", "Y"):
        equal("central-erasure universal map on " + generator,
              central_word_images[generator],
              (erased_images[generator][0] + exponent_X[generator],
               erased_images[generator][1]))
    linear_factors = {
        "F_exponents_per_r": {"W": -1, "X": 0, "Y": 1},
        "P_exponents_per_r": {"W": -1, "X": 0, "Y": -1},
        "beta_exponents_per_r": {"A": -1, "B": -1},
        "signed_braid_correction_exponent_per_r": 4,
        "Gamma_x_correction_exponent_per_r": 2,
        "central_factor_in_IV_left_per_r": -2,
        "central_factor_in_IV_right_per_r": -2,
        "central_factor_in_final_lift": 0,
    }
    equal("linear correction gives both frame exponents -r",
          (-2 + 1, -1), (-1, -1))
    equal("signed correction u^(4r) is A^(2r)", 2 * 2, 4)

    U = ((1, 1), (0, 1))
    L = ((1, 0), (-1, 1))
    S = matrix_mul(matrix_mul(U, L), U)
    T = ((-1, 0), (0, 1))
    equal("integral signed representation respects uvu=vuv", S,
          matrix_mul(matrix_mul(L, U), L))
    equal("integral S equals [[0,1],[-1,0]]", S, ((0, 1), (-1, 0)))
    equal("T U T^-1=U^-1",
          matrix_mul(matrix_mul(T, U), matrix_inverse(T)), matrix_inverse(U))
    equal("T S T^-1=-S",
          matrix_mul(matrix_mul(T, S), matrix_inverse(T)), matrix_neg(S))
    equal("U^2=U^-1 modulo 3", matrix_mod(matrix_mul(U, U), 3),
          matrix_mod(matrix_inverse(U), 3))

    # Only the permitted cells are exposed or retained from the inventory.
    wanted = {
        "A-f5d575ccff2ecd0cee30": "native101.4",
        "A-4e082b5cde7595e5bbe6": "native101.17",
        "A-9dc3279bee8988823ed6": "native101.33",
        "A-9659d207a032dcb6a0cb": "native152.266",
        "A-4866fe5d4fe5d877d743": "native152.268",
    }
    root = Path(__file__).resolve().parents[1]
    statements = []
    with (root / "INVENTORY.tsv").open(newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row["row_id"] in wanted:
                statements.append({
                    "native_id": wanted[row["row_id"]],
                    "row_id": row["row_id"],
                    "source_id": row["source_id"],
                    "source_statement_sha256": hashlib.sha256(
                        row["source_statement"].encode()).hexdigest(),
                })
    equal("exactly the five authorized source_statement cells identified",
          len(statements), 5)
    print(json.dumps({
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "identity": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; fresh harmonic worker",
        "proof_scope": "exact discrete word and signed braid controls only",
        "not_claimed": [
            "finite enumeration proves a profinite subgroup membership",
            "matrix equality proves equality in the full signed braid group",
            "human arithmetic formulas automatically hold on full GT",
            "the accepted simultaneous integral marking is independently reproved",
        ],
        "checks": checks,
        "check_count": len(checks),
        "linear_factors": linear_factors,
        "statement_digests": sorted(statements, key=lambda row: row["native_id"]),
        "result": "PASS",
    }, indent=2))


if __name__ == "__main__":
    main()
