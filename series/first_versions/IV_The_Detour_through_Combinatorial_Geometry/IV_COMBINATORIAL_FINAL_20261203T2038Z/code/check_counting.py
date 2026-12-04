#!/usr/bin/env python3
"""Independent exact examples for the relative-position and convolution chapters.

No numerical tolerance is used. The row enumeration is separate from the closed
coefficient formula. Its finite range is a consistency check, not a proof.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product, permutations
from math import factorial, gcd
from pathlib import Path
import json


def at_most_one_change(row):
    return sum(a != b for a, b in zip(row, row[1:])) <= 1


def allowed_rows(length):
    out = set()
    for sign in (-1, 1):
        for cut in range(length + 1):
            out.add((sign,) * cut + (-sign,) * (length - cut))
    for j in range(length):
        for sign in (-1, 1):
            row = (sign,) * j + (0,) + (-sign,) * (length - j - 1)
            if all(at_most_one_change(row[:j] + (s,) + row[j + 1:]) for s in (-1, 1)):
                out.add(row)
    return sorted(out)


def enumerate_contact_arrays(n):
    patterns = allowed_rows(n - 1)
    by_prefix = [{ } for _ in range(n)]
    for i in range(n):
        for row in patterns:
            by_prefix[i].setdefault(row[:i], []).append(row)
    matrix = [[None] * n for _ in range(n)]
    count = Counter()

    def rec(i, zeros):
        if i == n:
            count[zeros] += 1
            return
        prefix = tuple(matrix[i][j] for j in range(i))
        for row in by_prefix[i].get(prefix, []):
            for j in range(i + 1, n):
                matrix[i][j] = matrix[j][i] = row[j - 1]
            rec(i + 1, zeros + sum(row[j - 1] == 0 for j in range(i + 1, n)))
    rec(0, 0)
    assert all(v % 2 == 0 for v in count.values())
    return [count[j] // 2 for j in range(n // 2 + 1)]


def coefficient(n, j):
    p = n - 2 * j - 3
    two = Fraction(2**p) if p >= 0 else Fraction(1, 2**(-p))
    value = n * two * Fraction(factorial(n - j - 2), factorial(j) * factorial(n - 2 * j))
    value *= n * n + 3 * n - 6 * j - 4
    value -= n if j == 0 else 0
    assert value.denominator == 1
    return int(value)


def matchings(items):
    if not items:
        yield []
    else:
        a = items[0]
        for j in range(1, len(items)):
            b = items[j]
            for rest in matchings(items[1:j] + items[j+1:]):
                yield [(a, b)] + rest


def determinant(a, b, c):
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])


def sign(x):
    return (x > 0) - (x < 0)


def compatible_matching(points, pairs):
    n = len(points)
    mate = {a: b for a, b in pairs} | {b: a for a, b in pairs}
    def edge(i, j):
        return sign(determinant(points[i], points[j], points[mate[i]])) * sign(determinant(points[i], points[j], points[mate[j]]))
    labels = {0: 1}
    pending = [0]
    while pending:
        i = pending.pop()
        for j in range(n):
            if j in (i, mate[i]):
                continue
            expected = labels[i] * edge(i, j)
            if j in labels:
                if labels[j] != expected:
                    return False
            else:
                labels[j] = expected
                pending.append(j)
    return True


def cyclic_convolution(a, b):
    n = len(a)
    return [sum(a[y] * b[(x-y) % n] for y in range(n)) for x in range(n)]


def indicator(n, support):
    return [int(i in support) for i in range(n)]


def in_chain_cone(values, family):
    # A nonnegative function is in a nested-indicator cone exactly when every
    # nonempty positive level is one of its sets.
    return all(frozenset(i for i, v in enumerate(values) if v >= level) in family
               for level in set(values) - {0})


def check_c4():
    n = 4
    whole = frozenset(range(n))
    families = []
    for k in range(8):
        a = k // 2
        seeds = [{a}, {(a-1)%4,a,(a+1)%4}, whole] if k % 2 == 0 else [{a,(a+1)%4},whole]
        families.append([frozenset(s) for s in seeds])
    products = 0
    for a, fa in enumerate(families):
        for b, fb in enumerate(families):
            assert any(all(x <= y or y <= x for x in fa for y in
                           [frozenset((v+t)%4 for v in s) for s in fb]) for t in range(4))
            for A in fa:
                assert A == frozenset((a-v)%4 for v in A)
                assert frozenset((v+2)%4 for v in A) in families[(a+4)%8]
                for B in fb:
                    assert in_chain_cone(cyclic_convolution(indicator(n,A),indicator(n,B)),families[(a+b)%8])
                    products += 1
    f = [1,1,0,0]; h = [1,0,1,0]
    f2 = cyclic_convolution(f,f); h2 = cyclic_convolution(h,h)
    f3 = cyclic_convolution(f2,f); h3 = cyclic_convolution(h2,h)
    assert sum(sorted(h2,reverse=True)[:2]) > sum(sorted(f2,reverse=True)[:2])
    assert max(h3) > max(f3)
    return {'generator_products':products,'f_square':f2,'h_square':h2,'f_cube':f3,'h_cube':h3}


def check_two_point():
    trials = 0
    for n in range(2, 11):
        for m in range(1, n+1):
            best = 0
            for A0 in combinations(range(n),m):
                A=set(A0)
                for d in range(1,n):
                    r=len(A & {(a+d)%n for a in A})
                    defects=sum((a-d)%n not in A for a in A)
                    assert defects == m-r
                    best=max(best,r);trials+=1
            assert best == (m if gcd(m,n)>1 else m-1)
    return {'cyclic_orders':list(range(2,11)),'set_displacement_trials':trials}


def main():
    arrays={}
    for n in range(3,10):
        actual=enumerate_contact_arrays(n)
        expected=[coefficient(n,j) for j in range(n//2+1)]
        assert actual==expected,(n,actual,expected)
        assert sum((-1)**j*c for j,c in enumerate(actual))==1-n
        assert sum(j*(-1)**(j-1)*c for j,c in enumerate(actual) if j)==n*(n-1)
        genus=n+1+4*sum(((j-1)//2)*c for j,c in enumerate(actual) if j>=3 and j%2)
        arrays[n]={'coefficients':actual,'crosscaps':genus}
    point_sets=[[(t,t*t,1) for t in range(6)],[(1,0,1),(2,0,1),(0,1,1),(0,3,1),(1,1,1),(4,4,1)]]
    matching_results=[]
    for points in point_sets:
        assert all(determinant(*(points[i] for i in tri)) for tri in combinations(range(6),3))
        accepted=[p for p in matchings(list(range(6))) if compatible_matching(points,p)]
        matching_results.append({'accepted_count':len(accepted),'matchings':accepted,'crosscaps':7+4*len(accepted)})
    assert [r['accepted_count'] for r in matching_results]==[4,10]
    output={'status':'all exact checks passed','scope':'Finite examples only; not a formal certificate of universal theorems.',
            'contact_arrays':arrays,'six_line_matchings':matching_results,'c4_core_system':check_c4(),'two_point_overlap':check_two_point()}
    dest=Path(__file__).resolve().parents[1]/'audit'/'counting_checks.json'
    dest.write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))


if __name__=='__main__':
    main()
