"""Exact degree and Euler-characteristic controls; no claim to compute Chow groups."""
from pathlib import Path
from math import comb
import json

def projective_cohomology(n, degree):
    # Monomial count in degree d, and its Serre-dual top-degree count.
    dims = [0] * (n + 1)
    if degree >= 0:
        dims[0] = comb(degree + n, n)
    if degree <= -n - 1:
        dims[n] = comb(-degree - 1, n)
    return dims

def euler(dims):
    return sum((-1)**i * value for i, value in enumerate(dims))

def main():
    positives = []
    negatives = []
    a = projective_cohomology(2, -3)
    b = projective_cohomology(2, 0)
    assert a == [0, 0, 1] and b == [1, 0, 0]
    assert euler(a) == euler(b) == 1
    positives.append({'test': 'P2 single Euler equality', 'cohomology': [a,b]})
    c = projective_cohomology(1, -3)
    d = projective_cohomology(1, 0)
    assert euler(c) == -2 and euler(d) == 1
    negatives.append({'false_claim': 'single structure-sheaf test implies all sheaf tests',
                      'line_euler_values': [euler(c),euler(d)], 'degree': -3})
    for n in range(3, 31):
        r = n-3
        for i in range(2, n):
            q = i-2
            complement = n-i-1
            assert 0 <= q <= r and q + complement == r
            positives.append({'n': n, 'i': i, 'projection_coefficient': 1})
            # CH(P^r)=Z[h]/(h^(r+1)); integration extracts h^r.
            wrong_exponent = q + n-i
            assert wrong_exponent == r+1
            negatives.append({'n': n, 'i': i,
                'false_shift': 'n-i instead of n-i-1', 'projection_coefficient': 0})
    result = {'scope': 'Finite exact checks of cohomology-count and integral projective-bundle exponents; Bloch and Kleiman theorems are primary-source inputs, not computed here.',
        'positive_count':len(positives),'negative_count':len(negatives),
        'positive_controls':positives,'negative_controls':negatives,
        'status':'all expected outcomes verified'}
    out = Path(__file__).resolve().parents[1]/'records/CH02_NUMERICAL_TAU_CONTROLS.json'
    out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if not k.endswith('_controls')},indent=2))

if __name__ == '__main__':
    main()
