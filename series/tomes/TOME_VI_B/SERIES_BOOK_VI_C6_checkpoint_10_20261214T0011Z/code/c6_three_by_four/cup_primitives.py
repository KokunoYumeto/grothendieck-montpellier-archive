#!/usr/bin/env python3
"""Exact structured three-cochain primitives for the two 17-element hulls."""
from itertools import product
from math import lcm
from pathlib import Path
import json
from flint import fmpq_mat
from classify import PAIRS,AR,AC,BAND,IDENTITY,mul

HERE=Path(__file__).resolve().parent
CASES={r['number']:r for r in json.loads((HERE/'classification_output.json').read_text())['representatives']}


def build(number):
    item=CASES[number];h=set(item['hull_actors'])
    ordered=[IDENTITY]+sorted(BAND)+sorted(h-BAND-{IDENTITY})
    position={a:i for i,a in enumerate(ordered)}
    table=[[position[mul(a,b)] for b in ordered] for a in ordered]
    acts=[PAIRS[a] for a in ordered]
    forms=item['balanced_basis'];pairs=[(0,0)] if len(forms)==1 else [(0,0),(0,1),(1,1)]
    size=len(ordered);variables=6*(size-1);rows=[]
    def ix(actor,j,i):return 6*(actor-1)+2*j+i
    for n,p in product(range(1,size),repeat=2):
        a,b=AR[acts[p][0]],AC[acts[n][1]]
        alpha,beta=acts[n][0][0],acts[p][1][0]
        np=table[n][p]
        for j,i in product(range(3),range(2)):
            row=[0]*(variables+len(pairs))
            if np:row[ix(np,j,i)]+=1
            for u in range(3):row[ix(p,u,i)]-=b[u][j]
            for v in range(2):row[ix(n,j,v)]-=a[v][i]
            for k,(ell,right) in enumerate(pairs):
                row[variables+k]=(forms[ell][2*j+alpha-1]*forms[right][2*(beta-1)+i]
                                  if alpha and beta else 0)
            rows.append(row)
    reduced,rank=fmpq_mat(rows).rref()
    inconsistency=[]
    for row in range(rank):
        pivot=next(j for j in range(variables+len(pairs)) if reduced[row,j])
        if pivot>=variables:inconsistency.append(pivot-variables)
    if inconsistency:
        return {'number':number,'order':size,'structured_system_consistent':False,
                'inconsistent_rhs_pivots':inconsistency,'augmented_rank':rank}
    solution=[[0]*variables for _ in pairs]
    for row in range(rank):
        pivot=next(j for j in range(variables) if reduced[row,j])
        for k in range(len(pairs)):solution[k][pivot]=reduced[row,variables+k]
    cochains=[]
    for k,(ell,right) in enumerate(pairs):
        denominator=lcm(*(int(x.denominator) if hasattr(x,'denominator') else 1 for x in solution[k]))
        values=[0]*6+[int(denominator*x) for x in solution[k]]
        def F(form,m,n):
            j,i=acts[m][1][0],acts[n][0][0]
            return form[2*(j-1)+i-1] if i and j else 0
        def G(m,n,p):
            j,i=acts[m][1][0],acts[p][0][0]
            return values[6*n+2*(j-1)+i-1] if i and j else 0
        for m,n,p,q in product(range(1,size),repeat=4):
            coboundary=(G(n,p,q)-G(table[m][n],p,q)+G(m,table[n][p],q)
                        -G(m,n,table[p][q])+G(m,n,p))
            assert coboundary==denominator*F(forms[ell],m,n)*F(forms[right],p,q)
        cochains.append({'form_pair':[ell,right],'denominator':denominator,
                         'matrices':[values[6*n:6*n+6] for n in range(size)],
                         'nonzero_matrix_entries':sum(x!=0 for x in values),
                         'normalized_quadruples_checked':(size-1)**4})
    return {'number':number,'order':size,'structured_system_consistent':True,
            'coefficient_rank':rank,'actor_indices':ordered,'actors':acts,
            'balanced_basis':forms,'cochains':cochains}


def main():
    answer={'cases':[build(number) for number in (12,28)],
            'even_hopf_negative_control':build(46)}
    assert all(r['structured_system_consistent'] for r in answer['cases'])
    assert not answer['even_hopf_negative_control']['structured_system_consistent']
    answer['status']='PASS: six explicit rational cup primitives; negative control fails'
    (HERE/'cup_primitives_output.json').write_text(json.dumps(answer,indent=2)+'\n')
    for r in answer['cases']:
        print('case',r['number'],'rank',r['coefficient_rank'])
        for c in r['cochains']:
            print('pair',c['form_pair'],'denominator',c['denominator'],'nonzero',c['nonzero_matrix_entries'])
            print([(i,m) for i,m in enumerate(c['matrices']) if any(m)])
    print(answer['even_hopf_negative_control'])
    print(answer['status'])


if __name__=='__main__':main()
