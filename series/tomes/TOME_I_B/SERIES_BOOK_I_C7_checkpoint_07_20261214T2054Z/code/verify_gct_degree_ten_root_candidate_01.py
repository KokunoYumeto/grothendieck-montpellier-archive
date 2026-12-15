#!/usr/bin/env python3
"""Root's exact witness calculation, written without reading candidate code.

Input: the statement-only packet 10 and witness (17,24,6,(120,10,10,4)).
This verifies a finite strictness witness, not the uniform geometric theorem.
All arithmetic is integral or fractions.Fraction; no external algebra package.
"""
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
from itertools import permutations
from math import comb, factorial, prod
from pathlib import Path
import json

B = Path(__file__).resolve().parents[1]
PACKET = B / 'records/independent/GCT_ALL_DEGREE_FRONTIER_STATEMENT_ONLY_10.md'
OUT = B / 'records/GCT_DEGREE_TEN_ROOT_WITNESS_VERIFICATION_01.json'


def partitions(total, upper=None):
    if total == 0:
        yield ()
        return
    for first in range(min(total, upper or total), 0, -1):
        for tail in partitions(total - first, first):
            yield (first,) + tail


def univariate_coefficients(parts, limit):
    # Product over individual cycles: (1-z^cycle_length)^(-1).
    values = [1] + [0] * limit
    for length in parts:
        for k in range(length, limit + 1):
            values[k] += values[k - length]
    return values


def sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))


def multiplicity(d, n, lam):
    rho = (3, 2, 1, 0)
    cycles = []
    for parts in partitions(d):
        counts = Counter(parts)
        z = prod((i ** a) * factorial(a) for i, a in counts.items())
        cycles.append((parts, z, univariate_coefficients(parts, max(lam[1:]) + 3)))
    alternant = []
    result = Fraction(0)
    for p in permutations(rho):
        alpha = tuple(lam[i] + rho[i] - p[i] for i in range(4))
        tail = alpha[1:]
        assert sum(alpha) == n * d
        assert min(alpha) >= 0 and sum(tail) <= n
        terms = []
        coefficient = Fraction(0)
        for parts, z, values in cycles:
            term = Fraction(prod(values[k] for k in tail), z)
            coefficient += term
            terms.append({'cycles': parts, 'z': z, 'term': str(term)})
        assert coefficient.denominator == 1
        # p is a permutation of descending rho. Its sign relative to rho:
        relative = tuple(rho.index(x) for x in p)
        epsilon = sign(relative)
        result += epsilon * coefficient
        alternant.append({'permuted_rho': p, 'alpha': alpha, 'sign': epsilon,
                          'weight_coefficient': int(coefficient), 'cycle_terms': terms})
    assert result.denominator == 1
    return int(result), alternant


def ceildiv(a, b):
    return (a + b - 1) // b


def Q(r):
    assert r >= 17
    return 8 if r <= 20 else 9 if r <= 25 else 10


def Npar(m):
    values = []
    for v in range(1, m + 1):
        r, q = ceildiv(v, 2), (m - 1) // v
        epsilon = int(v % 2 == 0 and m % v == 0)
        val = r*m-r*(r-1)+(r-1)+(q+1)*m-v*q*(q+1)//2+(v-1)*q+epsilon-1
        values.append({'v': v, 'value': val})
    return min(x['value'] for x in values), values


def T(m, j, h):
    values = []
    for p in range(j - 1):
        q = j - 2 - p
        for u in range(h):
            v = h - 1 - u
            val = comb(m+p, p)*comb(5-j+u, u)+comb(m+q, q)*comb(5-j+v, v)-1
            values.append((val, p, q, u, v))
    return min(values)


def main():
    m, n, d, lam = 17, 24, 6, (120, 10, 10, 4)
    first, s, a, b = lam
    npar, npar_table = Npar(m)
    t = first - d*(n-m)
    b2 = 2 + (m-1)//ceildiv(d, 2)
    C = 1 + (s-1)*ceildiv(min(d, (s+a+b)//2), 2)
    Nd = ceildiv(comb(d+3, 3), 4)
    Rd = 3*(d-1)
    nchow = Rd*(1+(d-1)*Nd)-Nd+1
    Bnum = m*d-s
    c = max(b, Q(m)+1)
    u = min(s, Bnum-c-4)
    St = min(Bnum, u+a+b)
    M = 1+(u-1)*ceildiv(min(d, St//2), 2)
    Ts = {str(j): T(m, j, lam[j-1]) for j in (2,3,4)}
    mu = (79, 10, 9, 4)
    checks = {
        'm_at_least_17': m >= 17,
        'n_at_least_m': n >= m,
        'dimension_strict': n*n > 2*m*m-m+1,
        'degree_at_least_6': d >= 6,
        'partition_size': sum(lam) == n*d,
        'partition_four_rows': len(lam) == 4 and all(lam[i] >= lam[i+1] for i in range(3)),
        'below_Npar': n < npar,
        'fourth_row_at_least_4': b >= 4,
        'third_row_above_Qn': a >= Q(n)+1,
        'below_each_T': all(n < x[0] for x in Ts.values()),
        'padding_t_at_least_4': t >= 4,
        'padding_t_plus_b': t+b >= Q(m)+5,
        'padding_combined': t >= 4+max(b2-a,0)+max(Q(m)+1-b,0),
        'below_C_star': n < C,
        'below_N_Chow': n < nchow,
        'branch_c_at_most_a': c <= a,
        'branch_u_at_least_a': u >= a,
        'below_M_star': m < M,
        'branch_size': sum(mu) == m*d,
        'branch_partition': all(mu[i] >= mu[i+1] for i in range(3)),
        'horizontal_strip': all(lam[i] >= mu[i] >= lam[i+1] for i in range(3)) and lam[3] >= mu[3] >= 0,
        'branch_lower_rows': mu[3] >= 4 and mu[2] >= Q(m)+1,
        'branch_exact_box': a <= mu[1] <= s and c <= mu[2] <= a and 4 <= mu[3] <= b and m*d-first <= sum(mu[1:]) <= Bnum,
    }
    assert all(checks.values()), checks
    mult, terms = multiplicity(d, n, lam)
    assert mult == 276, mult
    result = {
        'created_at_utc': datetime.now(timezone.utc).isoformat(),
        'author': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode, /root',
        'status': 'PASS',
        'scope': 'Exact finite witness only; no central admission, no permanent positivity, no certification of the uniform geometric theorem.',
        'independence': 'Code written from approved statement-only packet and a root-derived cycle-index coefficient calculation, without opening candidate or second-reader code. Root had already read the first candidate INITIAL proof and knew its claimed numerical answer.',
        'statement_packet': {'path': str(PACKET.relative_to(B)), 'sha256': sha256(PACKET.read_bytes()).hexdigest()},
        'code_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
        'witness': {'m': m, 'n': n, 'd': d, 'lambda': lam, 'mu': mu},
        'values': {'n_squared': n*n, 'dimension_threshold': 2*m*m-m+1, 'Npar': npar, 'Npar_table': npar_table,
                   'Qm': Q(m), 'Qn': Q(n), 'T_minimizers': Ts, 't': t, 'b2': b2, 'C_star': C,
                   'N_d': Nd, 'R_d': Rd, 'N_Chow': nchow, 'B': Bnum, 'c': c, 'u_star': u, 'S_star': St, 'M_star': M},
        'checks': checks,
        'ambient_multiplicity': mult,
        'alternant_terms': terms,
        'derivation': 'Use h_d[h_n]=sum_tau product_i h_n(x^i)^m_i/z_tau. Every alternant tail has total at most n, so the truncation in each h_n imposes no further bound. Each tail coordinate therefore contributes the coefficient U_tau(k) of product_i(1-z^i)^(-m_i). The signed S_4 alternant extracts the Schur multiplicity.'
    }
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({'status': 'PASS', 'file': str(OUT), 'sha256': sha256(OUT.read_bytes()).hexdigest(),
                      'ambient_multiplicity': mult, 'Npar': npar, 'checks': len(checks)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
