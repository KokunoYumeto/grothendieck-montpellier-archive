#!/usr/bin/env python3
"""Definition-based controls for the statement-led gentle parity proof.

Words use 1=x, -1=x^-1, 2=y, -2=y^-1.  No target or project proof file
is read.  Finite-word substitutions below are algebraic cover controls,
not assertions of gentle-group membership or profinite invertibility.
The universal symmetry, peripheral theorem, and arithmetic calibration
remain accepted inputs.
"""

from math import gcd


def inverse(word):
    return tuple(-letter for letter in reversed(word))


def power(word, exponent):
    if exponent < 0:
        return inverse(word) * (-exponent)
    return word * exponent


def xp(exponent):
    return power((1,), exponent)


def yp(exponent):
    return power((2,), exponent)


def commutator(u, v):
    return u + v + inverse(u) + inverse(v)


def exponent_sums(word):
    return (
        sum(1 if t == 1 else -1 if t == -1 else 0 for t in word),
        sum(1 if t == 2 else -1 if t == -2 else 0 for t in word),
    )


def schreier_ab(word, n):
    """Traverse the positive x-Schreier transversal, without using parity."""
    if n < 1:
        raise ValueError("Cover degree must be positive")
    residue = 0
    x_coefficient = 0
    y_coefficients = [0] * n
    for letter in word:
        if letter == 1:
            if residue == n - 1:
                x_coefficient += 1
            residue = (residue + 1) % n
        elif letter == -1:
            if residue == 0:
                x_coefficient -= 1
            residue = (residue - 1) % n
        elif letter == 2:
            y_coefficients[residue] += 1
        elif letter == -2:
            y_coefficients[residue] -= 1
        else:
            raise ValueError("Unknown free-group letter")
    if residue:
        raise ValueError("Word is not in this cyclic-cover subgroup")
    return x_coefficient, tuple(y_coefficients)


def rho_ihara(word, d):
    return -schreier_ab(word, d)[1][0]


def substitute(word, multiplier, conjugator):
    """x -> x^k, y -> f^-1 y^k f, at the literal finite-word level."""
    image_x = xp(multiplier)
    image_y = inverse(conjugator) + yp(multiplier) + conjugator
    images = {
        1: image_x,
        -1: inverse(image_x),
        2: image_y,
        -2: inverse(image_y),
    }
    return tuple(letter for t in word for letter in images[t])


COUNTS = {
    "cover_transition_words": 0,
    "standard_basis_images": 0,
    "word_product_cocycle_cases": 0,
    "symmetric_commutator_words": 0,
    "odd_fixed_coefficient_cases": 0,
    "rejected_adverse_cases": 0,
}


SAMPLE_COMMUTATORS = tuple(
    commutator(xp(a), yp(b))
    for a in (-3, -1, 1, 2)
    for b in (-2, 1)
)


def check_cover_transitions():
    for d in range(1, 13):
        for r in (1, 2, 3):
            n = r * d
            # The last loop is in W_n but need not be in F'; the transition
            # is meant to hold for every word in W_n, not only commutators.
            general_loop = (
                xp(2 * n) + yp(3) + commutator(xp(n - 1), yp(2))
            )
            for word in SAMPLE_COMMUTATORS + (general_loop,):
                a_n, c_n = schreier_ab(word, n)
                a_d, c_d = schreier_ab(word, d)
                assert a_d == r * a_n
                assert c_d == tuple(
                    sum(c_n[q * d + s] for q in range(r))
                    for s in range(d)
                )
                COUNTS["cover_transition_words"] += 1
    print("PASS positive Schreier transitions: d=1..12, r=1,2,3")


def check_standard_action_and_cocycle():
    conjugator = commutator(xp(1), yp(1)) + commutator(xp(2), yp(-1))
    assert exponent_sums(conjugator) == (0, 0)
    for d in range(1, 11):
        for multiplier in (-3, -2, -1, 1, 2, 3):
            if gcd(multiplier, d) != 1:
                continue
            basis = (xp(d),) + tuple(
                xp(j) + (2,) + xp(-j) for j in range(d)
            )
            for index, word in enumerate(basis):
                actual = schreier_ab(
                    substitute(word, multiplier, conjugator), d
                )
                if index == 0:
                    expected = (multiplier, (0,) * d)
                else:
                    coefficients = [0] * d
                    coefficients[((index - 1) * multiplier) % d] = multiplier
                    expected = (0, tuple(coefficients))
                assert actual == expected
                COUNTS["standard_basis_images"] += 1
            for second_conjugator in SAMPLE_COMMUTATORS:
                product_word = conjugator + substitute(
                    second_conjugator, multiplier, conjugator
                )
                actual = rho_ihara(product_word, d)
                expected = (
                    rho_ihara(conjugator, d)
                    + multiplier * rho_ihara(second_conjugator, d)
                )
                assert actual == expected
                COUNTS["word_product_cocycle_cases"] += 1
    print(
        "PASS standard cover action and crossed coordinate: "
        "literal substitutions, multipliers coprime to cover degree"
    )


def symmetric_word(d, seed):
    # The fixed index d can have an odd coefficient.  Other indices are
    # filled by genuine commutator words at j and -j, not by inserting
    # a desired coefficient vector into the Schreier routine.
    word = commutator(xp(d), yp(seed - 2))
    for j in range(1, d):
        coefficient = (seed + 2 * j) % 5 - 2
        word += commutator(xp(j), yp(coefficient))
        word += commutator(xp(-j), yp(coefficient))
    return word


def check_integral_half():
    for d in range(1, 13):
        for seed in range(5):
            word = symmetric_word(d, seed)
            assert exponent_sums(word) == (0, 0)
            a, coefficients = schreier_ab(word, 2 * d)
            assert a == 0
            assert sum(coefficients) == 0
            assert all(
                coefficients[j] == coefficients[-j % (2 * d)]
                for j in range(2 * d)
            )
            actual = rho_ihara(word, d)
            half = sum(coefficients[1:d])
            assert actual == 2 * half
            assert actual % 2 == 0
            if (seed - 2) % 2:
                assert coefficients[0] % 2 == coefficients[d] % 2 == 1
                COUNTS["odd_fixed_coefficient_cases"] += 1
            COUNTS["symmetric_commutator_words"] += 1
    print(
        "PASS integral half on 60 reflection-symmetric commutator words; "
        "d=1 is included and neither fixed coefficient is assumed even"
    )


def reject_adverse(label, witness):
    COUNTS["rejected_adverse_cases"] += 1
    print(f"REJECTED adverse case: {label}; {witness}")


def check_adverse_cases():
    d = 3
    word = commutator(xp(d), yp(1))
    _, coefficients = schreier_ab(word, 2 * d)
    actual = rho_ihara(word, d)
    wrong = -coefficients[0]
    assert coefficients[0] == -1 and coefficients[d] == 1
    assert actual == 0 != wrong
    reject_adverse(
        "omit the second fixed coefficient c_d",
        f"d=3, [x^3,y]: direct rho=0, erroneous -c_0={wrong}",
    )

    word = commutator(xp(1), yp(1))
    _, low = schreier_ab(word, 2)
    _, high = schreier_ab(word, 4)
    assert sum(low) == 0 and all(low[j] == low[-j % 2] for j in range(2))
    assert any(high[j] != high[-j % 4] for j in range(4))
    assert rho_ihara(word, 2) == 1
    reject_adverse(
        "test reflection only in W_d",
        f"d=2, [x,y]: W_2 coefficients={low} are symmetric, rho=1; "
        f"W_4 coefficients={high} fail the required symmetry",
    )

    _, coefficients = schreier_ab(word, 6)
    assert sum(coefficients) == 0
    assert coefficients[1] != coefficients[5]
    assert rho_ihara(word, 3) == 1
    reject_adverse(
        "omit reflection while retaining the commutator zero sum",
        "d=3, [x,y]: c_1=1, c_5=0, and rho=1 is odd",
    )

    word = (2,)
    _, coefficients = schreier_ab(word, 6)
    assert all(coefficients[j] == coefficients[-j % 6] for j in range(6))
    assert sum(coefficients) == 1
    assert rho_ihara(word, 3) == -1
    reject_adverse(
        "omit the commutator zero-sum condition",
        "the word y has symmetric coefficients but sum=1 and rho=-1",
    )

    word = commutator(xp(1), yp(1)) + commutator(xp(-1), yp(1))
    _, coefficients = schreier_ab(word, 6)
    actual = rho_ihara(word, 3)
    canonical = schreier_ab(word, 3)[1][0]
    assert actual == 2 * sum(coefficients[1:3]) == 2
    assert canonical == -2 != actual
    reject_adverse(
        "replace the integral Ihara sign by the positive convention",
        "d=3: rho^I=2 but ell_d=-2; their modulo-two values agree",
    )

    word = commutator(xp(1), yp(1))
    multiplier = 2
    actual = rho_ihara(substitute(word, multiplier, ()), 2)
    wrong = multiplier * rho_ihara(word, 2)
    assert actual == 0 != wrong
    reject_adverse(
        "allow a nonunit multiplier on the cover",
        "d=2, multiplier=2 collapses the index permutation: "
        f"direct substituted rho={actual}, erroneous scaled rho={wrong}",
    )


def main():
    print("C6 gentle parity -- definition-based finite Schreier controls")
    print("No target proof or other project proof file is read.")
    print(
        "Scope: finite words and cover substitutions, not gentle-group "
        "membership, universal peripheral symmetry, or arithmetic calibration."
    )
    check_cover_transitions()
    check_standard_action_and_cocycle()
    check_integral_half()
    check_adverse_cases()
    print("COUNTS")
    for name, count in COUNTS.items():
        print(f"  {name}={count}")
    print("PASS: all controls and all adverse-case rejection assertions succeeded.")


if __name__ == "__main__":
    main()
