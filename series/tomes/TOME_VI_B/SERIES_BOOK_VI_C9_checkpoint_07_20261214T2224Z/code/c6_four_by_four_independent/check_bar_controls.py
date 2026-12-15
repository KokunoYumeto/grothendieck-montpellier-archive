#!/usr/bin/env python3
"""Controls for the independently derived compressed-bar formulas.

This compares the quotient algebra with the full monoid algebra and detects
the nonzero mixed product in the explicit 25-element product example.
Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B;
SERIES_BOOK_VI_C6.
"""
import itertools
import json
import numpy as np
from analyze_spaces import HERE, TRANS, TINDEX, CONST, IDENTITY
from enumerate_images import small_bar,rankq
from cup_images import cups


def full_cups(forms,actors):
    t=len(actors)
    fs=np.array(forms,dtype=np.int64).reshape(2,3,3)
    z=np.zeros((2,4,4),dtype=np.int64); z[:,1:,1:]=fs
    result=np.zeros((3,9*t*t),dtype=np.int64)
    for a,(sigma,tau) in enumerate(actors):
        ia=TRANS[sigma][0]
        for b,(alpha,beta) in enumerate(actors):
            jb=TRANS[beta][0]
            for v in range(3):
                for u in range(3):
                    col=((v*t+a)*t+b)*3+u
                    for row,(ell,n) in enumerate(((0,0),(0,1),(1,1))):
                        result[row,col]=z[ell,v+1,ia]*z[n,jb,u+1]
    return result


def analyze(forms,actors,full=False):
    d1=small_bar(actors,1); d2=small_bar(actors,2)
    assert not np.any(d1@d2)
    r1=rankq(d1); r2=rankq(d2)
    f=full_cups(forms,actors) if full else cups(forms,actors)
    individual=[rankq(np.concatenate((d2,f[k:k+1]),axis=0))-r2 for k in range(3)]
    combined=rankq(np.concatenate((d2,f),axis=0))-r2
    return {'bar_letters':len(actors),'d1_rank':r1,'d2_rank':r2,
            'h2':9-r1,'h3':9*len(actors)-r1-r2,
            'individual_cup_ranks':individual,'cup_span_rank':combined}


def main():
    states=[None,*itertools.product(range(2),repeat=2)]
    product=set()
    for x,y in itertools.product(states,repeat=2):
        def action(point,side):
            bits=(point//2,point%2)
            return 2*(bits[0] if x is None else x[side])+(bits[1] if y is None else y[side])
        product.add((TINDEX[tuple(action(i,0) for i in range(4))],
                     TINDEX[tuple(action(j,1) for j in range(4))]))
    assert len(product)==25
    x=np.array([0,1,1]); y=np.array([1,0,1])
    forms=[np.outer(x,x).reshape(9).tolist(),np.outer(y,y).reshape(9).tolist()]
    full=sorted(product-{(IDENTITY,IDENTITY)})
    reduced=[a for a in full if not(a[0] in CONST and a[1] in CONST)]
    out={'product25':{'reduced':analyze(forms,reduced),'full':analyze(forms,full,True)}}
    assert out['product25']['reduced']['h2']==2
    assert out['product25']['reduced']['h3']==0
    assert out['product25']['reduced']['individual_cup_ranks']==[0,1,0]
    assert out['product25']['reduced']['cup_span_rank']==1
    assert out['product25']['full']['individual_cup_ranks']==[0,1,0]
    assert out['product25']['full']['cup_span_rank']==1
    spaces={x['name']:x for x in json.loads((HERE/'rank_two_analysis.json').read_text())}
    images=json.loads((HERE/'small_image_enumeration.json').read_text())
    choices=[h for h in images if h['space'] in (137,141,432)]
    out['small_image_controls']=[]
    constants=[(s,t) for s in CONST for t in CONST]
    for h in choices:
        example=h['h3_zero_images'][0]
        actors=[tuple(a) for a in example['actors']]
        forms=spaces[h['space']]['forms']
        reduced_result=analyze(forms,actors)
        full_result=analyze(forms,sorted(constants+actors),True)
        assert reduced_result['h2']==full_result['h2']==2
        assert reduced_result['h3']==full_result['h3']==0
        assert reduced_result['cup_span_rank']==full_result['cup_span_rank']==0
        out['small_image_controls'].append({'space':h['space'],'size':example['size'],
                                            'reduced':reduced_result,'full':full_result})
    (HERE/'bar_controls.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
