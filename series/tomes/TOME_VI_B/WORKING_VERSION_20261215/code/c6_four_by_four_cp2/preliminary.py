#!/usr/bin/env python3
"""Statement-first reductions for B-00581, before its old proof is opened.

GPT-6 Astra (OpenAI), ChatGPT Pro mode; 2026-12-13.
Uses the shared complete current relation lattice, previously proved
rank-one/relative-column arguments, and an integral H2 quotient test.
No old CP2 proof, homology certificate, or case dispositions are input.
Prior related FINMON source exposure remains material and is recorded
in work_notes/four_by_four_cp2_derivation.md.
"""
from collections import Counter
from itertools import product
from math import gcd
from pathlib import Path
import json,sys

from flint import fmpz_mat

HERE=Path(__file__).resolve().parent
RANK_TWO=HERE.parent/'c6_rank_two'
sys.path.insert(0,str(RANK_TWO))
from check_four_by_four_h4 import actors_from_forms,monoid
from recover_rank_two_hulls import augmentation


def h2(actors):
    columns=[]
    for sigma,tau in actors:
        a,b=augmentation(sigma),augmentation(tau)
        for j,i in product(range(3),repeat=2):
            v=[0]*9
            for k in range(3):
                v[3*k+i]+=b[k][j]
                v[3*j+k]-=a[k][i]
            if any(v):columns.append(v)
    matrix=fmpz_mat(list(map(list,zip(*columns)))) if columns else fmpz_mat(9,0)
    smith=matrix.snf()
    diagonal=[abs(int(smith[i,i])) for i in range(min(smith.nrows(),smith.ncols())) if smith[i,i]]
    return {'rank':9-len(diagonal),'torsion':[x for x in diagonal if x>1]}


def main():
    lattice=json.loads((RANK_TWO/'full_relation_lattice.json').read_text())
    assert lattice['queue_exhausted']
    entries=[h for h in lattice['entries'] if h['rational_H2_dimension']==1]
    output={'scope':'Initial elementary and integral-H2 tests on all149one-dimensional spaces; before reading the old B581proof',
            'records':[]}
    neutral={'shape':[4,4],'hulls':[]}
    for h in entries:
        vector=h['balanced_forms'][0]
        assert gcd(*vector)==1
        matrix=[vector[3*j:3*j+3] for j in range(3)]
        rank=fmpz_mat(matrix).rank()
        extended=[[0]*4]+[[0]+row for row in matrix]
        equal_rows=[(i,j) for i in range(4) for j in range(i) if extended[i]==extended[j]]
        equal_columns=[(i,j) for i in range(4) for j in range(i)
                       if all(extended[k][i]==extended[k][j] for k in range(4))]
        category=('rank-one square zero' if rank==1 else
                  'relative repeated-label reduction' if equal_rows or equal_columns else
                  'remaining')
        item={'orbit':h['orbit'],'balanced_form':vector,'matrix_rank':rank,
              'determinant':int(fmpz_mat(matrix).det()),'equal_rows':equal_rows,
              'equal_columns':equal_columns,'elementary_category':category}
        if category=='remaining':
            actors=actors_from_forms([vector])
            item['order']=len(actors)
            item['actors_lexicographic']=actors
            item['integral_H2']=h2(actors)
            assert item['integral_H2']['rank']==1
            if item['integral_H2']['torsion']:
                item['elementary_category']='integral H2 quotient obstruction'
            if h['orbit'] in (216,217,221):
                a,t,identity=monoid(actors)
                order=[identity]+[i for i in range(len(a)) if i!=identity]
                inverse={x:i for i,x in enumerate(order)}
                neutral['hulls'].append({'name':f"H{h['orbit']}",'forms':[vector],
                                         'actors':[a[i] for i in order],
                                         'multiplication':[[inverse[t[i][j]] for j in order] for i in order]})
        output['records'].append(item)
    output['counts']=dict(Counter(x['elementary_category'] for x in output['records']))
    (HERE/'elementary_reductions.json').write_text(json.dumps(output,indent=2)+'\n')
    (HERE/'three_target_hulls_definitions.json').write_text(json.dumps(neutral,indent=2)+'\n')
    print('elementary categories',output['counts'])
    print('remaining',[(x['orbit'],x['matrix_rank'],x['order'],x['integral_H2']) for x in output['records'] if x['elementary_category']=='remaining'])


if __name__=='__main__':
    main()
