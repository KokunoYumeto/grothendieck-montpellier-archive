"""Independent implementation from truncated exponential-series definitions.
Checks the algebraic valuation interface only, not GT membership or a proof
of the native theorem. No worker or external mathematical program was read.
"""
from fractions import Fraction
from math import factorial
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

HERE = Path(__file__).resolve()
OUT = HERE.parents[1] / 'records/C5_root/primary_residual_gates_root/25_DEPTH_ONE_COMPOSITION_CONTROLS.json'
MAX_N = 24

def valuation_two(x):
    x = Fraction(x)
    if x == 0:
        return None
    a, b = abs(x.numerator), x.denominator
    va = vb = 0
    while a % 2 == 0:
        va += 1
        a //= 2
    while b % 2 == 0:
        vb += 1
        b //= 2
    return va - vb

def multiply(left, right, bound):
    ans = [Fraction(0) for _ in range(bound + 1)]
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right[:bound - i + 1]):
                if b:
                    ans[i + j] += a * b
    return ans

def compose_with_exponential(q, bound):
    # Construct exp(X)-1 by its defining rational series, without Stirling
    # numbers, symbolic composition, or a valuation formula.
    e = [Fraction(0)] + [Fraction(1, factorial(j)) for j in range(1, bound + 1)]
    power = [Fraction(1)] + [Fraction(0)] * bound
    ans = [Fraction(0)] * (bound + 1)
    for k in range(1, max(q, default=0) + 1):
        power = multiply(power, e, bound)
        for n, a in enumerate(power):
            ans[n] += q.get(k, 0) * a
    return ans

def corrected_generator_coefficient(q_exp, t, r):
    n = 2 * r + 1
    value = -2 * q_exp[n - 1]
    for j in range(1, r):
        value *= t**n - t**(2*j + 1)
    return value

def expected_valuation(r):
    return 2*r - 2 - valuation_two(r)

def main():
    started = datetime.now(timezone.utc).isoformat()
    assertions = 0
    cases = []
    polynomials = [
        {1: 1}, {1: -1, 2: 1}, {1: 3, 2: -7, 3: 5},
        {1: -5, 2: 4, 3: -3, 4: 6, 5: 9},
        {1: 11, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1},
        {1: -13, 2: -21, 3: 32, 4: -45, 5: 63, 6: 17, 7: -9, 8: 2},
    ]
    multipliers = [5, -3, 13, -11, 21, -19]
    for qi, q in enumerate(polynomials):
        expansion = compose_with_exponential(q, MAX_N)
        for n in range(1, MAX_N + 1):
            scaled = factorial(n) * expansion[n]
            assert scaled.denominator == 1
            assert scaled.numerator % 2 == 1
            assert valuation_two(expansion[n]) == -valuation_two(factorial(n))
            assertions += 3
        for t in multipliers:
            assert t % 8 == 5
            for r in range(1, MAX_N // 2 + 1):
                value = corrected_generator_coefficient(expansion, t, r)
                assert value.denominator == 1
                actual = valuation_two(value)
                expected = expected_valuation(r)
                assert actual == expected
                assertions += 2
                cases.append({'q': qi, 't': t, 'r': r, 'valuation': actual})
    # The first coefficients give a known exact small case: q(S)=S,
    # r=1 gives -1; t=5,r=2 gives -250; t=-3,r=2 gives18.
    exp_linear = compose_with_exponential({1: 1}, MAX_N)
    assert corrected_generator_coefficient(exp_linear, 5, 1) == -1
    assert corrected_generator_coefficient(exp_linear, 5, 2) == -250
    assert corrected_generator_coefficient(exp_linear, -3, 2) == 18
    assertions += 3
    negative = []
    exp_even = compose_with_exponential({1: 2}, MAX_N)
    for r in range(1, MAX_N // 2 + 1):
        actual = valuation_two(corrected_generator_coefficient(exp_even, 5, r))
        assert actual == expected_valuation(r) + 1
        assert actual != expected_valuation(r)
        assertions += 2
        negative.append({'control': 'even_linear_coefficient', 'r': r,
                         'target_equality': False, 'actual': actual,
                         'expected': expected_valuation(r)})
    for r in range(2, MAX_N // 2 + 1):
        actual = valuation_two(corrected_generator_coefficient(exp_linear, 9, r))
        assert actual == expected_valuation(r) + r - 1
        assert actual != expected_valuation(r)
        assertions += 2
        negative.append({'control': 'multiplier_congruent_to_one_mod_eight',
                         'r': r, 'target_equality': False, 'actual': actual,
                         'expected': expected_valuation(r)})
    # Omitting exponential composition changes a real coefficient.
    actual_composition = compose_with_exponential({1: 1, 2: 1}, 2)[2]
    wrong_uncomposed = Fraction(1)
    assert actual_composition == Fraction(3, 2)
    assert valuation_two(wrong_uncomposed) != valuation_two(actual_composition)
    assertions += 2
    negative.append({'control': 'omit_exponential_change_of_variables',
                     'target_equality': False, 'correct': str(actual_composition),
                     'incorrect': str(wrong_uncomposed)})
    result = {
        'started_at_utc': started, 'completed_at_utc': datetime.now(timezone.utc).isoformat(),
        'actor': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root',
        'program_sha256': hashlib.sha256(HERE.read_bytes()).hexdigest(),
        'method': 'Exact rational convolution of the defining exponential series; no Stirling implementation is used.',
        'status': 'PASS', 'assertions': assertions, 'positive_generator_cases': len(cases),
        'coefficient_degree_bound': MAX_N, 'r_bound': MAX_N // 2,
        'positive_cases': cases, 'negative_controls': negative,
        'limits': 'The program verifies the combinatorial valuation interface under the stated polynomial and multiplier hypotheses. It does not prove the GT-to-depth-one identification, actual group membership, or the infinite theorem.',
        'other_actor_program_read_before_own_program': False,
        'new_independent_main_completions': 0,
    }
    assert not OUT.exists()
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'status': result['status'], 'assertions': assertions,
                      'positive_cases': len(cases), 'negative_controls': len(negative),
                      'output': str(OUT),
                      'sha256': hashlib.sha256(OUT.read_bytes()).hexdigest()}, ensure_ascii=False))

if __name__ == '__main__':
    main()
