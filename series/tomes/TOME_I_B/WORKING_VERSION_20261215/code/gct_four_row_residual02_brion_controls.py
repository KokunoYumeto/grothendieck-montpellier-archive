#!/usr/bin/env python3
"""Exact small tensor-map controls and exact main-gate witness; no extrapolation."""
from itertools import product
from collections import Counter
from math import comb
from pathlib import Path
import json
import sympy as sp


def tensor_map(r,a,b):
    source_counts=Counter(); target_counts=Counter(); joint=Counter()
    for word in product(range(r),repeat=a*b):
        src=tuple(sorted(tuple(Counter(word[i*a:(i+1)*a])[j] for j in range(r))
                         for i in range(b)))
        tgt=tuple(sorted(tuple(Counter(word[i*a+j] for i in range(b))[k] for k in range(r))
                         for j in range(a)))
        source_counts[src]+=1;target_counts[tgt]+=1;joint[tgt,src]+=1
    src=sorted(source_counts);tgt=sorted(target_counts)
    H=sp.Matrix([[sp.Rational(joint[t,s],source_counts[s]) for s in src] for t in tgt])
    Ds=sp.diag(*[sp.Rational(1,source_counts[s]) for s in src])
    Dt=sp.diag(*[sp.Rational(1,target_counts[t]) for t in tgt])
    return H,Ds,Dt


def npar(m):
    candidates=[]
    for b in range(1,m+1):
        r=(b+1)//2;q=(m-1)//b;eps=int(b%2==0 and m%b==0)
        N=r*m-r*(r-1)+(r-1)+(q+1)*m-b*q*(q+1)//2+(b-1)*q+eps-1
        candidates.append((N,b))
    return min(candidates)


def mixed(m,k,s):
    return min(comb(m+p,p)*comb(5-k+u,u)
               +comb(m+k-2-p,k-2-p)*comb(5-k+s-1-u,s-1-u)-1
               for p in range(k-1) for u in range(s))


def main():
    maps=[]
    for r,a,b in [(2,2,3),(3,2,3)]:
        H,Ds,Dt=tensor_map(r,a,b)
        reverse,Ds2,Dt2=tensor_map(r,b,a)
        assert Ds2==Dt and Dt2==Ds
        assert Dt*H==reverse.T*Ds
        rank=H.rank();reverse_rank=reverse.rank()
        assert rank==reverse_rank==H.rows
        if r==3:
            assert H.shape==(55,56) and rank==55
            assert H.cols-rank==1   # Must fail: surjective does not mean injective.
            assert reverse!=H.T    # Raw monomial bases have nontrivial Gram factors.
        maps.append({'r':r,'a':a,'b':b,'source_dimension':H.cols,
                     'target_dimension':H.rows,'rank':rank,'reverse_rank':reverse_rank,
                     'tensor_pairing_transpose':True,
                     'injective':rank==H.cols,'surjective':rank==H.rows})
    u=sp.symbols('u0:3');v=sp.symbols('v0:3');w=sp.symbols('w0:3')
    symbolic_diagonal=sp.diag(*[u[i]+2*v[i]-w[i] for i in range(3)])
    assert sp.expand(symbolic_diagonal.det()-sp.prod(u[i]+2*v[i]-w[i] for i in range(3)))==0
    bounds={}
    for d in range(2,11):
        N=(comb(d+3,3)+3)//4
        bounds[str(d)]={'N':N,'B':3*(d-1)*((d-1)*N+d)}
        if d>=6:
            bounds[str(d)]['N_Chow']=3*(d-1)*(1+(d-1)*N)-N+1
    assert bounds['6']['N']==21 and bounds['6']['B']==1665
    assert bounds['6']['N_Chow']==1570
    pigeonhole=[]
    for g in range(1,5):
        for A in range(1,5):
            z=sp.symbols('z0:'+str(g))
            delta=g*(A-1)+1
            power=sp.Poly(sp.expand(sum(z)**delta),*z)
            survives=[(mon,coef) for mon,coef in power.terms() if all(e<A for e in mon)]
            assert not survives
            previous=sp.Poly(sp.expand(sum(z)**(delta-1)),*z)
            top=previous.coeff_monomial(sp.prod(v**(A-1) for v in z))
            assert top>0  # Must fail at one exponent less, modulo (z_i^A).
            pigeonhole.append({'g':g,'A':A,'delta':delta,'remainder_zero':True,
                               'previous_top_coefficient':int(top)})
    m,n,d=200,1570,6;lam=(8420,600,300,100)
    tau=sum(lam[1:]);t=lam[0]-d*(n-m);h=(d+1)//2
    branch=4+max(0,2+(m-1)//h-lam[2])+max(0,11-lam[3])
    paired=1+(lam[1]-1)*((min(d,tau)+1)//2)
    trees=[mixed(m,k,lam[k-1]) for k in (2,3,4)]
    prior={'partition':tuple(sorted(lam,reverse=True))==lam,
           'weight':sum(lam)==n*d,'square':n*n>2*m*m-m+1,
           'parity':n<npar(m)[0],'degree':d>=6,'J3':lam[3]>=4,
           'binary':lam[2]>10,'enhanced_branch':t>=branch,
           'all_mixed':all(n<x for x in trees),'weighted_paired':n<paired}
    assert all(prior.values()),prior
    assert n>=bounds[str(d)]['N_Chow'] and n<bounds[str(d)]['B']
    # Bracket powers 100,200,300 of heights 4,3,2; fill six columns by x1 powers.
    bracket_degrees=[600,600,300,100,0,0]
    fills=[n-x for x in bracket_degrees]
    weight=[600+sum(fills),600,300,100]
    assert weight==list(lam) and all(x%2==0 for x in fills)
    result={'status':'PASS; small exact maps check arrows, not Brion asymptotics',
            'tensor_maps':maps,'must_fail_surjection_implies_injection':True,
            'must_fail_unweighted_transpose_in_monomial_bases':True,
            'symbolic_diagonal_chow_control':True,'primary_bounds':bounds,
            'pigeonhole_quotient_controls':pigeonhole,
            'strict_ambient_sector_witness':{'m':m,'n':n,'d':d,'lambda':list(lam),
              'Npar':npar(m)[0],'T234':trees,'t':t,'branch_required':branch,
              'weighted_paired_threshold':paired,'Brion_threshold':bounds[str(d)]['B'],
              'optimized_Chow_threshold':bounds[str(d)]['N_Chow'],
              'prior_checks':prior,'column_fills':fills,'weight':weight,
              'permanent_positivity_claimed':False}}
    out=Path('SERIES_BOOK_I/TOME_I_B/records/independent/GCT_FOUR_ROW_ISOLATED_RESIDUAL_02/BRION_IMPORT_CONTROLS_01.json')
    out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
