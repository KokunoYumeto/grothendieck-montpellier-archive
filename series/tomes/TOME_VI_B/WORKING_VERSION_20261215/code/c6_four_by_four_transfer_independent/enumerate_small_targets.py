#!/usr/bin/env python3
"""Independent exact census for the finite-target transfer theorem B583.

Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B;
SERIES_BOOK_VI_C6. No finite-CW assumption or torsion-free H2 filter.
"""
import argparse
import collections
import json
import sys
import time
from pathlib import Path
import numpy as np
from flint import fmpz_mat

HERE=Path(__file__).resolve().parent
CP2=HERE.parent/'c6_four_by_four_cp2_independent'
OLD=HERE.parent/'c6_four_by_four_independent'
sys.path.insert(0,str(CP2));sys.path.insert(0,str(OLD))
from analyze_spaces import CONST,IDENTITY,actor_product
from enumerate_images import small_bar,rankq
from check_cyclic_restrictions import restriction
from check_hull_squares import square,solve_primitive
from check_integral_mod_two import binary_primitive


def bits(mask):
    while mask:
        bit=mask&-mask
        yield bit.bit_length()-1
        mask^=bit


def analyze(space):
    started=time.monotonic()
    form=space['forms'][0]
    good=[];bad=[]
    for actor in map(tuple,space['hull']):
        res=restriction(form,actor)
        if res['class_mod_period']:
            bad.append({'actor':actor,**res})
        else:
            good.append(actor)
    goodset=set(good)
    actors=[a for a in good if not(a[0] in CONST and a[1] in CONST)
            and a!=(IDENTITY,IDENTITY)]
    r=len(actors);pos={a:i for i,a in enumerate(actors)}
    def product_index(a,b):
        c=actor_product(a,b)
        return pos.get(c,-1) if c in goodset else -2
    mul=[[product_index(a,b) for b in actors] for a in actors]
    single=[small_bar([a],1) for a in actors]
    hist=collections.Counter();h3hist=collections.Counter();rankone=0;visited=0
    retained=[];unclosed=[]

    def close(mask,a):
        pending=1<<a
        while pending:
            bit=pending&-pending;pending^=bit
            if mask&bit:
                continue
            mask|=bit
            if mask.bit_count()>6:
                return None
            a=bit.bit_length()-1
            for b in bits(mask):
                for c in (mul[a][b],mul[b][a]):
                    if c==-2:
                        return None
                    if c>=0 and not(mask>>c&1):
                        pending|=1<<c
        return mask

    def visit(mask,start):
        nonlocal rankone,visited
        visited+=1
        ids=list(bits(mask));t=len(ids)
        d1=np.concatenate([single[a] for a in ids],axis=1) if ids else np.zeros((9,0),dtype=np.int64)
        r1=rankq(d1)
        assert r1<=8
        hist[(17+t,9-r1)]+=1
        if r1==8:
            rankone+=1
            chosen=[actors[a] for a in ids]
            d2=small_bar(chosen,2)
            r2=rankq(d2);h3=9*t-8-r2
            assert h3>=0
            h3hist[(17+t,h3)]+=1
            if h3==0:
                snf=fmpz_mat(d1.tolist()).snf()
                diagonal=[abs(int(snf[i,i])) for i in range(9) if snf[i,i]]
                torsion=[x for x in diagonal if x>1]
                F=square(form,chosen)
                certificate=solve_primitive(d2,F)
                if certificate['square_zero']:
                    reason='rational_square_zero'
                else:
                    binary=binary_primitive(d2,F)
                    certificate.update(binary)
                    reason='mod_two_square_zero' if binary['square_zero_mod_two'] else 'unclosed'
                result={'order':17+t,'actors':chosen,'h2_free_rank':1,'h2_torsion':torsion,
                        'h3_rational_dimension':h3,'d1_rank':r1,'d2_rank':r2,
                        'reason':reason,**certificate}
                retained.append(result)
                if reason=='unclosed':
                    unclosed.append(result)
        if visited%10000==0:
            print('target',space['name'],'visited',visited,'rank1',rankone,
                  'H3zero',len(retained),'unclosed',len(unclosed),
                  'seconds',round(time.monotonic()-started,1),flush=True)
        if t==6:
            return
        for a in range(start,r):
            if mask>>a&1:
                continue
            nxt=close(mask,a)
            if nxt is None:
                continue
            if (nxt&((1<<a)-1))!=(mask&((1<<a)-1)):
                continue
            visit(nxt,a+1)

    visit(0,0)
    result={'target':space['name'],'full_hull_order':space['hull_size'],'form':form,
            'forbidden_actors':bad,'allowed_actors':good,'optional_actor_count':r,
            'closed_subsets':visited,'rank_one_images':rankone,
            'closed_histogram':[[*k,n] for k,n in sorted(hist.items())],
            'h3_histogram':[[*k,n] for k,n in sorted(h3hist.items())],
            'h3_zero_images':retained,'unclosed_images':unclosed,
            'elapsed_seconds':time.monotonic()-started}
    path=HERE/f'target_{space["name"]}_census.json'
    path.write_text(json.dumps(result,indent=2)+'\n')
    print('FINISHED',space['name'],'closed',visited,'rank1',rankone,'H3zero',len(retained),
          'unclosed',len(unclosed),'seconds',round(result['elapsed_seconds'],1),flush=True)
    return result


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--target',type=int,choices=(216,217,221))
    args=parser.parse_args()
    lines=json.loads((CP2/'line_analysis.json').read_text())['lines']
    for s in lines:
        if s['name'] in ((args.target,) if args.target else (216,217,221)):
            analyze(s)


if __name__=='__main__':
    main()
