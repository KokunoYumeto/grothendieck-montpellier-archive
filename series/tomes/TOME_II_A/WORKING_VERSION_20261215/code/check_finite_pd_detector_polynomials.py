#!/usr/bin/env python3
"""Check the full finite-detector formula against PD axioms symbolically.

Arithmetic is in the actual monomial quotient algebra over a polynomial
coefficient ring in independent variables. Four primes are tested; the
general-prime assertion is proved separately. No source checker is imported.
"""
import json
import math
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
BASIS = [(0,0,0,0),(1,0,0,0),(0,1,0,0),(2,0,0,0),(1,1,0,0),
         (0,2,0,0),(0,0,1,0),(0,0,0,1),(0,0,1,1)]
INDEX = {x:i for i,x in enumerate(BASIS)}
PRODUCTS = {(i,j):INDEX.get(tuple(x+y for x,y in zip(a,b)))
            for i,a in enumerate(BASIS) for j,b in enumerate(BASIS)}
VARS = sp.symbols('a0:6 b0:6 r0:9')


def run(p):
    def norm(x):
        return sp.Poly(sp.expand(x), *VARS, modulus=p).as_expr() if x != 0 else sp.S.Zero
    zero = (sp.S.Zero,) * 9
    one = (sp.S.One,) + zero[1:]
    def add(a,b): return tuple(norm(x+y) for x,y in zip(a,b))
    def scale(a,c): return tuple(norm(c*x) for x in a)
    def mul(a,b):
        out = list(zero)
        for (i,j),k in PRODUCTS.items():
            if k is not None and a[i] != 0 and b[j] != 0:
                out[k] += a[i]*b[j]
        return tuple(norm(x) for x in out)
    def power(a,n):
        out = one
        while n:
            if n & 1: out = mul(out,a)
            n //= 2
            if n: a = mul(a,a)
        return out
    def gamma(z,n,omit_binary_mixed=False):
        assert z[:3] == zero[:3]
        if n == 0: return one
        if n == 1: return z
        a,b,c,d,e,f = z[3:]
        out = list(zero)
        if n == 2 and not (omit_binary_mixed and p == 2): out[8] += d*e
        if n == p:
            out[6] += a**p
            out[7] += c**p
        if n == p+1: out[8] += a**p*e+c**p*d
        if n == 2*p: out[8] += a**p*c**p
        return tuple(norm(x) for x in out)
    z = zero[:3]+tuple(VARS[:6])
    w = zero[:3]+tuple(VARS[6:12])
    r = tuple(VARS[12:])
    gz = [gamma(z,n) for n in range(2*p+1)]
    gw = [gamma(w,n) for n in range(2*p+1)]
    addition = scalar = product = iteration = weighted_zero = 0
    for n in range(4*p+1):
        rhs = zero
        for i in range(max(0,n-2*p),min(n,2*p)+1):
            rhs = add(rhs,mul(gz[i],gw[n-i]))
        assert gamma(add(z,w),n) == rhs
        addition += 1
    rz = mul(r,z)
    for n in range(2*p+1):
        assert gamma(rz,n) == mul(power(r,n),gz[n])
        scalar += 1
    for m in range(1,2*p+1):
        for n in range(1,2*p+1):
            assert mul(gz[m],gz[n]) == scale(gamma(z,m+n),math.comb(m+n,m))
            product += 1
            coefficient = math.factorial(m*n)//(math.factorial(m)*math.factorial(n)**m)
            assert gamma(gz[n],m) == scale(gamma(z,m*n),coefficient)
            iteration += 1
            if m+n > 2*p:
                assert mul(gz[m],gw[n]) == zero
                weighted_zero += 1
    # K^3=0 is checked from its actual basis multiplication, separately from gamma.
    for i in range(3,9):
        for j in range(3,9):
            for k in range(3,9):
                x = tuple(int(a==i) for a in range(9))
                y = tuple(int(a==j) for a in range(9))
                v = tuple(int(a==k) for a in range(9))
                assert mul(mul(x,y),v) == zero
    u = tuple(int(i==6) for i in range(9))
    v = tuple(int(i==7) for i in range(9))
    uv = mul(u,v)
    assert uv[8] == 1
    if p == 2:
        assert gamma(add(u,v),2,True) != add(add(gamma(u,2,True),gamma(v,2,True)),uv)
    return {'prime':p,'addition_polynomials':addition,'scalar_polynomials':scalar,
            'product_polynomials':product,'iteration_polynomials':iteration,
            'overweight_pair_products':weighted_zero,'triple_basis_products':216,
            'binary_omission_control':'rejected' if p==2 else 'not applicable'}


def main():
    result = {'description':'Universal coefficient polynomials in the actual nine-dimensional monomial algebra.',
              'cases':[run(p) for p in (2,3,5,7)],
              'scope':'Exact polynomial checks for the four listed primes; not a formal certificate or all-prime proof.',
              'outcome':'All PD axioms and uniform-weight checks passed; the known wrong binary operation fails.'}
    (ROOT/'checks/finite_pd_detector_polynomials.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__ == '__main__': main()
