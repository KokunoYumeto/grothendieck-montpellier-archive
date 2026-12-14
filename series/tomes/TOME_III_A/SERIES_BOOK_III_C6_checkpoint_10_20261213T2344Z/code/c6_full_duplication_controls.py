#!/usr/bin/env python3
"""Exact local controls for the source-aware full-duplication reconstruction.

These are algebra checks, not tests of arbitrary elements of profinite GT.
No inherited program is executed.  The human distribution and arithmetic
monomiality theorems remain mathematical inputs to the accompanying proof.
"""
from __future__ import annotations

from collections import Counter
import json
from pathlib import Path
import platform

import sympy as sp


checks: list[dict] = []


def record(name: str, ok: bool, **details) -> None:
    checks.append({"name": name, "passed": bool(ok), **details})
    if not ok:
        raise AssertionError(name)


def reduce_word(word):
    result = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def inverse(word):
    return tuple(-letter for letter in reversed(word))


def multiply(*words):
    return reduce_word(sum((tuple(w) for w in words), ()))


def fox(word, variables):
    """Abelianized left Fox derivative, computed from the actual free word."""
    prefix = sp.Integer(1)
    result = [sp.Integer(0) for _ in variables]
    for letter in word:
        i = abs(letter) - 1
        if letter > 0:
            result[i] += prefix
            prefix *= variables[i]
        else:
            prefix /= variables[i]
            result[i] -= prefix
    return tuple(sp.expand(x) for x in result), sp.expand(prefix)


X, Y, W, t, R, px, py = sp.symbols("X Y W t R p_x p_y", nonzero=True)
comm = (1, 2, -1, -2)
deriv, ab = fox(comm, (X, Y))
record("positive commutator Fox coordinates", deriv == (1 - Y, X - 1) and ab == 1)
Jcomm = tuple(-x for x in comm)
deriv_j, _ = fox(Jcomm, (X, Y))
record("simultaneous generator inversion on the commutator",
       all(sp.simplify(a - b / (X * Y)) == 0 for a, b in zip(deriv_j, deriv)))
q_ihara = X - 1
q_ns = sp.expand(-q_ihara.subs(X, 1 / X))
record("inversion reverses the constant cyclic Schreier coefficient",
       sp.expand(q_ihara).coeff(X, 0) == -1 and q_ns.coeff(X, 0) == 1,
       scope="Free commutator transport, not an arithmetic GT example")
record("negative control: identify the two marked constant coefficients",
       sp.expand(q_ihara).coeff(X, 0) != q_ns.coeff(X, 0), expected_failure=True)

schreier_w, _ = fox((1, 2, -1), (X, Y))
schreier_x, _ = fox((1, 1), (X, Y))
record("Schreier conjugate chain rule", schreier_w == (1 - Y, X))
record("square chain rule", schreier_x == (1 + X, 0))
record("negative control: replace the square derivative by 2X",
       sp.simplify(schreier_x[0] - 2 * X) != 0,
       at_X_minus_one=[str(schreier_x[0].subs(X, -1)), "-2"], expected_failure=True)

zd = (-2, -1, -3)
zf = (-3, -2, -1)
dd, ad = fox(zd, (W, X, Y))
df, af = fox(zf, (W, X, Y))
record("dihedral inverse-word derivatives",
       dd == (-1 / (W * X), -1 / X, -1 / (W * X * Y)))
record("four-cycle inverse-word derivatives",
       df == (-1 / (W * X * Y), -1 / (X * Y), -1 / Y))
record("equal abelian inverse words retain different Fox derivatives",
       ad == af and sp.simplify(dd[0] - df[0]) != 0)
record("negative control: interchange the two inverse-word W derivatives",
       sp.simplify(dd[0] - df[0]) != 0, expected_failure=True)

aQ, cQ, aS, bS, cS = sp.symbols("a_Q c_Q a_S b_S c_S")
aR = t * aQ
bR = aQ / t - cQ
cP = t * aS - bS
four = aQ + bR + cS - (aR + bS + cP) / t**2
record("four-cycle specialization and dihedral elimination",
       sp.simplify(four - (aQ - cQ + cS - aS / t)) == 0)
fund = (t - 1) * (aS + cS) + (t**-2 - 1) * bS
defect = (t**-2 - 1) * cP - (t - 1) * (cS - aS / t)
record("integral final elimination is minus the fundamental relation",
       sp.simplify(defect + fund) == 0,
       scope="Laurent-polynomial identity; no division by t-1, t+1, or 2")

# Treat X^lambda and Y^lambda by their exact geometric-sum identities.
xlam, ylam = 1 + (X - 1) * px, 1 + (Y - 1) * py
B = 1 + (X - 1) * (Y - 1) * R
jac = sp.Matrix([[px, (ylam - 1) * (1 - Y) * R],
                 [0, py + (ylam - 1) * (X - 1) * R]])
image = jac * sp.Matrix([1 - ylam, xlam - 1])
wanted = px * py * B * sp.Matrix([1 - Y, X - 1])
record("full-multiplier semilinear Fox chain multiplier",
       all(sp.expand(x) == 0 for x in image - wanted))


def delta(word, n):
    """Opening map by a finite-word Schreier walk; input must lie in H_n."""
    state = 0
    result = []
    for letter in word:
        if letter == 1:
            if state == n - 1:
                result.append(1)
            state = (state + 1) % n
        elif letter == -1:
            if state == 0:
                result.append(-1)
            state = (state - 1) % n
        elif abs(letter) == 2:
            if state == 0:
                result.append(letter)
        else:
            raise ValueError(letter)
    if state:
        raise ValueError("word is not in the cyclic-cover subgroup")
    return reduce_word(result)


tested = 0
for a in range(1, 9):
    for b in range(1, 9):
        d = a * b
        generators = [(1,) * d]
        generators += [(1,) * j + (2,) + (-1,) * j for j in range(d)]
        for word in generators:
            assert delta(delta(word, b), a) == delta(word, d)
            tested += 1
record("opening-map composition on Schreier bases", True,
       positive_a_and_b="1 through 8", finite_generator_instances=tested,
       scope="Examples of the universal free-basis proof, not a profinite proof by testing")


def add_counters(*terms):
    result = Counter()
    for sign, value in terms:
        for key, n in value.items():
            result[key] += sign * n
    return Counter({k: v for k, v in result.items() if v})


def gamma_ratio(n, argument, root_order):
    """Formal Gamma exponents; labels are (tame root exponent, X exponent)."""
    a, r = argument
    result = Counter()
    for j in range(n):
        z = j * (root_order // n)
        result[((z + a) % root_order, r)] += 1
        result[(z % root_order, 0)] -= 1
    result[((n * a) % root_order, n * r)] -= 1
    # Gamma(1)=1, so its label contributes no symbol.
    result.pop((0, 0), None)
    return Counter({k: v for k, v in result.items() if v})


instances = 0
for m in range(1, 9):
    for n in range(1, 9):
        L = m * n
        left = gamma_ratio(L, (0, 1), L)
        for representatives in (list(range(n)),
                                [(j + n * (j % m)) % L for j in range(n)]):
            terms = [(1, gamma_ratio(n, (0, m), L))]
            for a in representatives:
                terms.extend([(1, gamma_ratio(m, (a, 1), L)),
                              (-1, gamma_ratio(m, (a, 0), L))])
            assert left == add_counters(*terms)
            instances += 1
record("Gamma cancellation for multiplication composition", True,
       ordered_pairs_m_n="1 through 8", representative_set_instances=instances,
       scope="Exact formal factor counts; universal cancellation is printed in the note")
L, m, n = 6, 2, 3
left = gamma_ratio(L, (0, 1), L)
wrong_terms = [(1, gamma_ratio(n, (0, m), L))]
wrong_terms.extend((1, gamma_ratio(m, (a, 1), L)) for a in range(n))
record("negative control: omit the constant E_m(alpha) denominators",
       left != add_counters(*wrong_terms), expected_failure=True)

# The logarithmic derivative is a formal linear identity in q-values.
for n in range(1, 10):
    numerator = Counter()
    for j in range(n):
        numerator[("power", j + 1)] += j + 1
        numerator[("power", 1)] -= 1
        numerator[("power", j)] -= j
    denominator = Counter({("root", j): 1 for j in range(n)})
    denominator[("power", 1)] -= n
    difference = add_counters((1, numerator), (-1, denominator))
    target = Counter({("root", j): -1 for j in range(n)})
    target[("power", n)] += n
    assert difference == Counter({k: v for k, v in target.items() if v})
record("telescoping multiplication logarithmic derivative", True,
       n="1 through 9", scope="Formal coefficient cancellation")

# Induction checks only the exponent arithmetic, not GT or monomiality.
for j in range(1, 12):
    assert 2 * (-j * 2**j) + (2**j) * (-2) == -(j + 1) * 2**(j + 1)
record("dyadic exponent induction", True, j="1 through 11")

report = {
    "task": "Source-aware reconstruction of full duplication and dyadic multiplication",
    "python": platform.python_version(),
    "sympy": sp.__version__,
    "check_count": len(checks),
    "negative_controls": sum(bool(x.get("expected_failure")) for x in checks),
    "all_passed": all(x["passed"] for x in checks),
    "limitations": [
        "No arbitrary profinite GT element is enumerated or tested.",
        "No human theorem, global arithmetic comparison, or full group equality is proved by finite cases.",
        "The program checks the new reconstruction's local algebra and deliberately wrong alternatives.",
    ],
    "checks": checks,
}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({"output": str(output), "check_count": len(checks),
                  "negative_controls": report["negative_controls"], "all_passed": True}))
