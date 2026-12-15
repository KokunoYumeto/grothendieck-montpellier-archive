#!/usr/bin/env python3
"""Enumerate all small action images inside the independent rank-two hulls.

Each closed subset is generated exactly once by the Close-by-One rule.
Only the neutral form definitions and our independently computed hulls enter.
Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B;
SERIES_BOOK_VI_C6.
"""
from __future__ import annotations

import collections
import json
import sys
import time
from pathlib import Path
import numpy as np
from flint import fmpq_mat
from analyze_spaces import HERE, TRANS, A, CONST, IDENTITY, actor_product


def rankq(array):
    if array.size==0:
        return 0
    return int(fmpq_mat(array.tolist()).rank())


def small_bar(actors, degree):
    """Normalized two-sided bar over Q[S]/Q[K], with V and U ends."""
    t=len(actors)
    pos={x:i for i,x in enumerate(actors)}
    if degree==1:
        d=np.zeros((9,9*t),dtype=np.int64)
        for a,(sigma,tau) in enumerate(actors):
            for v in range(3):
                for u in range(3):
                    col=(v*t+a)*3+u
                    for w in range(3):
                        d[w*3+u,col]+=A[tau,w,v]
                        d[v*3+w,col]-=A[sigma,w,u]
        return d
    assert degree==2
    d=np.zeros((9*t,9*t*t),dtype=np.int64)
    for a,(sigma,tau) in enumerate(actors):
        for b,(alpha,beta) in enumerate(actors):
            ab=pos.get(actor_product(actors[a],actors[b]))
            for v in range(3):
                for u in range(3):
                    col=((v*t+a)*t+b)*3+u
                    for w in range(3):
                        d[(w*t+b)*3+u,col]+=A[tau,w,v]
                        d[(v*t+a)*3+w,col]+=A[alpha,w,u]
                    if ab is not None:
                        d[(v*t+ab)*3+u,col]-=1
    return d


def analyze_hull(space, cap=7):
    actors=[tuple(x) for x in space['hull']
            if not (x[0] in CONST and x[1] in CONST)
            and tuple(x)!=(IDENTITY,IDENTITY)]
    r=len(actors)
    pos={x:i for i,x in enumerate(actors)}
    mul=[[pos.get(actor_product(x,y),-1) for y in actors] for x in actors]
    singles=[small_bar([x],1) for x in actors]
    hist=collections.Counter(); rank_two=0; survivor=[]

    def close(mask,extra):
        pending=[extra]; closed=mask
        while pending:
            a=pending.pop()
            if closed>>a&1:
                continue
            closed|=1<<a
            if closed.bit_count()>cap:
                return None
            bs=[b for b in range(r) if closed>>b&1]
            for b in bs:
                for c in (mul[a][b],mul[b][a]):
                    if c>=0 and not (closed>>c&1):
                        pending.append(c)
        return closed

    def visit(mask,start):
        nonlocal rank_two
        ids=[a for a in range(r) if mask>>a&1]
        d1=np.concatenate([singles[a] for a in ids],axis=1) if ids else np.zeros((9,0),dtype=np.int64)
        rk1=rankq(d1)
        hist[(len(ids)+17,9-rk1)]+=1
        assert rk1<=7, (space['name'],mask,rk1)
        if rk1==7:
            rank_two+=1
            chosen=[actors[a] for a in ids]
            d2=small_bar(chosen,2)
            rk2=rankq(d2)
            h3=9*len(ids)-7-rk2
            assert h3>=0
            if h3==0:
                survivor.append({'size':len(ids)+17,'actors':chosen,
                                 'd1_rank':rk1,'d2_rank':rk2,'h3':h3})
        if len(ids)==cap:
            return
        for a in range(start,r):
            if mask>>a&1:
                continue
            nxt=close(mask,a)
            if nxt is None:
                continue
            # Canonical generation: no previously omitted lower index may enter.
            if (nxt & ((1<<a)-1)) != (mask & ((1<<a)-1)):
                continue
            visit(nxt,a+1)

    visit(0,0)
    return {'space':space['name'],'hull_size':space['hull_size'],
            'closed_subsets':sum(hist.values()),'rank_two_images':rank_two,
            'histogram':[[*k,n] for k,n in sorted(hist.items())],
            'h3_zero_images':survivor}


def main():
    data=json.loads((HERE/'rank_two_analysis.json').read_text())
    spaces=[s for s in data if not(s['equal_rows'] or s['equal_columns'])]
    path=HERE/'small_image_enumeration.json'
    done=json.loads(path.read_text()) if path.exists() and '--fresh' not in sys.argv else []
    seen={x['space'] for x in done}
    start=time.monotonic()
    for ix,s in enumerate(spaces):
        if s['name'] in seen:
            continue
        result=analyze_hull(s)
        done.append(result)
        path.write_text(json.dumps(done,indent=2)+'\n')
        if result['h3_zero_images'] or ix%10==0:
            print('space',s['name'],'hull',s['hull_size'],
                  'closed',result['closed_subsets'],'rank2',result['rank_two_images'],
                  'H3zero',len(result['h3_zero_images']),
                  'elapsed',round(time.monotonic()-start,1),flush=True)
    print('TOTAL',len(done),'hulls',sum(x['closed_subsets'] for x in done),'closed',
          sum(x['rank_two_images'] for x in done),'rank2',
          sum(len(x['h3_zero_images']) for x in done),'H3zero',flush=True)


if __name__=='__main__':
    main()
