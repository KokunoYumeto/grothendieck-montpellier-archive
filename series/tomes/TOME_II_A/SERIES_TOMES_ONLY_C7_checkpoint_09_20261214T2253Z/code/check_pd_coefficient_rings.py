#!/usr/bin/env python3
"""Definition-based tests of finite PD rings and canonical weight bounds.

Homogeneous multiplication is constructed from the free PD definition, and
the proposed shifted coefficient ideals are compared to its actual matrices.
SymPy Smith normal form supplies a second invariant calculation.
"""
from fractions import Fraction
from itertools import product
from math import comb, factorial
import json
from pathlib import Path
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

ROOT = Path(__file__).resolve().parents[1]


def vp(x, p):
    x = Fraction(x)
    if not x:
        return 10**9
    a, b = abs(x.numerator), x.denominator
    out = 0
    while a % p == 0:
        a //= p; out += 1
    while b % p == 0:
        b //= p; out -= 1
    return out


def mul(a, b, limit):
    out = {}
    for i, ai in a.items():
        for j, bj in b.items():
            if i+j < limit:
                out[i+j] = out.get(i+j, 0) + ai*bj*comb(i+j, i)
    return {i: x for i, x in out.items() if x}


def gamma(a, k, limit):
    assert 0 not in a, "The chosen lift must lie in the positive PD ideal"
    polys = [{0: Fraction(1)}] + [{} for _ in range(k)]
    for i, ai in a.items():
        terms = []
        for j in range(k+1):
            terms.append({i*j: ai**j * Fraction(factorial(i*j), factorial(j)*factorial(i)**j)}
                         if i*j < limit else {})
        new = [{} for _ in range(k+1)]
        for u in range(k+1):
            for v in range(k+1-u):
                for n, value in mul(polys[u], terms[v], limit).items():
                    new[u+v][n] = new[u+v].get(n, 0) + value
        polys = new
    return {i: x for i, x in polys[k].items() if x}


def modp(x, p):
    x = Fraction(x)
    return x.numerator % p * pow(x.denominator % p, -1, p) % p


def rank_mod(a, p):
    a = [[modp(x, p) for x in row] for row in a]
    n = len(a); m = len(a[0]) if n else 0; rank = 0
    for j in range(m):
        pivot = next((i for i in range(rank,n) if a[i][j]), None)
        if pivot is None: continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][j], -1, p)
        a[rank] = [v*inv % p for v in a[rank]]
        for i in range(n):
            if i != rank and a[i][j]:
                c=a[i][j];a[i]=[(x-c*y)%p for x,y in zip(a[i],a[rank])]
        rank += 1
        if rank == n: break
    return rank


def digits(n,p,nu):
    out=[]
    for _ in range(nu+1):
        out.append(n%p);n//=p
    return out


def ring_case(p,nu):
    size=p**(nu+1)
    lambdas=[Fraction(p**(p**i),factorial(p**i)) for i in range(nu+1)]
    columns=[]
    for n in range(size):
        v={0:Fraction(1)}
        for i,a in enumerate(digits(n,p,nu)):
            for _ in range(a):v=mul(v,{p**i:Fraction(1),0:-lambdas[i]},size)
        columns.append([sp.Rational(v.get(j,0)) for j in range(size)])
    change=sp.Matrix.hstack(*(sp.Matrix(v) for v in columns))
    inverse=change.inv()
    operators=[]
    homogeneous=[]
    for i,lam in enumerate(lambdas):
        op=sp.zeros(size)
        for j in range(size):
            op[j,j]=-sp.Rational(lam)
            if j+p**i<size:op[j+p**i,j]=comb(j+p**i,j)
        homogeneous.append(op)
        operators.append(inverse*op*change)
    C=nu+p*vp(lambdas[-1],p)
    checks=[]
    for r in range(nu+1):
        powers=[C-r]
        for n in range(1,size):
            first=next(i for i,a in enumerate(digits(n,p,nu)) if a)
            powers.append(max(first-r,0))
        op=sp.Matrix.hstack(*operators[:r+1])
        scaled=[[Fraction(op[i,j])/p**powers[i] for j in range(op.cols)] for i in range(size)]
        assert all(vp(x,p)>=0 for row in scaled for x in row)
        assert rank_mod(scaled,p)==size
        checks.append({'r':r,'rows':size,'columns':op.cols,'coefficient_ideal_equal':True,
                       'constant_exponent':C-r})
    smith=smith_normal_form(homogeneous[0],domain=sp.ZZ)
    valuations=sorted(vp(smith[i,i],p) for i in range(size))
    expected=sorted([C]+[next(i for i,a in enumerate(digits(n,p,nu)) if a)
                            for n in range(1,size)])
    assert valuations==expected
    assert sum(valuations)==size
    # A proposed scalar annihilator one p-power too large cannot contain the
    # actual relation lattice. One too small cannot generate it after scaling.
    wrong_powers=[C+1]+expected[1:]
    good=[C]+[next(i for i,a in enumerate(digits(n,p,nu)) if a) for n in range(1,size)]
    wrong=[[Fraction(operators[0][i,j])/p**(good[i]+(i==0)) for j in range(size)] for i in range(size)]
    wrong_integral=all(vp(x,p)>=0 for row in wrong for x in row)
    wrong_equal=wrong_integral and rank_mod(wrong,p)==size
    assert not wrong_equal
    return {'p':p,'nu':nu,'dimension':size,'quotients':checks,
            'smith_p_valuations':valuations,'length':sum(valuations),
            'wrong_annihilator_control_rejected':True}


def compositions(n):
    if n==0:yield ()
    for i in range(1,n+1):
        if i==n:yield(i,)
        else:
            for rest in compositions(n-i):yield(i,)+rest


def factorial_vp(n,p):
    total=0
    while n:n//=p;total+=n
    return total


def weights():
    count=0;cutoffs=[]
    for p,t in product([2,3,5,7],[1,2,3]):
        for n in range(1,11):
            bound=t*n-factorial_vp(n,p)
            assert bound==vp(Fraction(p**(t*n),factorial(n)),p)
            for parts in compositions(n):
                coeff=Fraction(p**(t*n),1)
                for j in parts:coeff/=factorial(j)
                assert vp(coeff,p)>=bound;count+=1
        for N in range(1,13):
            delta=t*(p-1)-1
            if delta==0:
                if N>=2:
                    assert all(t*(2**j)-factorial_vp(2**j,2)==1<N for j in range(14))
                    cutoffs.append({'p':p,'t':t,'N':N,'finite':False,'tested_binary_obstructions':14})
                else:cutoffs.append({'p':p,'t':t,'N':N,'finite':True,'least_cutoff':1})
                continue
            safe=(N*(p-1)+delta-1)//delta
            bad=[n for n in range(1,safe) if t*n-factorial_vp(n,p)<N]
            K=1+max([0]+bad)
            assert all(t*n-factorial_vp(n,p)>=N for n in range(K,safe+30))
            if K>1:assert t*(K-1)-factorial_vp(K-1,p)<N
            cutoffs.append({'p':p,'t':t,'N':N,'finite':True,'least_cutoff':K,'analytic_safe_bound':safe})
    assert 3-factorial_vp(3,2)==2 and 4-factorial_vp(4,2)==1
    return {'exact_weight_compositions':count,'cutoffs':cutoffs,
            'monotone_filtration_control_rejected':True}


def main():
    cases=[(2,n) for n in range(5)]+[(3,n) for n in range(3)]+[(5,n) for n in range(2)]+[(7,0)]
    rings=[ring_case(p,n) for p,n in cases]
    g=gamma({2:Fraction(1),1:Fraction(-1)},2,4)
    residue=sum(c*Fraction(2**n,factorial(n)) for n,c in g.items())
    assert residue==-2 and modp(residue,2)==0 and residue.numerator%4==2
    result={'method':'Free-PD multiplication from factorial/binomial definitions; exact rational basis change; independent Smith invariants',
            'rings':rings,'ordinary_not_pd_quotient':{'gamma2_lift':{str(k):str(v) for k,v in g.items()},
                'image_after_theta_quotient':str(residue),'nonzero_mod_4':True},
            'canonical_weight_tests':weights(),
            'scope':'Finite exact tests and negative controls; arbitrary-base proof remains mathematical, not a formal certificate.'}
    (ROOT/'checks/pd_coefficient_rings.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'rings':len(rings),'ordinary_quotients':sum(len(x['quotients']) for x in rings),
                      'all_passed':True,'output':'checks/pd_coefficient_rings.json'}))


if __name__=='__main__':main()
