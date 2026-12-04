"""Exact arithmetic and independent finite orbit checks for unit111.

The general Hodge and ramification arguments are read proofs, not inferred
from this finite certificate. The output checks only the displayed examples.
"""
from pathlib import Path
import json, fractions, math
F = fractions.Fraction

def prime_factors(n):
    out = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out

def index(n):
    r = F(n*n, 2)
    for p in prime_factors(n):
        r *= 1-F(1, p*p)
    assert r.denominator == 1
    return r.numerator

report = {}
report['index_examples'] = {str(n): index(n) for n in (25,50,75,37,74,1110)}
assert [index(n)//60 for n in (25,50,75)] == [5,15,40]
report['constants'] = {
    str(p): {'gonality': str(F(p-1,12*(p*p+1))),
             'density': str(F(p-1,12*(p+1)**2))}
    for p in (2,3,5,7)
}
assert [F((p-1)*index(37),12*(p+1)**2) for p in (2,3,5)] == [F(19,3),F(57,8),F(19,3)]
assert F(6*index(1110),index(37)) == 3456
assert F(6*index(1110),12*64) == 3078
assert F(index(74),96) == F(171,8)
report['level1110'] = {'lift_upper':3456, 'density_lower':3078}
report['cyclic_subgroups'] = {}
for k in range(1,6):
    n = 2**k
    primitive = [(a,b) for a in range(n) for b in range(n)
                 if math.gcd(math.gcd(a,b),n)==1]
    groups = {tuple(sorted((t*a%n,t*b%n) for t in range(n)))
              for a,b in primitive}
    assert len(groups) == 3*2**(k-1)
    assert index(37*n) == 684*3*4**(k-1)
    report['cyclic_subgroups'][str(k)] = len(groups)
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report))
