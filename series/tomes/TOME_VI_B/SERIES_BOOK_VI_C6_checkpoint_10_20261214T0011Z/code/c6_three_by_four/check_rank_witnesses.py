#!/usr/bin/env python3
"""Dense exact F5 checks of saved sparse selected-column rank witnesses."""
from itertools import product
from pathlib import Path
from time import monotonic
import json
from flint import nmod_mat
from classify import PAIRS,AR,AC,BAND,IDENTITY,mul

HERE=Path(__file__).resolve().parent
CASES={r['number']:r['hull_actors'] for r in json.loads((HERE/'classification_output.json').read_text())['representatives']}
for item in json.loads((HERE/'exception_output.json').read_text())['local_exclusions']:
    CASES[100+item['number']]=item['unique_maximal_actor_indices']


def selected_matrix(hull,degree,columns):
    ordered=[IDENTITY]+sorted(BAND)+sorted(set(hull)-BAND-{IDENTITY})
    active=ordered[13:];q=len(active);index={a:i for i,a in enumerate(active)}
    size=6*q**(degree-1)
    matrix=nmod_mat(size,len(columns),5)
    for position,column in enumerate(columns):
        v=column%2;code=column//2
        w=code//(q**degree);code%=q**degree
        word=tuple((code//q**(degree-1-j))%q for j in range(degree))
        def ix(w,word,v):
            code=0
            for a in word:code=code*q+a
            return (w*q**(degree-1)+code)*2+v
        s,t=PAIRS[active[word[0]]]
        for j in range(3):
            row=ix(j,word[1:],v)
            matrix[row,position]+=AC[t][j][w]
        for place in range(degree-1):
            ab=mul(active[word[place]],active[word[place+1]])
            if ab in index:
                newword=word[:place]+(index[ab],)+word[place+2:]
                row=ix(w,newword,v)
                matrix[row,position]+=(-1)**(place+1)
        s,t=PAIRS[active[word[-1]]]
        for i in range(2):
            row=ix(w,word[:-1],i)
            matrix[row,position]+=(-1)**degree*AR[s][i][v]
    return matrix


def main():
    start=monotonic();result=[]
    checks=json.loads((HERE/'bar_ranks_output.json').read_text())
    checks+=json.loads((HERE/'pruned_bar_ranks_output.json').read_text())
    for item in checks:
        if item['H4_mod5_dimension']!=0:continue
        number=item['number'];hull=CASES[number];ranks=[]
        for degree in (2,3):
            selected=item[f'selected_d{degree}_columns']
            matrix=selected_matrix(hull,degree,selected)
            rank=matrix.rank()
            assert rank==len(selected)==item[f'd{degree}_rank_mod5']
            ranks.append(rank)
        assert sum(ranks)==item['C2_dimension']
        result.append({'number':number,'d2_rank':ranks[0],'d3_rank':ranks[1],
                       'C2_dimension':item['C2_dimension'],'H4_Q_zero':True})
        print(number,ranks,'PASS',flush=True)
    output={'checks':result,'rank_method':'Independent dense FLINT nmod_mat on the saved sparse pivot columns',
            'seconds':round(monotonic()-start,3),'status':'PASS'}
    (HERE/'dense_rank_witness_output.json').write_text(json.dumps(output,indent=2)+'\n')


if __name__=='__main__':main()
