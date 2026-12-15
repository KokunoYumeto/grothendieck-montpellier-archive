"""Exact finite controls for the isolated cyclic reconstruction.

These computations detect errors. The accompanying symbolic arguments, not
these finite computations, establish the universal claims.
"""
from fractions import Fraction as F
from math import factorial
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

ROOT = Path('/workspace/scratch/318630248380')
OUT = ROOT/'SERIES_BOOK_I/TOME_I_B/records/independent'


def vp(x, p):
    x = F(x)
    if not x:
        return None
    def vi(a):
        n = 0
        while a % p == 0:
            a //= p
            n += 1
        return n
    return vi(abs(x.numerator))-vi(x.denominator)


def vfac(n, p):
    result = 0
    while n:
        n //= p
        result += n
    return result


def weights(p, h, A):
    q = p**h
    r = [F(sum(p**((i-a) % h) for a in A), q-1) for i in range(h)]
    c = [F(1, p-1)-x for x in r]
    return r, c


def gap(i, h, A):
    return next(g for g in range(1, h+1) if (i+g) % h in A)


def floor_bound(i, n, p, h, A):
    v, answer, power = 1, 0, p
    while power <= n:
        if (i+v) % h not in A:
            answer += n//power
        power *= p
        v += 1
    return answer


def mul(a, b, N):
    c = [F(0)]*(N+1)
    for i, ai in enumerate(a[:N+1]):
        if ai:
            for j, bj in enumerate(b[:N+1-i]):
                if bj:
                    c[i+j] += ai*bj
    return c


def power(a, k, N):
    result = [F(1)]+[F(0)]*N
    while k:
        if k & 1:
            result = mul(result, a, N)
        k //= 2
        if k:
            a = mul(a, a, N)
    return result


def ghost(a, n, p, variant):
    if variant == 'one':
        return 1
    # The actual Witt unit (1, a+1, 0, 0, ...), including higher Witt data.
    return 1 if n == 0 else 1+p*(a+1)**(p**(n-1))


def log_terms(p, h, A, N, variant):
    terms = []
    for a in sorted(A):
        n = 1
        while p**n <= N:
            j = (a+n) % h
            if j in A:
                selected = sum((a+t) % h in A for t in range(n))
                unit = 1
                for t in range(n):
                    unit *= ghost((a+t) % h, n-1-t, p, variant)
                terms.append((a, j, p**n, F(unit, p**selected)))
            n += 1
    return terms


def exponential_direction(p, h, A, i, N, variant):
    terms = log_terms(p, h, A, N, variant)
    E = {a: [F(0)]*(N+1) for a in A}
    E[i][1] = F(1)
    for n in range(2, N+1):
        accum = {a:F(0) for a in A}
        for a, j, exponent, coefficient in terms:
            if exponent <= n:
                accum[j] += coefficient*power(E[a], exponent, n)[n]
        for j in A:
            E[j][n] = -accum[j]
    # A separate direct substitution checks the entire inverse identity.
    L = {a:E[a][:] for a in A}
    for a, j, exponent, coefficient in terms:
        term = power(E[a], exponent, N)
        L[j] = [x+coefficient*y for x,y in zip(L[j], term)]
    for j in A:
        assert L[j] == [F(0),F(int(j==i))]+[F(0)]*(N-1)
    return E


def controls():
    arithmetic_count = 0
    spectral_count = 0
    for p in (2,3,5):
        for h in range(2,7):
            q = p**h
            for mask in range(1,2**h-1):
                A = {i for i in range(h) if mask>>i & 1}
                r,c = weights(p,h,A)
                ell = h-len(A)
                terminal = {i:p**gap(i,h,A)-1 for i in A}
                defect = sum(c[i]*terminal[i]-vfac(terminal[i],p) for i in A)
                assert defect == ell
                for i in A:
                    assert r[(i+1)%h] == p*r[i]-int((i+1)%h in A)
                    assert floor_bound(i,q,p,h,A) == c[i]*(q-1)
                    assert floor_bound(i,q-1,p,h,A) == c[i]*(q-1)-ell
                    for a in range(min(100,p**(gap(i,h,A)+1))):
                        assert c[i]*a-vfac(a,p) <= c[i]*terminal[i]-vfac(terminal[i],p)
                S = sum(c[i] if i in A else r[i] for i in range(h))
                c2 = F(p,p*p-1)
                upper = F(4*len(A)*(h-len(A)),h)*c2
                alternating = h%2==0 and all((i in A)!=((i+1)%h in A) for i in range(h))
                assert S <= upper
                assert (S == upper) == alternating
                assert sum(c[i] for i in A) == sum(r[i] for i in range(h) if i not in A)
                arithmetic_count += 1
                spectral_count += 1

    exact_cases = []
    configs = [(2,2,{0},16), (2,3,{0},64), (2,3,{1,2},8),
               (2,4,{0,1},16), (2,4,{0,2},16), (2,5,{0,1,3},32),
               (3,2,{0},9)]
    for p,h,A,N in configs:
        q = p**h
        r,c = weights(p,h,A)
        ell = h-len(A)
        terminal = {a:p**gap(a,h,A)-1 for a in A}
        for variant in ('one','higher_witt'):
            for i in sorted(A):
                E = exponential_direction(p,h,A,i,N,variant)
                for j in A:
                    for n in range(1,N+1):
                        actual = vp(factorial(n)*E[j][n],p)
                        if actual is not None:
                            assert actual >= floor_bound(i,n,p,h,A)
                sharp = []
                n = 1
                while n <= N:
                    actual = vp(factorial(n)*E[i][n],p)
                    expected = c[i]*(n-1)
                    assert actual == expected
                    sharp.append({'n':n,'valuation':actual})
                    n *= q
                witness = [F(1)]+[F(0)]*N
                for a in A:
                    witness = mul(witness,power(E[a],terminal[a],N),N)
                actual = vp(factorial(q-1)*witness[q-1],p)
                expected = c[i]*(q-1)-ell
                assert actual == expected
                # Deliberately too strong bounds must be rejected by exact data.
                assert actual < c[i]*(q-1)-(ell-1)
                exact_cases.append({'p':p,'h':h,'A':sorted(A),'direction':i,
                                    'units':variant,'truncation':N,'q_power_sharpness':sharp,
                                    'common_witness_valuation':actual,
                                    'loss_ell_minus_one_must_fail':True})

    result = {'utc':datetime.now(timezone.utc).isoformat(),
              'role':'finite controls only; no universal theorem is inferred from enumeration',
              'arithmetic_type_cases':arithmetic_count,'spectral_type_cases':spectral_count,
              'exact_series_cases':exact_cases,
              'must_fail_controls':{
                  'loss_ell_minus_one':'rejected by every exact witness above',
                  'extra_one_in_q_power_valuation':'rejected by every q-power sharpness datum',
                  'nonalternating_spectral_equality':'rejected in every enumerated nonalternating type',
                  'ordinary_derivative_integrality_of_T':'leading coefficient is 1 divided by p^v_p(N!); Hasse interpretation required'}}
    destination = OUT/'CYCLIC_ISOLATED_CONTROLS.json'
    destination.write_text(json.dumps(result,indent=2)+'\n')
    data = destination.read_bytes()
    print(json.dumps({'path':str(destination),'bytes':len(data),
                      'sha256':hashlib.sha256(data).hexdigest(),
                      'arithmetic_cases':arithmetic_count,'exact_series_cases':len(exact_cases)}))


if __name__ == '__main__':
    controls()
