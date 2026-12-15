"""Exact trace-adjoint check by matrix solution and exhaustive pairing tests.

The matrix method does not insert the claimed tensor-adjoint sign. A second
method tests the proposed outputs against all small integral linear combinations.
Wrong unsigned and constant-sign formulas are deliberate negative controls.
"""
from fractions import Fraction as Q
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]

def product(a, b, degrees):
    if a & b:
        return 0, 0
    parity = sum(degrees[i] * degrees[j]
                 for i in range(len(degrees)) for j in range(i)
                 if a >> i & 1 and b >> j & 1)
    return a | b, (-1) ** parity

def trace_pairing(degrees):
    n = 1 << len(degrees)
    top = n - 1
    return [[Q(sign if mask == top else 0)
             for b in range(n)
             for mask, sign in [product(a, b, degrees)]]
            for a in range(n)]

def transpose(a):
    return list(map(list, zip(*a)))

def matmul(a, b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)]
            for row in a]

def solve(a, b):
    n = len(a)
    c = [list(row)+list(rhs) for row,rhs in zip(a,b)]
    for k in range(n):
        pivot = next(i for i in range(k,n) if c[i][k])
        c[k],c[pivot] = c[pivot],c[k]
        scalar = c[k][k]
        c[k] = [v/scalar for v in c[k]]
        for i in range(n):
            if i != k:
                scalar = c[i][k]
                c[i] = [x-scalar*y for x,y in zip(c[i],c[k])]
    return [row[n:] for row in c]

def bilinear(x, p, y):
    return sum(x[i]*p[i][j]*y[j]
               for i in range(len(x)) for j in range(len(y)))

def apply(a, x):
    return [sum(ai*xi for ai,xi in zip(row,x)) for row in a]

def small_vectors(n):
    import itertools
    return list(itertools.product((-1,0,1), repeat=n))

def run(first_degree):
    target = trace_pairing([first_degree,1])
    source = trace_pairing([1])
    pull = [[Q(1),Q(0),Q(0),Q(0)],
            [Q(0),Q(0),Q(1),Q(0)]]
    computed = solve(target, matmul(transpose(pull),source))
    proposed = [[Q(0),Q(0)], [Q((-1)**first_degree),Q(0)],
                [Q(0),Q(0)], [Q(0),Q(1)]]
    assert computed == proposed
    checked = 0
    for test in small_vectors(4):
        for value in small_vectors(2):
            assert bilinear(test,target,apply(proposed,value)) == \
                   bilinear(apply(pull,test),source,value)
            checked += 1
    return {'first_generator_degree':first_degree,
            'pairing_matrix':target,'adjoint_matrix':computed,
            'exhaustive_pairing_checks':checked}

def main():
    odd,even = run(1),run(2)
    p = trace_pairing([1,1])
    # First input 1, tested against y: source pairing is +1.
    unsigned = bilinear([0,0,1,0],p,[0,1,0,0])
    # Second input y, tested against 1: source pairing is +1.
    constant_negative = bilinear([1,0,0,0],p,[0,0,0,-1])
    assert unsigned == -1 and constant_negative == -1
    result = {'status':'passed','methods':['exact rational Gaussian elimination',
              'exhaustive pairing identities on small integral vectors'],
              'cases':[odd,even],
              'negative_controls':{'unsigned_first_input':unsigned,
                'constant_negative_second_input':constant_negative,
                'required_source_value':1}}
    encoded = json.dumps(result,indent=2,default=lambda x:
                         int(x) if x.denominator == 1 else str(x))+'\n'
    (ROOT/'records/ODD_TRACE_CHECKS.json').write_text(encoded)
    print(encoded)

if __name__ == '__main__':
    main()
