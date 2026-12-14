#!/usr/bin/env python3
"""Independent exact degree-two cup tests in the small two-sided bar complex.

Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B;
SERIES_BOOK_VI_C6.
"""
from __future__ import annotations

import json
import sys
import time
import numpy as np
from analyze_spaces import HERE, TRANS, CONST, actor_product
from enumerate_images import small_bar, rankq


def cups(forms,actors):
    t=len(actors)
    f=np.array(forms,dtype=np.int64).reshape(2,3,3)
    z=np.zeros((2,4,4),dtype=np.int64)
    z[:,1:,1:]=f
    result=np.zeros((3,9*t*t),dtype=np.int64)
    for a,(sigma,tau) in enumerate(actors):
        ia=TRANS[sigma][0]
        for b,(alpha,beta) in enumerate(actors):
            jb=TRANS[beta][0]
            ab=actor_product(actors[a],actors[b])
            isconst=ab[0] in CONST and ab[1] in CONST
            if isconst:
                iab=TRANS[ab[0]][0]; jab=TRANS[ab[1]][0]
            for v in range(3):
                for u in range(3):
                    col=((v*t+a)*t+b)*3+u
                    for row,(ell,n) in enumerate(((0,0),(0,1),(1,1))):
                        value=z[ell,v+1,ia]*z[n,jb,u+1]
                        if isconst:
                            value-=z[ell,v+1,iab]*z[n,jab,u+1]
                        result[row,col]=value
    return result


def main():
    spaces={x['name']:x for x in json.loads((HERE/'rank_two_analysis.json').read_text())}
    allimages=json.loads((HERE/'small_image_enumeration.json').read_text())
    path=HERE/'small_image_cups.json'
    done=json.loads(path.read_text()) if path.exists() and '--fresh' not in sys.argv else []
    seen={x['space'] for x in done}
    start=time.monotonic()
    for hull in allimages:
        name=hull['space']
        if name in seen:
            continue
        forms=spaces[name]['forms']
        survivors=[]; counts={}
        for image in hull['h3_zero_images']:
            actors=[tuple(x) for x in image['actors']]
            d2=small_bar(actors,2)
            F=cups(forms,actors)
            added=rankq(np.concatenate((d2,F),axis=0))-image['d2_rank']
            assert added>=0
            counts[added]=counts.get(added,0)+1
            if added:
                survivors.append({**image,'cup_image_rank':added})
        done.append({'space':name,'cup_rank_counts':counts,'nonzero_cup_images':survivors})
        path.write_text(json.dumps(done,indent=2)+'\n')
        if survivors or len(done)%10==0:
            print('space',name,'images',len(hull['h3_zero_images']),
                  'cup ranks',counts,'elapsed',round(time.monotonic()-start,1),flush=True)
    print('TOTAL',len(done),'hulls',sum(sum(x['cup_rank_counts'].values()) for x in done),
          'H3zero images',sum(len(x['nonzero_cup_images']) for x in done),'cup-nonzero',flush=True)


if __name__=='__main__':
    main()
