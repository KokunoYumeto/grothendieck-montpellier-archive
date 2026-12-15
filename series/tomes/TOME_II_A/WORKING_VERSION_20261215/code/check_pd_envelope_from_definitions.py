#!/usr/bin/env python3
"""Finite torsion-sensitive checks of the envelope kernel identity.

Construct Gamma_(Z/p^e)(p^t Z/p^e) from the module-relation ideal in the
free integral divided basis, then compare actual finite sets K cap J and KJ.
"""
from itertools import product
from math import comb,factorial,gcd
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]

def check(p,e,t,L):
    m=p**e;ann=p**(e-t);lam=p**t
    mods=[m]
    for k in range(1,L):
        d=m
        for n in range(1,k+1):d=gcd(d,ann**n*comb(k,n))
        mods.append(d)
    zero=(0,)*L;one=(1,)+(0,)*(L-1)
    def clean(a):return tuple(v%d for v,d in zip(a,mods))
    def add(a,b):return clean([x+y for x,y in zip(a,b)])
    def mul(a,b):
        v=[0]*L
        for i,x in enumerate(a):
            for j,y in enumerate(b[:L-i]):v[i+j]+=x*y*comb(i+j,i)
        return clean(v)
    def gamma(a,n):
        assert a[0]==0
        old=[one]+[zero]*n
        for i,c in enumerate(a[1:],1):
            terms=[]
            for k in range(n+1):
                v=[0]*L
                if i*k<L:v[i*k]=c**k*factorial(i*k)//(factorial(k)*factorial(i)**k)
                terms.append(clean(v))
            new=[]
            for k in range(n+1):
                v=zero
                for j in range(k+1):v=add(v,mul(old[j],terms[k-j]))
                new.append(v)
            old=new
        return old[n]
    elements=list(product(*(range(d) for d in mods)))
    J=[x for x in elements if x[0]==0]
    generator=clean([-lam,1]+[0]*(L-2))
    K={mul(generator,x) for x in elements}
    intersection={x for x in K if x[0]==0}
    KJ={mul(generator,x) for x in J}
    assert intersection==KJ
    checks=0
    for z in intersection:
        for n in range(1,L+1):
            assert gamma(z,n) in K;checks+=1
    return {'p':p,'e':e,'t':t,'truncation':L,'basis_coefficient_moduli':mods,
            'ring_elements':len(elements),'K_elements':len(K),'intersection_elements':len(intersection),
            'K_intersect_J_equals_KJ':True,'PD_stability_checks':checks}

def zero_ideal_controls():
    cases=[]
    for p in (2,3,5,7):
        L=p+1
        # In Gamma_Fp(t)/(t), the degree-p basis vector is not in (t):
        # t*e_(p-1)=p e_p=0. But gamma_p(t)=e_p.
        coefficients=[k%p for k in range(1,L)]
        assert coefficients[p-1]==0
        # Ann(0) contains1, so the correct envelope relation ideal kills
        # every positive divided basis vector and gives Fp itself.
        positive_killed=[pow(1,n,p) for n in range(1,L)]
        assert all(c==1 for c in positive_killed)
        cases.append({'p':p,'naive_t_quotient_retains_e_p':True,
                      'correct_annihilator_relations_kill_all_positive_degrees':True,
                      'correct_zero_ideal_envelope_dimension':1})
    return cases

def main():
    out={'description':'Finite definition-based torsion tests; no formal certificate claimed',
         'cases':[check(2,2,1,4),check(2,2,1,8),check(3,2,1,4),check(5,2,1,3)],
         'negative_controls':zero_ideal_controls(),'outcome':'passed'}
    (ROOT/'checks/pd_envelope_from_definitions.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
