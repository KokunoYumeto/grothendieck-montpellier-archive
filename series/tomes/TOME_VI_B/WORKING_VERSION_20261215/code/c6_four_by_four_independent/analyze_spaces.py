#!/usr/bin/env python3
"""Independent exact combinatorics of the neutral four-by-four form spaces.

Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
TOME_VI_B; SERIES_BOOK_VI_C6. This file reads only the neutral form definitions.
"""
from __future__ import annotations

import collections
import itertools
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
NEUTRAL = HERE.parent / "c6_rank_two" / "four_by_four_neutral_spaces.json"
TRANS = tuple(itertools.product(range(4), repeat=4))
TINDEX = {t: i for i,t in enumerate(TRANS)}
A = np.array([[[int(t[j] == i)-int(t[0] == i) for j in range(1,4)]
                for i in range(1,4)] for t in TRANS], dtype=np.int64)
CONST = {TINDEX[(i,)*4] for i in range(4)}
IDENTITY = TINDEX[(0,1,2,3)]


def hull(forms):
    """Actor (sigma,tau): A_tau^t L = L A_sigma; all arithmetic integral."""
    fs = np.array(forms, dtype=np.int64).reshape(-1,3,3)
    left = np.einsum('tji,djk->tdik', A, fs).reshape(256,-1)
    right = np.einsum('dij,tjk->tdik', fs,A).reshape(256,-1)
    by_left = collections.defaultdict(list)
    for tau,row in enumerate(left):
        by_left[tuple(row)].append(tau)
    return [(sigma,tau) for sigma,row in enumerate(right)
            for tau in by_left[tuple(row)]]


def equal_rows_columns(forms):
    f = np.array(forms, dtype=np.int64).reshape(-1,3,3)
    z=np.zeros((len(f),4,4),dtype=np.int64)
    z[:,1:,1:]=f
    rows=[(i,j) for i in range(4) for j in range(i+1,4)
          if np.array_equal(z[:,i,:],z[:,j,:])]
    cols=[(i,j) for i in range(4) for j in range(i+1,4)
          if np.array_equal(z[:,:,i],z[:,:,j])]
    return rows,cols


def entire_rank_one_pencil(forms):
    f=np.array(forms,dtype=np.int64).reshape(-1,3,3)
    if len(f)!=2:
        return False
    for x,y in itertools.combinations(range(3),2):
        for u,v in itertools.combinations(range(3),2):
            a,b=f
            coeff=(a[x,u]*a[y,v]-a[x,v]*a[y,u],
                   a[x,u]*b[y,v]+b[x,u]*a[y,v]-a[x,v]*b[y,u]-b[x,v]*a[y,u],
                   b[x,u]*b[y,v]-b[x,v]*b[y,u])
            if any(coeff):
                return False
    return True


def actor_product(x,y):
    s,t=x
    a,b=y
    sigma=TRANS[s]; tau=TRANS[t]; alpha=TRANS[a]; beta=TRANS[b]
    return TINDEX[tuple(sigma[alpha[i]] for i in range(4))], TINDEX[tuple(beta[tau[i]] for i in range(4))]


def main():
    data=json.loads(NEUTRAL.read_text())
    out=[]
    for s in data['spaces']:
        if len(s['balanced_forms'])!=2:
            continue
        h=hull(s['balanced_forms'])
        er,ec=equal_rows_columns(s['balanced_forms'])
        out.append({'name':s['name'],'forms':s['balanced_forms'],
                    'hull_size':len(h),'hull':h,
                    'equal_rows':er,'equal_columns':ec,
                    'entire_rank_one':entire_rank_one_pencil(s['balanced_forms'])})
    (HERE/'rank_two_analysis.json').write_text(json.dumps(out,indent=2)+'\n')
    print('rank-two spaces',len(out))
    print('hull sizes',dict(sorted(collections.Counter(s['hull_size'] for s in out).items())))
    print('with equal rows or columns',sum(bool(s['equal_rows'] or s['equal_columns']) for s in out))
    print('entire rank-one pencils',sum(s['entire_rank_one'] for s in out))
    remain=[s for s in out if not (s['equal_rows'] or s['equal_columns'] or s['entire_rank_one'])]
    print('remaining names and sizes',[(s['name'],s['hull_size']) for s in remain])


if __name__=='__main__':
    main()
