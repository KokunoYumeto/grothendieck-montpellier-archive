#!/usr/bin/env python3
"""Exact square tests and explicit rational primitives for full action hulls.

Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B;
SERIES_BOOK_VI_C6. Uses only this worker's independent bar formula.
"""
import json
import math
import sys
import time
from pathlib import Path
import numpy as np
from flint import fmpq_mat

HERE=Path(__file__).resolve().parent
OLD=HERE.parent/'c6_four_by_four_independent'
sys.path.insert(0,str(OLD))
from analyze_spaces import TRANS,CONST,IDENTITY,actor_product
from enumerate_images import small_bar


def square(form,actors):
    t=len(actors)
    z=np.zeros((4,4),dtype=np.int64); z[1:,1:]=np.array(form).reshape(3,3)
    out=np.zeros(9*t*t,dtype=np.int64)
    for a,(sigma,tau) in enumerate(actors):
        ia=TRANS[sigma][0]
        for b,(alpha,beta) in enumerate(actors):
            jb=TRANS[beta][0]
            ab=actor_product(actors[a],actors[b])
            k=ab[0] in CONST and ab[1] in CONST
            if k:
                iab=TRANS[ab[0]][0]; jab=TRANS[ab[1]][0]
            for v in range(3):
                for u in range(3):
                    col=((v*t+a)*t+b)*3+u
                    value=z[v+1,ia]*z[jb,u+1]
                    if k:
                        value-=z[v+1,iab]*z[jab,u+1]
                    out[col]=value
    return out


def solve_primitive(d2,F):
    variables=d2.shape[0]
    equations=np.unique(np.column_stack((d2.T,F)),axis=0)
    rr,rank=fmpq_mat(equations.tolist()).rref()
    solution=[0]*variables
    for i in range(rank):
        pivot=next(j for j in range(variables+1) if rr[i,j])
        if pivot==variables:
            return {'square_zero':False,'augmented_rank':rank,
                    'unique_equations':len(equations)}
        solution[pivot]=rr[i,variables]
    denominator=math.lcm(*(int(x.q) if x else 1 for x in solution))
    numerator=[int(x*denominator) for x in solution]
    bound=max([abs(x) for x in numerator]+[1])*int(np.max(np.sum(np.abs(d2),axis=0)))
    bound=max(bound,denominator*int(np.max(np.abs(F))))
    dtype=np.int64 if bound<2**63 else object
    actual=np.array(numerator,dtype=dtype)@d2
    expected=denominator*F.astype(dtype)
    assert np.array_equal(actual,expected)
    return {'square_zero':True,'d2_rank':rank,
            'unique_equations':len(equations),
            'primitive_numerator':numerator,'primitive_denominator':denominator,
            'primitive_verified_on_every_column':True}


def main():
    data=json.loads((HERE/'line_analysis.json').read_text())['lines']
    cases=[x for x in data if x['matrix_rank']>1 and not(x['equal_rows'] or x['equal_columns'])
           and x['name'] not in (216,217,221)]
    cases.sort(key=lambda x:(x['hull_size'],x['name']))
    path=HERE/'hull_square_results.json'
    done=json.loads(path.read_text()) if path.exists() and '--fresh' not in sys.argv else []
    seen={x['name'] for x in done}
    start=time.monotonic()
    for s in cases:
        if s['name'] in seen:
            continue
        actors=[tuple(a) for a in s['hull'] if not(a[0] in CONST and a[1] in CONST)
                and tuple(a)!=(IDENTITY,IDENTITY)]
        d2=small_bar(actors,2); F=square(s['forms'][0],actors)
        answer=solve_primitive(d2,F)
        done.append({'name':s['name'],'hull_size':s['hull_size'],'form':s['forms'][0],
                     'actors':actors,**answer})
        path.write_text(json.dumps(done,indent=2)+'\n')
        print('space',s['name'],'order',s['hull_size'],'square_zero',answer['square_zero'],
              'eqs',answer['unique_equations'],'elapsed',round(time.monotonic()-start,1),flush=True)
    print('TOTAL',len(done),'zero',sum(x['square_zero'] for x in done),
          'nonzero',[x['name'] for x in done if not x['square_zero']],flush=True)


if __name__=='__main__':
    main()
