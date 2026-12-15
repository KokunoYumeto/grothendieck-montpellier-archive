#!/usr/bin/env python3
"""Integral allowed-actor cokernels and exact mod-two square primitives.

Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B;
SERIES_BOOK_VI_C6.
"""
import json
import sys
from pathlib import Path
import numpy as np
from flint import fmpz_mat

HERE=Path(__file__).resolve().parent
OLD=HERE.parent/'c6_four_by_four_independent'
sys.path.insert(0,str(OLD))
from analyze_spaces import CONST,IDENTITY
from enumerate_images import small_bar
from check_hull_squares import square


def binary_primitive(d2,F):
    n=d2.shape[0]; basis={}
    for col in range(d2.shape[1]):
        nz=np.flatnonzero(d2[:,col]%2)
        row=sum(1<<int(i) for i in nz)
        row|=int(F[col]%2)<<n
        while row:
            p=(row&-row).bit_length()-1
            if p==n:
                return {'square_zero_mod_two':False}
            if p in basis:
                row^=basis[p]
            else:
                basis[p]=row
                break
    solution=0
    for p,row in sorted(basis.items(),reverse=True):
        rhs=((row>>n)&1)^((row&solution).bit_count()%2)
        if rhs:
            solution|=1<<p
    coeff=np.array([(solution>>i)&1 for i in range(n)],dtype=np.int64)
    assert np.array_equal((coeff@d2)%2,F%2)
    return {'square_zero_mod_two':True,'primitive_mod_two':coeff.tolist(),
            'primitive_verified_on_every_column':True,'d2_rank_mod_two':len(basis)}


def main():
    data=json.loads((HERE/'cyclic_restrictions.json').read_text())
    all_lines={x['name']:x for x in json.loads((HERE/'line_analysis.json').read_text())['lines']}
    out=[]
    for case in data:
        good=[tuple(x) for x in case['allowed_actors']]
        d1=small_bar(good,1)
        snf=fmpz_mat(d1.tolist()).snf()
        diagonal=[abs(int(snf[i,i])) for i in range(9) if snf[i,i]]
        torsion=[x for x in diagonal if x>1]
        record={'name':case['name'],'allowed_constraint_snf':diagonal,
                'allowed_h2_free_rank':9-len(diagonal),'allowed_h2_torsion':torsion}
        if not torsion:
            s=all_lines[case['name']]
            actors=[tuple(x) for x in s['hull'] if not(x[0] in CONST and x[1] in CONST)
                    and tuple(x)!=(IDENTITY,IDENTITY)]
            d2=small_bar(actors,2); F=square(s['forms'][0],actors)
            record.update(binary_primitive(d2,F))
            record['actors']=actors; record['form']=s['forms'][0]
        out.append(record)
        print('space',case['name'],'allowed H2 torsion',torsion,
              'mod2 square zero',record.get('square_zero_mod_two'),flush=True)
    (HERE/'integral_mod_two_results.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    main()
