#!/usr/bin/env python3
"""Check the literal hypotheses of the printed short cup-primitive proof.

For all balanced L,K the proposed primitive is
P(m,n,p)=u_L(m,n)u_K(n,p). The printed algebraic expansion has error
L(beta_m*n,alpha_p) K(beta_n*p,alpha_q). A band factor kills it;
for the remaining cases the first term vanishes by A_n alpha_p=0.
This verifies those integer matrix conditions directly from definitions.
The earlier direct all-quadruple calculation is not rerun here.
"""
from itertools import product
from pathlib import Path
import json

from classify import augmentation

HERE=Path(__file__).resolve().parent


def main():
    definitions=json.loads((HERE/'three_by_five_exceptional_definitions.json').read_text())
    result=[]
    for h in definitions['hulls']:
        if h['name'] not in ('A194','A210'):continue
        actors=h['actors']
        outside=[a for a in range(1,len(actors))
                 if not(len(set(actors[a][0]))==len(set(actors[a][1]))==1)]
        assert len(outside)==6
        assert all(tuple(actors[a][0]) in ((0,2,0),(2,0,2)) for a in outside)
        for n,p in product(outside,repeat=2):
            a=augmentation(actors[n][0])
            alpha=[int(actors[p][0][0]==i) for i in (1,2)]
            assert all(sum(a[i][j]*alpha[j] for j in range(2))==0 for i in range(2))
        result.append({'hull':h['name'],'outside_actors':[actors[a] for a in outside],
                       'integer_row_action_identities':len(outside)**2,
                       'all_row_action_identities_hold':True})
    (HERE/'short_cup_hypotheses.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps([{k:v for k,v in x.items() if k!='outside_actors'} for x in result],indent=2))


if __name__=='__main__':
    main()
