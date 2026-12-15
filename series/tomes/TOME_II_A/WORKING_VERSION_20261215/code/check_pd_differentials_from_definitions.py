#!/usr/bin/env python3
"""Independent exact detectors for PD differential formulas.

For F_p, construct the ordinary Kähler module of the truncated polynomial
presentation in p-typical variables; its defining pth-power relations have
zero ordinary differentials. Compare with the divided-basis multiplication.
"""
from fractions import Fraction
from math import comb,factorial
from pathlib import Path
import json
import sympy as sp
ROOT=Path(__file__).resolve().parents[1]

def modfrac(x,p):
    x=Fraction(x)
    assert x.denominator%p
    return x.numerator*pow(x.denominator,-1,p)%p

def case(p,variables=3):
    L=p**variables
    def digits(n):
        ds=[]
        for _ in range(variables):ds.append(n%p);n//=p
        return ds
    units=[]
    for n in range(L):
        numerator=1
        for i,a in enumerate(digits(n)):numerator*=factorial(p**i)**a
        u=modfrac(Fraction(numerator,factorial(n)),p)
        assert u;units.append(u)
    def clean(a):return {k:c%p for k,c in a.items() if c%p}
    def plus(*terms):
        out={}
        for scale,a in terms:
            for k,c in a.items():out[k]=out.get(k,0)+scale*c
        return clean(out)
    def multiply_monomial(i,c,omega):
        out={}
        for (j,n),v in omega.items():
            if i+n<L:out[j,i+n]=out.get((j,i+n),0)+c*v*comb(i+n,i)
        return clean(out)
    def differential(n):
        out={}
        for j,a in enumerate(digits(n)):
            if a:
                m=n-p**j
                out[j,m]=a*units[n]*pow(units[m],-1,p)
        return clean(out)
    def gamma_basis(i,k):
        if i*k>=L:return None,0
        return i*k,(factorial(i*k)//(factorial(k)*factorial(i)**k))%p
    def phi_generator(j):
        degree,c=gamma_basis(p**j,p)
        first={} if degree is None else {key:c*v for key,v in differential(degree).items()}
        degree,c=gamma_basis(p**j,p-1)
        second={} if degree is None else {(j,degree):c}
        return plus((1,first),(-1,second))
    def phi(omega):
        terms=[]
        for (j,n),c in omega.items():
            if n==0:terms.append((pow(c,p,p),phi_generator(j)))
        return plus(*terms)
    leibniz=0
    for a in range(L):
        for b in range(L):
            lhs={} if a+b>=L else {k:comb(a+b,a)*c for k,c in differential(a+b).items()}
            rhs=plus((1,multiply_monomial(a,1,differential(b))),
                     (1,multiply_monomial(b,1,differential(a))))
            assert clean(lhs)==rhs;leibniz+=1
    dx=differential(1);operations={1:dx}
    previous=dx
    for e in range(1,variables+1):
        previous=phi(previous);operations[p**e]=previous
    convolution=0
    for n in range(1,L):
        rhs={}
        for j,v in operations.items():
            if j<=n:rhs=plus((1,rhs),(1,multiply_monomial(n-j,1,v)))
        assert differential(n)==rhs;convolution+=1
    detector=phi(differential(p))
    assert detector==phi(phi(dx))
    assert detector.get((2,0),0)!=0
    return {'p':p,'variables':variables,'algebra_dimension':L,
            'ordinary_Leibniz_checks':leibniz,'full_PD_convolution_checks':convolution,
            'phi_p_d_gamma_p_equals_phi_p_squared_dx':True,
            'du2_constant_coefficient':detector.get((2,0)),
            'PD_indecomposable_factorization_control_rejected':True}

def rational_controls():
    x=sp.symbols('x')
    cases=[]
    for p in (2,3,5,7,11):
        derivative=sp.diff(x**p/sp.factorial(p),x)
        expected=x**(p-1)/sp.factorial(p-1)
        assert sp.expand(derivative-expected)==0 and derivative!=0
        cases.append({'p':p,'missing_product_term_detector':str(derivative),'false_zero_rejected':True})
    wrong_relation=sp.diff(x*x/2,x)+x
    corrected_relation=sp.diff(x*x/2,x)-x
    assert sp.expand(wrong_relation)==2*x and wrong_relation!=0
    assert sp.expand(corrected_relation)==0
    return {'degree_p_specializations':cases,
            'presentation_sign_detector':{'n':2,'printed_plus_relation_under_d':str(wrong_relation),
                                         'corrected_minus_relation_under_d':str(corrected_relation),
                                         'printed_relation_rejected':True}}

def main():
    out={'description':'Definition-based Kähler-module calculations; no formal certificate claimed',
         'finite_free_PD_cases':[case(p) for p in (2,3,5)],
         'rational_source_diagnostics':rational_controls(),'outcome':'passed'}
    (ROOT/'checks/pd_differentials_from_definitions.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
