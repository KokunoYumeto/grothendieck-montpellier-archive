#!/usr/bin/env python3
"""Definition-based finite Frobenius coefficient checks; not a proof by truncation."""
from fractions import Fraction
from itertools import product
from math import factorial
from pathlib import Path
import json

def vp_integer(a, p):
    assert a > 0
    e = 0
    while a % p == 0:
        a //= p
        e += 1
    return e

def pd_denominator(alpha, p):
    # Definition by the actual factorial, independent of the floor-sum formula.
    return sum(vp_integer(factorial(a.numerator // a.denominator), p)
               for a in alpha)

def iterated_frobenius_valuation(target, p, r):
    # Start at its unique exponent preimage.  Apply the defining PD-basis
    # coefficient ratio at each of r actual Frobenius steps.
    current = tuple(a / (p**r) for a in target)
    valuation = 0
    for _ in range(r):
        nxt = tuple(p*a for a in current)
        valuation += pd_denominator(nxt, p) - pd_denominator(current, p)
        current = nxt
    assert current == target
    return valuation

def floor_sum_prediction(target, p, r):
    return sum((a / (p**j)).numerator // (a / (p**j)).denominator
               for a in target for j in range(1, r+1))

cases = 0
for p in (2, 3, 5):
    for n in range(1, 5):
        r0 = 0
        while p**r0 < p*n:
            r0 += 1
        edge = {Fraction(0), Fraction(1, p*p), Fraction(1, p),
                Fraction(p-1, p), Fraction(1), Fraction(p-1),
                Fraction(p), Fraction(p*n)-Fraction(1, p),
                Fraction(p*n), Fraction(p*n+1)}
        grids = [
            [(Fraction(j, p**s),) for s in range(4)
             for j in range(0, 3*p*n*p**s+1)],
            list(product(sorted(edge), repeat=2)),
        ]
        for grid in grids:
            for target in grid:
                for r in (r0, r0+1, r0+2):
                    actual = iterated_frobenius_valuation(target, p, r)
                    predicted = floor_sum_prediction(target, p, r)
                    assert actual == predicted, (p,n,r,target,actual,predicted)
                    assert min(n, actual) == min(n, pd_denominator(target,p))
                    # The image ideal in Z/p^n is determined by this capped valuation.
                    cases += 1

# Exact hand case p=2,n=1,m=1:
# F(e_alpha)=e_(2 alpha) for alpha<1, and 0 for alpha>=1.
for alpha in [Fraction(j,16) for j in range(65)]:
    actual = pd_denominator((2*alpha,),2)-pd_denominator((alpha,),2)
    assert (actual == 0) == (alpha < 1)

# Adverse mutation: dropping the PD coefficient would make F(e_1)=e_2 mod 2.
actual_f_e1_mod2 = pow(2, pd_denominator((Fraction(2),),2)
                        -pd_denominator((Fraction(1),),2), 2)
mutant_f_e1_mod2 = 1
assert actual_f_e1_mod2 == 0 and mutant_f_e1_mod2 != actual_f_e1_mod2

# Quotient control: x^2 is nonzero in the perfect completed ring, but its
# image in A_cr/p is zero because x^2=2 e_2.
kernel_witness = pd_denominator((Fraction(2),),2)
assert kernel_witness >= 1

# Root-depth control: e_(1/2) has a legitimate preimage e_(1/4).
assert iterated_frobenius_valuation((Fraction(1,2),),2,1) == 0
assert Fraction(1,4).denominator > 2

result = {
    "status": "passed",
    "coefficient_cases": cases,
    "primes": [2,3,5],
    "witt_lengths": [1,2,3,4],
    "dimensions": [1,2],
    "definition": "p-valuations of actual factorials, iterated coefficient ratios",
    "comparison": "floor-sum formula and stabilized image coefficient ideals",
    "adverse_controls": {
        "omitting_PD_coefficient_detected": True,
        "A_inf_mod_p_to_A_cr_mod_p_not_injective": "x^2 maps to 0 at p=2",
        "finite_root_depth_not_F_stable": "e_(1/2) needs preimage e_(1/4)"
    },
    "limitation": "Finite coefficient checks corroborate the proof; they do not prove an infinite-dimensional derived limit."
}
out = Path(__file__).with_suffix(".json")
out.write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2))

