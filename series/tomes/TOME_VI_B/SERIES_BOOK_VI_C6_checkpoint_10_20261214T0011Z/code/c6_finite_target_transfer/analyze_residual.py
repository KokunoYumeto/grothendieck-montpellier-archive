#!/usr/bin/env python3
"""Exact rational H3 witnesses and matrix cup primitives for B583 images.

Source-exposed current reconstruction. Only the freshly enumerated images,
their current binary scan, and the neutral B581 hull definitions are read.
No old rational-H3 witness or projective cup certificate is an input.
The existing C6 matrix-cochain solver is reused openly; every resulting
matrix identity is checked over Z, including all band and identity actors.
"""
from collections import Counter
from itertools import product
from math import gcd,lcm
from pathlib import Path
from time import monotonic
import argparse
import json
import sys

from flint import fmpq_mat

HERE=Path(__file__).resolve().parent
from enumerate_images import prepare,RestrictedBar
sys.path.insert(0,str(HERE.parent/'c6_four_by_four_cp2'))
from matrix_primitives import Problem


def null_vectors(matrix):
    reduced,rank=matrix.rref()
    pivots=[next(j for j in range(matrix.ncols()) if reduced[i,j]) for i in range(rank)]
    result=[]
    for free in range(matrix.ncols()):
        if free in pivots:
            continue
        v=[0]*matrix.ncols()
        v[free]=1
        for i,pivot in enumerate(pivots):
            v[pivot]=-reduced[i,free]
        denominator=lcm(*(int(x.denominator) if hasattr(x,'denominator') else 1 for x in v))
        integral=[int(x*denominator) for x in v]
        divisor=gcd(*integral)
        integral=[x//divisor for x in integral]
        result.append(integral)
    return rank,result


def rational_h3(bar):
    d1=list(bar.columns(1))
    d2=list(bar.columns(2))
    a=fmpq_mat(9,9*bar.q)
    b=fmpq_mat(9*bar.q**2,9*bar.q)
    for j,col in enumerate(d1):
        for i,x in col.items():
            a[i,j]=x
    for i,col in enumerate(d2):
        for j,x in col.items():
            b[i,j]=x
    r1,cycles=null_vectors(a)
    r2,cocycles=null_vectors(b)
    dimension=9*bar.q-r1-r2
    witness=None
    if dimension:
        for ell in cocycles:
            for z in cycles:
                pairing=sum(x*y for x,y in zip(ell,z))
                if pairing:
                    assert all(sum(z[j]*col.get(i,0) for j,col in enumerate(d1)) == 0
                               for i in range(9))
                    assert all(sum(ell[i]*x for i,x in col.items()) == 0 for col in d2)
                    witness=dict(cycle=z,cocycle=ell,pairing=pairing,
                                 integer_d1_cycle_zero=True,integer_cocycle_d2_zero=True)
                    break
            if witness is not None:
                break
        assert witness is not None
    return dict(rational_bar_ranks=[r1,r2],rational_H3_dimension=dimension,
                witness=witness)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--hull',type=int,choices=[216,217,221])
    args=parser.parse_args()
    neutral=json.loads((HERE.parent/'c6_four_by_four_cp2/three_target_hulls_definitions.json').read_text())['hulls']
    for raw in neutral:
        number=int(raw['name'][1:])
        if args.hull and number != args.hull:
            continue
        data=json.loads((HERE/f'hull_{number}_images.json').read_text())
        assert data['complete_binary_scan']
        h=prepare(raw)
        all_cases=data['representatives']
        old_bound22=0
        order23=0
        for c in all_cases:
            if c['order'] <= 22:
                c['case_bound22']=old_bound22
                old_bound22+=1
            else:
                c['case_order23']=order23
                order23+=1
        start=monotonic()
        output=dict(hull=number,scope='Every freshly enumerated rank-one image of order at most23 with nonzero binary H4',
                    source_exposure='Old expected dispositions known; existing current C6 bar and ordinary matrix-cochain methods reused; no old witness or cup certificate read',
                    cases=[],complete=False)
        for c in all_cases:
            if not c['H2_H4_F2'][2]:
                continue
            bar=RestrictedBar(h,c['optional_actors'])
            rec={k:v for k,v in c.items()}
            rec['integral_H2']=bar.h2_integral()
            if c['H2_H4_F2'][1]:
                rec.update(rational_h3(bar))
            else:
                rec['rational_H3_dimension']=0
            if rec['rational_H3_dimension']:
                rec['disposition']='nonzero rational H3'
            else:
                definition=dict(orbit=f'{number}:{c["case"]}',
                                actors_band_first=bar.actors,table_band_first=bar.table,
                                identity=16,balanced_form=h['form'])
                problem=Problem(definition)
                proposed=problem.solve_rational()
                rec['rational_matrix_system_consistent']=proposed['consistent']
                if proposed['consistent']:
                    rec['disposition']='rational square zero'
                    rec['cup_certificate']=problem.verify(proposed,None)
                else:
                    binary=problem.solve_binary()
                    rec['binary_matrix_system_consistent']=binary['consistent']
                    if binary['consistent']:
                        rec['disposition']='integral square divisible by2'
                        rec['cup_certificate']=problem.verify(binary,2)
                    else:
                        rec['disposition']='matrix ansatz unresolved'
                print('CUP',number,'case',c['case'],'order',c['order'],
                      'source ordinal',c.get('case_bound22',c.get('case_order23')),
                      rec['disposition'],flush=True)
            output['cases'].append(rec)
        output['complete']=True
        output['counts']=dict(Counter(c['disposition'] for c in output['cases']))
        output['seconds']=round(monotonic()-start,3)
        (HERE/f'hull_{number}_residual.json').write_text(json.dumps(output,indent=2)+'\n')
        print('RESIDUAL',number,output['counts'],'seconds',output['seconds'],flush=True)


if __name__ == '__main__':
    main()
