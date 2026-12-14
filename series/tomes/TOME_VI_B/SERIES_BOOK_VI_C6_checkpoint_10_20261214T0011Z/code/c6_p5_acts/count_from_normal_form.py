#!/usr/bin/env python3
"""Exact Burnside count of right acts of the five-element sphere monoid.

Derived from the statement's structural normal form before old-proof
exposure. No act generator, historical count or source program is used.
"""
from collections import Counter
from fractions import Fraction
from math import factorial, gcd, lcm
from pathlib import Path
import json


def partitions(n, lower=1):
    if n == 0:
        yield ()
    for first in range(lower, n + 1):
        for tail in partitions(n - first, first):
            yield (first,) + tail


def centralizer(partition):
    value = 1
    for length, number in Counter(partition).items():
        value *= length ** number * factorial(number)
    return value


def fixed_matrices(cycles, transient_count):
    coefficients = [1] + [0] * transient_count
    lengths = Counter()
    for a in cycles:
        for b in cycles:
            lengths[lcm(a, b)] += gcd(a, b)
    for length, multiplicity in sorted(lengths.items()):
        for _ in range(multiplicity):
            for degree in range(length, transient_count + 1):
                coefficients[degree] += coefficients[degree - length]
    return coefficients[transient_count], dict(sorted(lengths.items()))


def count_profile(fixed, doubled, transients):
    total = Fraction(0)
    terms = []
    for left in partitions(fixed):
        for right in partitions(doubled):
            numerator, pair_cycles = fixed_matrices(left + right, transients)
            denominator = centralizer(left) * centralizer(right)
            total += Fraction(numerator, denominator)
            terms.append({"singleton_cycle_type": left,
                          "doubleton_cycle_type": right,
                          "pair_cycle_multiplicities": pair_cycles,
                          "fixed_matrices": numerator,
                          "weight_denominator": denominator})
    assert total.denominator == 1
    return {"singleton_orbits": fixed, "doubleton_orbits": doubled,
            "transients": transients, "isomorphism_classes": int(total),
            "burnside_terms": terms}


def main():
    results = []
    for states in (7, 8):
        profiles = []
        for doubled in range(states // 2 + 1):
            for fixed in range(states - 2 * doubled + 1):
                if fixed + doubled == 0:
                    continue
                transients = states - fixed - 2 * doubled
                profiles.append(count_profile(fixed, doubled, transients))
        results.append({"states": states, "profiles": profiles,
                        "isomorphism_classes": sum(p["isomorphism_classes"]
                                                    for p in profiles)})
    answer = {"attribution": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B",
              "scope": "Fixed-monoid state-isomorphism classes; exact Burnside coefficients",
              "old_source_or_count_inputs": [], "results": results}
    here = Path(__file__).resolve().parent
    (here / "normal_form_counts.json").write_text(json.dumps(answer, indent=2) + "\n")
    for result in results:
        print(json.dumps({"states": result["states"],
                          "profiles": len(result["profiles"]),
                          "isomorphism_classes": result["isomorphism_classes"],
                          "profile_counts": [[p["singleton_orbits"], p["doubleton_orbits"],
                                              p["transients"], p["isomorphism_classes"]]
                                             for p in result["profiles"]]}, indent=2))


if __name__ == "__main__":
    main()
