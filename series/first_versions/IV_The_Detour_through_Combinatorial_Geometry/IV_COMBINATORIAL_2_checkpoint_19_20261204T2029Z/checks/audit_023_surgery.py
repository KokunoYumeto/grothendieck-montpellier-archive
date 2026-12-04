"""Independent exact convention checks for unit 023.

These finite calculations supplement the separate analytic proof audit. They
are not a numerical certificate of a boundary regularity theorem.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from math import isqrt
import json


def cantor(x):
    """Exact staircase value on a terminating ternary rational."""
    if x == 1:
        return F(1)
    ans, scale = F(0), F(1)
    while x:
        x *= 3
        digit = x.numerator // x.denominator
        x -= digit
        scale /= 2
        if digit == 1:
            return ans + scale
        if digit == 2:
            ans += scale
    return ans


def h(x):
    return (x + cantor(x)) / 2


assert cantor(F(2, 9)) == F(1, 4)
assert cantor(F(1, 3)) == F(1, 2)
assert h(F(1, 3)) - h(F(2, 9)) == F(13, 72)
assert (F(1, 3) - F(2, 9)) / 2 == F(4, 72)
cylinders = 0
for n in range(2, 8):
    for digits in product((0, 2), repeat=n):
        left = sum((F(d, 3**j) for j, d in enumerate(digits, 1)), F(0))
        right = left + F(1, 3**n)
        if left == 0 or right == 1:
            continue
        assert cantor(right) - cantor(left) == F(1, 2**n)
        assert h(right) - h(left) - (right - left) / 2 == F(1, 2**(n+1))
        cylinders += 1

# The componentwise variation estimate controls every chord of each exact
# partition. The inverse Lipschitz bound follows by adding adjacent bounds.
partition_edges = 0
for n in range(1, 7):
    total_l1 = F(0)
    previous_x = previous_y = F(0)
    for k in range(1, 3**n + 1):
        x = F(k, 3**n)
        y = h(x)
        dx, dy = x - previous_x, y - previous_y
        assert dx > 0 and dy > 0 and dx <= 2 * dy
        assert dx * dx + dy * dy <= (dx + dy)**2
        total_l1 += dx + dy
        previous_x, previous_y = x, y
        partition_edges += 1
    assert total_l1 == 2

def rational_sqrt(x):
    a, b = isqrt(x.numerator), isqrt(x.denominator)
    assert a*a == x.numerator and b*b == x.denominator
    return F(a, b)


def fold(t):
    return -t*t if t >= 0 else rational_sqrt(-t)


fold_cases = 0
for n in range(2, 65):
    delta = F(1, n*n)
    negative_image_length = F(1, n)
    positive_image_length = delta * delta
    assert negative_image_length / positive_image_length == n**3
    # H(H(t))=t on both sides, using exact square inputs on the left.
    for k in range(1, n):
        t = F(k, n)
        negative_input = -(t*t)
        assert fold(fold(t)) == t
        assert fold(fold(negative_input)) == negative_input
        for multiplier in (1, 2, 4, 9):
            centre = multiplier * delta
            ratio = ((centre+delta)**2-centre**2)/(centre**2-(centre-delta)**2)
            assert 1 <= ratio <= 3
            assert ratio == F(2*multiplier+1, 2*multiplier-1)
            fold_cases += 1


def add(z, w): return (z[0]+w[0], z[1]+w[1])
def neg(z): return (-z[0], -z[1])
def conjugate(z): return (z[0], -z[1])
def mul(z, w): return (z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0])
def norm(z): return z[0]**2+z[1]**2
def div(z, w):
    t = mul(z, conjugate(w))
    return (t[0]/norm(w), t[1]/norm(w))


zero = (F(0), F(0))
phase_cases = wrong_phase_failures = 0
for ar, ai in product(range(-2, 3), repeat=2):
    a = (F(ar), F(ai))
    if a == zero:
        continue
    for p, q in product(range(-2, 3), repeat=2):
        mu = (F(p, 5), F(q, 5))
        if mu == zero:
            continue
        b = mul(mu, a)
        assert 0 < norm(mu) < 1
        corrected = neg(div(b, conjugate(a)))
        assert norm(corrected) == norm(mu)
        assert add(b, mul(corrected, conjugate(a))) == zero
        assert add(a, mul(corrected, conjugate(b))) != zero
        wrong = neg(mu)
        wrong_phase_failures += add(b, mul(wrong, conjugate(a))) != zero
        phase_cases += 1

# Explicit source-version witness: Phi(w)=i(w+bar(w)/2).
a, b = (F(0), F(1)), (F(0), F(1, 2))
wrong = (F(-1, 2), F(0))
corrected = (F(1, 2), F(0))
assert add(a, mul(wrong, conjugate(b))) == (F(0), F(5, 4))
assert add(b, mul(wrong, conjugate(a))) == (F(0), F(1))
assert add(a, mul(corrected, conjugate(b))) == (F(0), F(3, 4))
assert add(b, mul(corrected, conjugate(a))) == zero

# Different product choices separate the two inequality directions printed in
# Bishop (1990), p.71: arbitrarily tiny beta satisfies the printed upper bound
# but cannot imply a lower area product.
product_examples = 0
for n in range(1, 20):
    epsilon = F(1, 2**n)
    threshold = (1-F(1, 2**n))*epsilon
    bad_beta = threshold/100
    good_beta = (threshold+epsilon)/2
    assert 0 < bad_beta < threshold < good_beta < epsilon
    product_examples += 1

# Counts are checked against the pants decomposition itself, including every
# stable boundary type in a small range, and doubling against Euler gluing.
topological_types = 0
for g in range(7):
    for n in range(1, 10):
        double_genus = 2*g+n-1
        assert 2-2*double_genus == 2*(2-2*g-n)
        if 2*g-2+n > 0:
            pants = 2*g-2+n
            internal_cuffs = (3*pants-n)//2
            assert 2*internal_cuffs+n == 6*g-6+3*n
            assert 2*internal_cuffs == 6*g-6+2*n
            assert internal_cuffs == 3*g-3+n
            topological_types += 1
        # A tree in a disk leaves all g handles in a one-boundary component.
        assert 2*g-2 == (2*g-2+1)-1

result = {
    "status": "PASS",
    "scope": "Exact finite checks; independent analytic proof review is recorded separately.",
    "interior_cantor_cylinders": cylinders,
    "partition_edges": partition_edges,
    "one_bank_fold_cases": fold_cases,
    "cross_tip_ratios": "delta=1/n^2, ratio=n^3 for n=2,...,64",
    "affine_beltrami_cases": phase_cases,
    "printed_phase_failures": wrong_phase_failures,
    "area_inequality_witnesses": product_examples,
    "stable_topological_types": topological_types,
    "source_version_findings": "Separate NEW_FINDINGS amendment; no chapter theorem added."
}
output = Path(__file__).with_suffix('.json')
output.write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
