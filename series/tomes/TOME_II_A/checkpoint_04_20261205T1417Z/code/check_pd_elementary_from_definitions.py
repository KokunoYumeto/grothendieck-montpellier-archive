#!/usr/bin/env python3
"""Finite PD algebra checks defined by universal integral multiplication.

The algebra has e_i*e_j=binomial(i+j,i)e_(i+j), truncated at degree L.
Divided powers of arbitrary elements are computed by addition and iteration
with exact integer coefficients before reduction modulo m.
"""
from itertools import product
from math import comb,factorial,gcd
from functools import lru_cache
from pathlib import Path
from fractions import Fraction
import json

ROOT=Path(__file__).resolve().parents[1]

def elementary_case(modulus,L):
    zero=(0,)*L;one=(1,)+(0,)*(L-1)
    def plus(a,b):return tuple((x+y)%modulus for x,y in zip(a,b))
    def times(a,b):
        c=[0]*L
        for i,x in enumerate(a):
            for j,y in enumerate(b[:L-i]):c[i+j]+=x*y*comb(i+j,i)
        return tuple(v%modulus for v in c)
    def scale(a,c):return tuple((c*v)%modulus for v in a)
    @lru_cache(None)
    def gamma(a,n):
        assert a[0]==0
        out=[one]+[zero]*n
        for degree,c in enumerate(a[1:],1):
            if not c:continue
            terms=[]
            for j in range(n+1):
                v=[0]*L
                if degree*j<L:
                    numerator=factorial(degree*j)
                    denominator=factorial(j)*factorial(degree)**j
                    assert numerator%denominator==0
                    v[degree*j]=c**j*(numerator//denominator)%modulus
                terms.append(tuple(v))
            updated=[]
            for j in range(n+1):
                v=zero
                for k in range(j+1):v=plus(v,times(out[k],terms[j-k]))
                updated.append(v)
            out=updated
        return out[n]
    elements=[(0,)+tail for tail in product(range(modulus),repeat=L-1)]
    @lru_cache(None)
    def exponential(a):
        v=zero
        for n in range(L):v=plus(v,gamma(a,n))
        return v
    @lru_cache(None)
    def logarithm(u):
        a=plus(u,scale(one,-1));v=zero
        for n in range(1,L):v=plus(v,scale(gamma(a,n),(-1)**(n-1)*factorial(n-1)))
        return v
    for a in elements:
        assert logarithm(exponential(a))==a
        u=plus(one,a)
        assert exponential(logarithm(u))==u
        assert gamma(a,L)==zero
    group_checks=0
    for a,b in product(elements,repeat=2):
        assert exponential(plus(a,b))==times(exponential(a),exponential(b))
        assert logarithm(times(plus(one,a),plus(one,b)))==plus(logarithm(plus(one,a)),logarithm(plus(one,b)))
        group_checks+=2
    return {'coefficient_modulus':modulus,'truncation_degree':L,'ideal_elements':len(elements),
            'inverse_checks':2*len(elements),'pointwise_vanishing_checks':len(elements),
            'group_law_checks':group_checks}

def padic_residue(x,p,modulus):
    x=Fraction(x)
    while x.denominator%p==0:
        # Fractions have been reduced, so this is not p-integral.
        raise ValueError('not integral')
    return x.numerator*pow(x.denominator,-1,modulus)%modulus

def digit_units():
    cases=[]
    for p in (2,3,5,7,11):
        checks=0
        for n in range(1,151):
            a=n;i=0;num=1;residue=1
            while a:
                d=a%p;a//=p
                num*=factorial(p**i)**d
                residue=residue*pow(factorial(d),-1,p)%p;i+=1
            u=Fraction(num,factorial(n))
            assert u.numerator%p and u.denominator%p
            assert padic_residue(u,p,p)==residue;checks+=1
        cases.append({'p':p,'unit_and_residue_checks':checks})
    assert padic_residue(Fraction(1,2),3,3)==2
    return {'cases':cases,'wrong_residue_one_control':{'p':3,'n':2,'actual':2,'rejected':True}}

def canonical_binary_control():
    values=[]
    for n in range(1,65):
        g=padic_residue(Fraction(2**n,factorial(n)),2,4)
        assert g==(2 if n&(n-1)==0 else 0)
        values.append(g)
    log_value=sum((-1)**(n-1)*factorial(n-1)*values[n-1] for n in range(1,65))%4
    assert log_value==0
    assert all(values[2**e-1]==2 for e in range(7))
    assert all((factorial(n-1)*values[n-1])%4==0 for n in range(3,65))
    return {'modulus':4,'tested_indices':64,'gamma_at_powers_of_two':[values[2**e-1] for e in range(7)],
            'weighted_log_of_3':log_value,'weighted_terms_vanish_from_index':3,
            'pointwise_gamma_vanishing_does_not_hold':True}

def prime_power(n,p):
    if n<1:return False
    while n%p==0:n//=p
    return n==1

def square_zero_control():
    out=[]
    for p in (2,3,5,7):
        checks=0
        # gamma_n(epsilon)=epsilon if n is a p-power, zero otherwise.
        # The multiplication axiom reduces to a binomial coefficient;
        # the iteration axiom is tested with its universal integer factor.
        for a,b in product(range(1,41),repeat=2):
            assert comb(a+b,a)*int(prime_power(a+b,p))%p==0
            coefficient=factorial(a*b)//(factorial(a)*factorial(b)**a)
            lhs=int(prime_power(a,p) and prime_power(b,p))
            rhs=coefficient*int(prime_power(a*b,p))%p
            assert lhs==rhs;checks+=2
        assert all(prime_power(p**e,p) for e in range(7))
        out.append({'p':p,'product_and_iteration_checks':checks,
                    'ordinary_ideal_square_zero':True,'nonzero_gamma_indices':[p**e for e in range(7)]})
    return out

def main():
    result={'description':'Finite definition-based computations; no formal certificate claimed',
            'truncated_algebras':[elementary_case(m,L) for m,L in ((2,7),(3,5),(5,4),(4,4))],
            'digit_units':digit_units(),'weighted_nilpotence_counterexample':canonical_binary_control(),
            'square_zero_nonterminating_PD':square_zero_control(),'outcome':'passed'}
    (ROOT/'checks/pd_elementary_from_definitions.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'outcome':result['outcome'],'algebras':result['truncated_algebras'],
                      'digit_unit_checks':sum(x['unit_and_residue_checks'] for x in result['digit_units']['cases']),
                      'square_zero_checks':sum(x['product_and_iteration_checks'] for x in result['square_zero_nonterminating_PD'])},indent=2))
if __name__=='__main__':main()
