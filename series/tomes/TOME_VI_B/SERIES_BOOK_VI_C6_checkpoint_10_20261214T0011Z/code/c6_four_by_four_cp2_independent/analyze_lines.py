#!/usr/bin/env python3
"""Independent necessary-condition analysis of all neutral four-by-four lines.

Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B;
SERIES_BOOK_VI_C6. Reuses only this worker's independent B586 machinery.
"""
import collections
import json
import math
import sys
from pathlib import Path
import numpy as np
from flint import fmpq_mat,fmpz_mat

HERE=Path(__file__).resolve().parent
OLD=HERE.parent/'c6_four_by_four_independent'
sys.path.insert(0,str(OLD))
from analyze_spaces import NEUTRAL,TRANS,TINDEX,CONST,IDENTITY,hull,equal_rows_columns,actor_product
from enumerate_images import small_bar


def main():
    spaces=json.loads(NEUTRAL.read_text())['spaces']
    targets=json.loads((HERE.parent/'c6_four_by_four_cp2'/'three_target_hulls_definitions.json').read_text())['hulls']
    verified=[]
    for target in targets:
        expected=hull(target['forms'])
        listed=[(TINDEX[tuple(a)],TINDEX[tuple(b)]) for a,b in target['actors']]
        assert len(set(listed))==len(listed)
        assert set(listed)==set(expected)
        for i,x in enumerate(listed):
            for j,y in enumerate(listed):
                assert listed[target['multiplication'][i][j]]==actor_product(x,y)
        verified.append({'name':target['name'],'order':len(listed),'full_hull_and_table_verified':True})
    lines=[]
    for s in spaces:
        if len(s['balanced_forms'])!=1:
            continue
        forms=s['balanced_forms']; fs=np.array(forms,dtype=np.int64).reshape(3,3)
        assert math.gcd(*forms[0])==1
        rk=int(fmpq_mat(fs.tolist()).rank())
        h=hull(forms); er,ec=equal_rows_columns(forms)
        actors=[x for x in h if not(x[0] in CONST and x[1] in CONST)
                and x!=(IDENTITY,IDENTITY)]
        d1=small_bar(actors,1)
        snf=fmpz_mat(d1.tolist()).snf()
        invariants=[abs(int(snf[i,i])) for i in range(9) if snf[i,i]]
        torsion=[x for x in invariants if x>1]
        assert len(invariants)==8,(s['name'],invariants)
        lines.append({'name':s['name'],'forms':forms,'matrix_rank':rk,
                      'hull_size':len(h),'hull':h,'equal_rows':er,'equal_columns':ec,
                      'h2_free_rank':9-len(invariants),'h2_torsion':torsion})
    out={'target_checks':verified,'lines':lines}
    (HERE/'line_analysis.json').write_text(json.dumps(out,indent=2)+'\n')
    print('lines',len(lines),'matrix ranks',dict(collections.Counter(x['matrix_rank'] for x in lines)))
    print('torsion hulls',[(x['name'],x['h2_torsion']) for x in lines if x['h2_torsion']])
    remain=[x for x in lines if x['matrix_rank']>1 and not(x['equal_rows'] or x['equal_columns'] or x['h2_torsion'])]
    print('remaining',len(remain),[(x['name'],x['matrix_rank'],x['hull_size']) for x in remain])
    print('targets',verified)


if __name__=='__main__':
    main()
