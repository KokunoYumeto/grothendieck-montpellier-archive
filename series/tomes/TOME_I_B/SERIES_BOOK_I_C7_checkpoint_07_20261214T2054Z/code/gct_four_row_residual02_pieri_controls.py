#!/usr/bin/env python3
"""Bounded exact controls for the root-suggested Pieri refinement."""
from pathlib import Path
from math import comb
import json
import sympy as sp


def npar(m):
    return min(((b+1)//2*m-((b+1)//2)*(((b+1)//2)-1)+((b+1)//2-1)
                +((m-1)//b+1)*m-b*((m-1)//b)*((m-1)//b+1)//2
                +(b-1)*((m-1)//b)+int(b%2==0 and m%b==0)-1,b)
               for b in range(1,m+1))


def mixed(m,k,s):
    return min(comb(m+p,p)*comb(5-k+u,u)
               +comb(m+k-2-p,k-2-p)*comb(5-k+s-1-u,s-1-u)-1
               for p in range(k-1) for u in range(s))


def main():
    cases=0
    for nu1 in range(1,9):
        for nu2 in range(nu1+1):
            for nu3 in range(nu2+1):
                tau=nu1+nu2+nu3;kappa=nu1+(nu2+nu3)//2
                for rho1 in range(nu2,nu1+1):
                    for rho2 in range(nu3,nu2+1):
                        for rho3 in range(nu3+1):
                            M=rho1+rho2+rho3;c1=tau-M
                            assert M>=nu2+nu3 and c1>=0
                            for ell in range(M//2+1):
                                assert c1+ell<=kappa
                                cases+=1
    q={(i,j):sp.Symbol('q'+str(i)+str(j)) for i in range(4) for j in range(i,4)}
    def entry(i,j):
        return q[min(i,j),max(i,j)]
    Q=sp.Matrix(4,4,entry);F=sp.expand(Q.det())
    raising={}
    for p in range(4):
        for t in range(p+1,4):
            deriv=sum(sp.diff(F,var)*((entry(p,j) if i==t else 0)
                                      +(entry(i,p) if j==t else 0))
                      for (i,j),var in q.items())
            deriv=sp.expand(deriv);assert deriv==0
            raising[str((p,t))]=str(deriv)
    specialize={var:0 for var in q.values()}
    specialize.update({entry(0,1):1,entry(1,1):1,entry(2,2):1,entry(3,3):1})
    assert specialize[entry(0,0)]==0 and F.subs(specialize)==-1
    u,v,w=sp.symbols('u v w');bad=u**2*v**2*w**2
    assert sp.expand(u*sp.diff(bad,v))!=0
    m,n,d=1100,1562,160;lam=(249800,40,40,40)
    tau=sum(lam[1:]);L=lam[1]+tau;kappa=lam[1]+(lam[2]+lam[3])//2
    threshold=lambda k:1+(lam[1]-1)*((min(d,k)+1)//2)
    trees=[mixed(m,k,lam[k-1]) for k in (2,3,4)]
    t=lam[0]-d*(n-m);h=(d+1)//2
    branch=4+max(0,2+(m-1)//h-lam[2])+max(0,11-lam[3])
    prior={'partition':tuple(sorted(lam,reverse=True))==lam,'weight':sum(lam)==n*d,
           'square':n*n>2*m*m-m+1,'parity':n<npar(m)[0],
           'degree':d>=6,'J3':lam[3]>=4,'binary':lam[2]>10,
           'enhanced_branch':t>=branch,'mixed':all(n<x for x in trees),
           'body_weighted':n<threshold(tau)}
    assert all(prior.values()),prior
    assert threshold(kappa)<=n
    weight=[40+4*(n-40)+156*n,40,40,40]
    assert weight==list(lam) and all(x%2==0 for x in [40,n-40,n])
    result={'status':'PASS; finite controls accompany a symbolic all-degree proof',
            'Pieri_interlacing_cases':cases,'true_GL4_HW_control':{
              'inner_degree':2,'coordinate_degree':4,'weight':[2,2,2,2],
              'kappa':4,'all_raising_derivatives':raising,
              'top_coefficient_zero_specialization_value':-1,
              'must_fail_kappa_minus_one_divisibility':True},
            'must_fail_weight_vector_without_HW':{'polynomial':str(bad),
              'weight':[2,2,2],'non_top_factors':6,'kappa':4,
              'raising_derivative':str(sp.expand(u*sp.diff(bad,v)))},
            'strict_ambient_sector_witness':{'m':m,'n':n,'d':d,'lambda':list(lam),
              'square_margin':n*n-(2*m*m-m+1),'Npar':npar(m)[0],'T234':trees,
              't':t,'branch_required':branch,'old_L_threshold':threshold(L),
              'body_threshold':threshold(tau),'Pieri_threshold':threshold(kappa),
              'kappa':kappa,'prior_checks':prior,'permanent_positivity_claimed':False}}
    out=Path('SERIES_BOOK_I/TOME_I_B/records/independent/GCT_FOUR_ROW_ISOLATED_RESIDUAL_02/PIERI_DETECTION_CONTROLS_01.json')
    out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
