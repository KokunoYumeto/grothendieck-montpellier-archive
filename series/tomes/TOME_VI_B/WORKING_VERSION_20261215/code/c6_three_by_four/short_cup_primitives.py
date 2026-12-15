#!/usr/bin/env python3
"""Direct integral G(m,n,p)=u_L(m,n)u_K(n,p) for the two cup hulls.

After the original six matrix primitives were complete, the three-by-five
worker observed that its shorter row-displacement argument also applies
here. This is a source-exposed check of that revised printed primitive.
"""
from itertools import product
from pathlib import Path
import json
from classify import PAIRS,AR,AC,BAND,IDENTITY,mul

HERE=Path(__file__).resolve().parent
CASES={r['number']:r for r in json.loads((HERE/'classification_output.json').read_text())['representatives']}


def run(number,expect_zero):
    item=CASES[number];h=set(item['hull_actors'])
    ordered=[IDENTITY]+sorted(BAND)+sorted(h-BAND-{IDENTITY})
    position={a:i for i,a in enumerate(ordered)}
    table=[[position[mul(a,b)] for b in ordered] for a in ordered]
    acts=[PAIRS[a] for a in ordered];forms=item['balanced_basis'];n=len(ordered)
    if expect_zero:
        for a,b in product(range(13,n),repeat=2):
            alpha=acts[b][0][0]
            assert all(alpha==0 or AR[acts[a][0]][i][alpha-1]==0 for i in range(2))
    pairs=[(0,0)] if len(forms)==1 else [(0,0),(0,1),(1,1)]
    answers=[]
    for left,right in pairs:
        def F(form,m,n):
            j,i=acts[m][1][0],acts[n][0][0]
            return form[2*(j-1)+i-1] if i and j else 0
        def G(m,n,p):return F(forms[left],m,n)*F(forms[right],n,p)
        failure=None
        for m,a,b,q in product(range(1,n),repeat=4):
            delta=(G(a,b,q)-G(table[m][a],b,q)+G(m,table[a][b],q)
                   -G(m,a,table[b][q])+G(m,a,b))
            cup=F(forms[left],m,a)*F(forms[right],b,q)
            if delta!=cup:
                failure={'quadruple':[m,a,b,q],'delta_G':delta,'cup':cup};break
        assert (failure is None)==expect_zero
        answers.append({'pair':[left,right],'quadruples_checked':(n-1)**4 if expect_zero else None,
                        'failure':failure})
    return {'number':number,'order':n,'outside_row_maps':[acts[i][0] for i in range(13,n)],
            'products':answers}


def main():
    result={'cases':[run(12,True),run(28,True)],
            'negative_control':run(46,False),
            'status':'PASS: six short integral primitives; even-Hopf control fails'}
    (HERE/'short_cup_primitives_output.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
