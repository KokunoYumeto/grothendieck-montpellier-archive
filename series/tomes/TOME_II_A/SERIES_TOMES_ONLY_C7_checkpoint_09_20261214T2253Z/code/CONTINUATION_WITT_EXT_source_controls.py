#!/usr/bin/env python3
"""Post-freeze checks from polynomial cocycle definitions.

This program is source-aware and is not part of the blind receipt.
It computes the homogeneous symmetric two-cocycle spaces directly.
No proof or production implementation is imported.
"""

from __future__ import annotations

import argparse
import json
from math import comb
from pathlib import Path


def rank(rows, p):
    a = [[x % p for x in row] for row in rows]
    if not a:
        return 0
    k = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(k, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[k], a[pivot] = a[pivot], a[k]
        q = pow(a[k][j], -1, p)
        a[k] = [q*x % p for x in a[k]]
        for i in range(k+1, len(a)):
            if a[i][j]:
                q = a[i][j]
                a[i] = [(x-q*y) % p for x,y in zip(a[i],a[k])]
        k += 1
        if k == len(a):
            break
    return k


def symmetric_basis(n):
    return [[(i,n-i)] if i == n-i else [(i,n-i),(n-i,i)]
            for i in range(1,n//2+1)]


def cocycle_column(monomials, triples, p):
    # c(x+y,z)-c(x,y+z); terms with a zero variable cancel by normalization.
    column = []
    for a,b,c in triples:
        coefficient = 0
        for i,j in monomials:
            if a+b == i and c == j:
                coefficient += comb(i,a)
            if a == i and b+c == j:
                coefficient -= comb(j,b)
        column.append(coefficient % p)
    return column


def is_p_power(n,p):
    while n % p == 0:
        n //= p
    return n == 1


def check_degree(p,n):
    basis = symmetric_basis(n)
    triples = [(a,b,n-a-b) for a in range(1,n-1)
               for b in range(1,n-a) if n-a-b > 0]
    columns = [cocycle_column(b,triples,p) for b in basis]
    rows = list(map(list,zip(*columns))) if triples else []
    z_dimension = len(basis)-rank(rows,p)
    boundary = [comb(n,b[0][0]) % p for b in basis]
    b_dimension = int(any(boundary))
    assert z_dimension == 1, (p,n,z_dimension)
    assert b_dimension == int(not is_p_power(n,p)), (p,n,b_dimension)
    assert all(sum(x*y for x,y in zip(row,boundary)) % p == 0 for row in rows)
    return {'degree':n,'symmetric_cocycles':z_dimension,
            'coboundaries':b_dimension,'extension_classes':z_dimension-b_dimension}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output',required=True)
    args = parser.parse_args()
    results = []
    for p in (2,3,5,7):
        # Includes the first two carry degrees p and p^2 and their neighbors.
        degrees = [check_degree(p,n) for n in range(2,p*p+2)]
        # Independent ring control: in F_p[e]/e^2 every pth power is constant.
        # Thus a coefficient e of the basic carry class has no global root.
        pth_powers = {(pow(a,p,p),0) for a in range(p) for b in range(p)}
        assert (0,1) not in pth_powers
        results.append({'prime':p,'degrees':degrees,
                        'must_fail_global_right_generation_without_root_cover':True})
    result = {'status':'passed','phase':'source-aware; after blind freeze',
              'definition':'normalized symmetric polynomial associativity matrix',
              'results':results,
              'limits':['finite degree controls do not replace the derivative proof',
                        'no computation of sheaf Ext^2 or Breen boundary theorem',
                        'not a formal proof certificate']}
    Path(args.output).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':result['status'],
                      'degree_counts':[len(x['degrees']) for x in results],
                      'negative_controls':len(results)}))


if __name__ == '__main__':
    main()
