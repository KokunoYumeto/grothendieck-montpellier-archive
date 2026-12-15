#!/usr/bin/env python3
"""Exact controls for the post-comparison uniform SL2 third-jet proof.

The all-size proof is in the associated report. These calculations are finite
controls, including changes that must fail; they do not replace that proof.
"""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
from math import comb, factorial
import argparse
import json
import time
import numpy as np
import sympy as sp
from gct_four_row_sl2_probe import V, x,y,z,w, cofactor_polynomials, candidate, apply_operator
from gct_four_row_jet_rank import rank_certificate


def tridiagonal(n):
    M=sp.zeros(n)
    for i in range(n):
        M[i,i]=x+(n-1-2*i)*z
        if i+1<n:
            M[i,i+1]=(i+1)*y
            M[i+1,i]=(n-1-i)*w
    return M


def direct_cofactor_control(n):
    adj=tridiagonal(n).adjugate()
    expected=[]
    for i in range(n):
        for j in range(i,n):
            expected.append(sp.Poly(adj[i,j],*V))
            if i<j:expected.append(sp.Poly(adj[j,i],*V))
    actual=cofactor_polynomials(n)
    assert all(a==b for a,b in zip(actual,expected))
    return dict(n=n,cofactors=len(actual),all_equal=True)


def scalar_jet(n,depth,p=1000003,duplicate_row=False):
    cofs=cofactor_polynomials(n)
    exponents=[];layers=[]
    for k in range(min(n,depth)+1):
        layer=[]
        for a in range(n-k+1):
            for b in range(n-k-a+1):
                layer.append((k,a,b,n-k-a-b))
        layers.append(len(layer));exponents.extend(layer)
    index={e:i for i,e in enumerate(exponents)}
    jac=np.zeros((len(exponents),4*n*n),dtype=np.int64)
    for j,poly in enumerate(cofs):
        for alpha,c in poly.terms():
            for v in range(4):
                beta=list(alpha);beta[v]+=1;beta=tuple(beta)
                if beta in index:jac[index[beta],4*j+v]=int(c)%p
    if duplicate_row:jac[-1,:]=jac[0,:]
    cert=rank_certificate(jac,p)
    prod=1
    for r,c,i,v in cert['pivots']:prod=prod*v*(-1 if r!=i else 1)%p
    cert['selected_columns_minor_det_mod_p']=prod if cert['rank']==jac.shape[0] else None
    result=dict(n=n,depth=depth,p=p,variable_order=['scalar_x','y','z','w'],
        cofactor_order='adj[i,j], adj[j,i] for lexicographic i<=j, diagonal once',
        input_matrix='diag x+(n-1-2i)z; upper (i+1)y; lower (n-1-i)w',
        layer_rows=layers,jacobian_sha256=sha256(jac.astype('<i8').tobytes()).hexdigest(),
        duplicated_row=duplicate_row,certificate=cert)
    print(json.dumps({'n':n,'depth':depth,'duplicate_row':duplicate_row,
        'rank':cert['rank'],'rows':cert['rows'],'minor_mod_p':cert['selected_columns_minor_det_mod_p']}),flush=True)
    return result


def failing_controls():
    n=4;N=n-1;s=n-2
    wrong=sp.Poly(sp.expand(sum(sp.Rational(comb(2*s,2*j),2*j+1)
        *sum(comb(N,i)*(N-2*i)**(2*s-2*j) for i in range(n))
        *x**(2*s-2*j)*(z*z+4*y*w)**j for j in range(s+1))),*V)
    values=[apply_operator(p,wrong) for p in cofactor_polynomials(n)]
    nonzero=[{'cofactor_index':i,'nonzero_result':str(v)} for i,v in enumerate(values) if v]
    assert nonzero
    finite_difference=[]
    for N in range(2,13):
        low=[sum((-1)**i*comb(N,i)*(N-2*i)**k for i in range(N+1)) for k in range(N)]
        boundary=sum((-1)**i*comb(N,i)*(N-2*i)**N for i in range(N+1))
        assert all(v==0 for v in low) and boundary==2**N*factorial(N)
        finite_difference.append(dict(N=N,degrees_below_N=low,degree_N_nonzero=boundary))
    full_gram=sum(comb(3,i)**2*((3-2*i)**2-9)**2 for i in range(4))
    reduced_gram=sum(comb(3,i)**2*((3-2*i)**2-9)**2 for i in (0,3))
    assert full_gram==1152 and reduced_gram==0
    return dict(wrong_binomial_exponent_detected=nonzero,
        finite_difference=finite_difference,
        missing_shell_detected=dict(polynomial='X^2-9(Z1^2+Z2^2+Z3^2)',
            full_pairing_divided_by_factorial=full_gram,
            endpoint_shells_only_pairing_divided_by_factorial=reduced_gram))


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,nargs='+',default=[3,4,5,6,9,17]);ap.add_argument('--out',required=True);args=ap.parse_args()
    if Path(args.out).exists():raise SystemExit('Output exists; choose a fresh path to preserve prior receipts.')
    start=datetime.now(timezone.utc).isoformat()
    direct=[direct_cofactor_control(n) for n in (3,4,5)]
    bad=failing_controls()
    witnesses=[scalar_jet(n,3) for n in args.n]
    assert all(v['certificate']['rank']==v['certificate']['rows'] for v in witnesses)
    must_fail=[scalar_jet(4,4),scalar_jet(5,4),scalar_jet(5,3,duplicate_row=True)]
    assert must_fail[0]['certificate']['rank']==34<35
    assert must_fail[1]['certificate']['rank']==52<55
    assert must_fail[2]['certificate']['rank']<must_fail[2]['certificate']['rows']
    output=dict(started_at_utc=start,finished_at_utc=datetime.now(timezone.utc).isoformat(),
        status='Finite proof controls, not an all-size extrapolation',
        direct_cofactor_controls=direct,failing_controls=bad,
        scalar_jet_witnesses=witnesses,must_fail_jacobians=must_fail)
    Path(args.out).write_text(json.dumps(output,indent=2)+'\n')


if __name__=='__main__':main()
