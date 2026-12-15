#!/usr/bin/env python3
"""Exact controls for the post-FINAL weighted detector; no rank sweep."""
from math import comb, ceil
from pathlib import Path
import json
import sympy as sp


def parity_size(m, b):
    r = (b + 1) // 2
    q = (m - 1) // b
    epsilon = int(b % 2 == 0 and m % b == 0)
    return (r*m - r*(r-1) + (r-1) + (q+1)*m
            - b*q*(q+1)//2 + (b-1)*q + epsilon - 1)


def npar(m):
    return min((parity_size(m, b), b) for b in range(1, m+1))


def mixed(m, k, s):
    return min((comb(m+p,p)*comb(5-k+u,u)
                + comb(m+k-2-p,k-2-p)*comb(5-k+s-1-u,s-1-u)-1,
                p,u)
               for p in range(k-1) for u in range(s))


def qcut(n):
    return 8 if n <= 20 else 9 if n <= 25 else 10


def check_witness(m, n, d, lam):
    s, a, b = lam[1:]
    tau=s+a+b; L=s+tau; h=(d+1)//2
    t=lam[0]-d*(n-m)
    branch=4+max(0,2+(m-1)//h-a)+max(0,qcut(m)+1-b)
    old=1+(s-1)*((min(d,L)+1)//2)
    new=1+(s-1)*((min(d,tau)+1)//2)
    trees=[mixed(m,k,lam[k-1])[0] for k in (2,3,4)]
    par=npar(m)
    prior={
      'partition':list(lam)==sorted(lam,reverse=True),
      'total_weight':sum(lam)==n*d,
      'm_at_least_17':m>=17,
      'square_threshold':n*n>2*m*m-m+1,
      'below_parity':n<par[0],
      'degree_at_least_6':d>=6,
      'fourth_part':b>=4,
      'binary_direct':a>=qcut(n)+1,
      'enhanced_branch':t>=branch,
      'mixed_trees':all(n<x for x in trees),
      'old_paired':n<old,
    }
    assert all(prior.values()), prior
    assert n>=new
    return {'m':m,'n':n,'d':d,'lambda':list(lam),'tau':tau,'L':L,
            'square_margin':n*n-(2*m*m-m+1),'Npar':par[0],
            'Npar_b':par[1],'T234':trees,'t':t,'branch_required':branch,
            'old_paired':old,'weighted_paired':new,'prior_checks':prior}


def compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for first in range(total+1):
        for rest in compositions(total-first,length-1):
            yield (first,)+rest


def main():
    counts=0
    for s in range(1,6):
        for d in range(1,9):
            for exponents in compositions(d,s+1):
                tau=sum(i*e for i,e in enumerate(exponents))
                assert exponents[0]>=max(0,d-tau)
                counts+=1
    c0,c1,c2=sp.symbols('c0 c1 c2')
    N=6; r=2
    discriminant=2*N*c0*c2-(N-1)*c1**2
    F=sp.expand(c0*discriminant**r)
    raising=sp.expand(N*c0*sp.diff(F,c1)+(N-1)*c1*sp.diff(F,c2))
    assert raising==0
    assert sp.Poly(F,c0).terms()[-1][0][0]==1
    assert sp.expand(F).coeff(c0,1)==25*c1**4
    assert sp.expand(F).coeff(c0,1)!=0  # Must fail: divisibility by c0^2.
    witness=check_witness(1656,2342,160,(374600,40,40,40))
    # The ambient bracket witness has 160 columns, first four in Delta_1234^40.
    coldegrees=[40+(2342-40)]*4+[2342]*156
    weight=[40+4*(2342-40)+156*2342,40,40,40]
    assert coldegrees==[2342]*160 and weight==witness['lambda']
    assert 40%2==(2342-40)%2==2342%2==0
    result={
      'status':'PASS; exact arithmetic; controls do not replace the proof',
      'weighted_monomials_checked':counts,
      'sharp_HW_control':{'n':N,'d':2*r+1,'lambda':[26,4,0,0],
                         'polynomial':str(F),'raising_derivative':str(raising),
                         'exact_top_coefficient_divisibility':1,
                         'must_fail_tau_minus_one':True},
      'strict_ambient_sector_witness':witness,
      'ambient_witness':{'columns':160,'all_column_degrees':2342,
                         'weight':weight,'even_exponents':[40,2302,2342],
                         'permanent_positivity_claimed':False}
    }
    out=Path('SERIES_BOOK_I/TOME_I_B/records/independent/GCT_FOUR_ROW_ISOLATED_RESIDUAL_02/WEIGHTED_DETECTION_CONTROLS_01.json')
    out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
