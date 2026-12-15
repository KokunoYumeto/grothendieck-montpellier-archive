#!/usr/bin/env python3
"""Definition-based free-group-ring controls for Furusho (2003), pp.106-107.

Source-aware: the printed formulas and proposed corrections were known.
No earlier control program is imported. Formal words are not GT elements.
"""

from collections import defaultdict
from pathlib import Path
import json


def reduce_word(word):
    result = []
    for a in word:
        if result and result[-1] == -a:
            result.pop()
        else:
            result.append(a)
    return tuple(result)


def times_word(a, b):
    return reduce_word(a + b)


def inverse(word):
    return tuple(-a for a in reversed(word))


def power_word(word, n):
    if n < 0:
        word, n = inverse(word), -n
    result = ()
    for _ in range(n):
        result = times_word(result, word)
    return result


def clean(ring):
    return {w: c for w, c in ring.items() if c}


def term(word=(), coefficient=1):
    return {tuple(word): coefficient} if coefficient else {}


def add(*rings):
    result = defaultdict(int)
    for ring in rings:
        for w, c in ring.items():
            result[w] += c
    return clean(result)


def scale(ring, coefficient):
    return clean({w: coefficient * c for w, c in ring.items()})


def multiply(a, b):
    result = defaultdict(int)
    for u, c in a.items():
        for v, d in b.items():
            result[times_word(u, v)] += c * d
    return clean(result)


def fox(word, generator):
    """Direct prefix formula from w-1=sum D_j(w)(x_j-1)."""
    result = defaultdict(int)
    prefix = ()
    for a in word:
        if a == generator:
            result[prefix] += 1
        elif a == -generator:
            result[times_word(prefix, (a,))] -= 1
        prefix = times_word(prefix, (a,))
    return clean(result)


def substitute_word(word, images):
    result = ()
    for a in word:
        image = images[abs(a)]
        if a < 0:
            image = inverse(image)
        result = times_word(result, image)
    return result


def substitute_ring(ring, images):
    result = defaultdict(int)
    for w, c in ring.items():
        result[substitute_word(w, images)] += c
    return clean(result)


def words(rank, max_length):
    result = [()]
    level = [()]
    alphabet = tuple(range(1, rank + 1)) + tuple(range(-rank, 0))
    for _ in range(max_length):
        level = [w + (a,) for w in level for a in alphabet
                 if not w or w[-1] != -a]
        result.extend(level)
    return result


one = term()
x, y = (1,), (2,)
image_i = {1: (1, 2, -1), 2: (1, 1), 3: (2,)}
theta = {1: (-2, -1, -3), 2: (3,), 3: (2,)}
all_three = words(3, 4)
all_two = words(2, 4)

for rank, collection in ((2, all_two), (3, all_three)):
    for w in collection:
        rhs = {}
        for j in range(1, rank + 1):
            rhs = add(rhs, multiply(fox(w, j), add(term((j,)), scale(one, -1))))
        assert rhs == add(term(w), scale(one, -1))

chain_cases = 0
for P in all_three:
    Pi = substitute_word(P, image_i)
    PW, PX, PY = [substitute_ring(fox(P, j), image_i) for j in (1, 2, 3)]
    chain_x = add(multiply(PW, add(one, scale(term(image_i[1]), -1))),
                  multiply(PX, add(one, term(x))))
    chain_y = add(multiply(PW, term(x)), PY)
    for q in (-1, 0, 1):
        # Equations (8),(9), and differentiation of the LHS of (2)
        # for (10),(11). No hypothesis (2) is imposed on these test words.
        for exponent in (2 * q, q):
            ypower = power_word(y, exponent)
            lhs_word = times_word(ypower, Pi)
            expected_x = multiply(term(ypower), chain_x)
            expected_y = add(fox(ypower, 2), multiply(term(ypower), chain_y))
            assert fox(lhs_word, 1) == expected_x
            assert fox(lhs_word, 2) == expected_y
            chain_cases += 2

# The involution and the product derivative, for arbitrary P.
for j in (1, 2, 3):
    assert substitute_word(theta[j], theta) == (j,)
product_cases = 0
for P in all_three:
    Pt = substitute_word(P, theta)
    PWt, PXt, PYt = [substitute_ring(fox(P, j), theta) for j in (1, 2, 3)]
    second_derivatives = (
        scale(multiply(PWt, term((-2, -1))), -1),
        add(scale(multiply(PWt, term((-2,))), -1), PYt),
        add(scale(multiply(PWt, term(theta[1])), -1), PXt),
    )
    for j in (1, 2, 3):
        assert fox(times_word(P, Pt), j) == add(
            fox(P, j), multiply(term(P), second_derivatives[j - 1]))
        product_cases += 1

# Exact formal cocycles P=A theta(A)^(-1) satisfy (3), but need not be GT.
cocycle_cases = 0
for A in words(3, 3):
    P = times_word(A, inverse(substitute_word(A, theta)))
    assert times_word(P, substitute_word(P, theta)) == ()
    PWt, PXt, PYt = [substitute_ring(fox(P, j), theta) for j in (1, 2, 3)]
    corrected = (
        multiply(term(P), multiply(PWt, term((-2, -1)))),
        multiply(term(P), add(multiply(PWt, term((-2,))), scale(PYt, -1))),
        multiply(term(P), add(multiply(PWt, term(theta[1])), scale(PXt, -1))),
    )
    for j in (1, 2, 3):
        assert fox(P, j) == corrected[j - 1]
        cocycle_cases += 1

# Witness P=[X,Y], q=0: P is a commutator and satisfies (3).
P = (2, 3, -2, -3)
f = substitute_word(P, image_i)
assert f == (1, 1, 2, -1, -1, -2)
assert times_word(P, substitute_word(P, theta)) == ()
PXi = substitute_ring(fox(P, 2), image_i)
printed_8 = multiply(PXi, scale(term(x), 2))
delta_8 = add(fox(f, 1), scale(printed_8, -1))
expected_delta_8 = multiply(PXi, add(one, scale(term(x), -1)))
assert delta_8 == expected_delta_8 and delta_8
printed_14 = multiply(term(P), substitute_ring(fox(P, 2), theta))
delta_14 = add(fox(P, 3), scale(printed_14, -1))
assert delta_14 == scale(add(term((2,)), scale(term(P), -1)), 2)
assert delta_14

swap = {1: (2,), 2: (1,)}
two_cycle_word = times_word(f, substitute_word(f, swap))
assert two_cycle_word != ()  # Explicitly not a GT witness.


def serial_ring(ring):
    return [{"word": list(w), "coefficient": c}
            for w, c in sorted(ring.items(), key=lambda item: (len(item[0]), item[0]))]


result = {
    "scope": "source-aware, definition-based formal free-group-ring controls; no GT counterexample",
    "all_passed": True,
    "fundamental_identity_words": len(all_two) + len(all_three),
    "chain_derivative_identities": chain_cases,
    "involution_product_derivative_identities": product_cases,
    "formal_cocycle_derivative_identities": cocycle_cases,
    "formal_witness_P": list(P),
    "formal_witness_f": list(f),
    "equation_8_actual_minus_printed": serial_ring(delta_8),
    "equation_14_actual_minus_printed": serial_ring(delta_14),
    "witness_two_cycle_nonidentity": list(two_cycle_word),
    "equation_10_scope": "tested derivative of LHS of (2), not assertion that arbitrary test words satisfy (2)",
}
path = Path(__file__).with_suffix('.json')
path.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({k: result[k] for k in (
    'all_passed', 'fundamental_identity_words', 'chain_derivative_identities',
    'involution_product_derivative_identities', 'formal_cocycle_derivative_identities')}))
