#!/usr/bin/env python3
"""Prove exhaustiveness of the neutral list by exact one-actor closure.

No assertion of exhaustiveness from the neutral file is trusted. Starting
at Q^9, all intersections with each of the 4^8 actor balancing kernels are
checked, modulo the 4! by 4! relabelling group, down to dimension two.

Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B;
SERIES_BOOK_VI_C6.
"""
from __future__ import annotations

import collections
import itertools
import json
import math
import time
import numpy as np
from flint import fmpq_mat
from analyze_spaces import HERE, NEUTRAL, TRANS, TINDEX, A


PERMS=tuple(itertools.permutations(range(4)))
PA=np.array([A[TINDEX[p]] for p in PERMS],dtype=np.int64)
GROUP=tuple(itertools.product(range(24),repeat=2))
KRON=np.array([np.kron(PA[p],PA[q]) for p,q in GROUP],dtype=np.int64)


def key(matrix):
    m=matrix if isinstance(matrix,fmpq_mat) else fmpq_mat(matrix.tolist() if isinstance(matrix,np.ndarray) else matrix)
    rr,rank=m.rref()
    # Use exact RREF and primitive integral rows for compact, collision-free keys.
    rows=[]
    for i in range(rank):
        den=1
        for j in range(rr.ncols()):
            den=math.lcm(den,int(rr[i,j].q))
        rows.extend(int(rr[i,j]*den) for j in range(rr.ncols()))
    return tuple(rows)


def conjugations():
    out=[]
    for p in PERMS:
        inv=[p.index(i) for i in range(4)]
        out.append([TINDEX[tuple(inv[t[p[i]]] for i in range(4))] for t in TRANS])
    return np.array(out,dtype=np.int64)


CONJ=conjugations()


def orbit_representatives(stabilizer):
    seen=np.zeros(65536,dtype=np.bool_)
    for actor in range(65536):
        if seen[actor]:
            continue
        sigma,tau=divmod(actor,256)
        images=[int(CONJ[q,sigma])*256+int(CONJ[p,tau])
                for p,q in (GROUP[g] for g in stabilizer)]
        seen[images]=True
        yield sigma,tau


def intersection_key(forms,restriction):
    r,rank=fmpq_mat(restriction.tolist()).rref()
    d=len(forms)
    if rank>d-2:
        return None, d-rank
    pivots=[]
    for row in range(rank):
        pivots.append(next(c for c in range(d) if r[row,c]))
    free=[c for c in range(d) if c not in pivots]
    kernel=fmpq_mat(len(free),d)
    for j,c in enumerate(free):
        kernel[j,c]=1
        for row,p in enumerate(pivots):
            kernel[j,p]=-r[row,c]
    return key(kernel*fmpq_mat(forms)), d-rank


def main():
    start=time.monotonic()
    allspaces=json.loads(NEUTRAL.read_text())['spaces']
    spaces=[s for s in allspaces if len(s['balanced_forms'])>=2]
    lookup={}; stabilizers={}; overlaps=[]
    for ix,s in enumerate(spaces):
        forms=np.array(s['balanced_forms'],dtype=np.int64)
        own=key(forms); stab=[]
        images=np.einsum('di,gij->gdj',forms,KRON)
        for g,im in enumerate(images):
            k=key(im)
            if k==own:
                stab.append(g)
            if k in lookup and lookup[k]!=s['name']:
                overlaps.append((lookup[k],s['name']))
            else:
                lookup[k]=s['name']
        stabilizers[s['name']]=stab
        if ix%50==0:
            print('orbits',ix,'keys',len(lookup),'elapsed',round(time.monotonic()-start,1),flush=True)
    assert any(len(s['balanced_forms'])==9 for s in spaces)
    report={'listed_spaces_dimension_at_least_two':len(spaces),
            'distinct_labelled_spaces':len(lookup),
            'overlapping_orbit_pairs':sorted(set(overlaps)),
            'checked':[],'missing':[]}
    for ix,s in enumerate(spaces):
        forms=s['balanced_forms']; d=len(forms)
        if d==2:
            continue
        fs=np.array(forms,dtype=np.int64).reshape(d,3,3)
        left=np.einsum('tji,djk->tdik',A,fs).transpose(0,2,3,1).reshape(256,9,d)
        right=np.einsum('dij,tjk->tdik',fs,A).transpose(0,2,3,1).reshape(256,9,d)
        children={}; dimensions=collections.Counter(); tested=0
        if d==3:
            # Rank at most one is equivalent to all nine rows being collinear.
            # All integer values are tiny, and no division or floating point occurs.
            diff=(left[None,:,:,:]-right[:,None,:,:]).reshape(65536,9,3)
            nonzero=np.any(diff!=0,axis=2)
            pivot=np.argmax(nonzero,axis=1)
            first=diff[np.arange(65536),pivot,:]
            good=np.all(np.cross(diff,first[:,None,:])==0,axis=(1,2))
            directions={}
            for actor in np.flatnonzero(good):
                vec=tuple(map(int,first[actor]))
                if not any(vec):
                    continue
                gcd=math.gcd(*vec)
                vec=tuple(x//gcd for x in vec)
                if next(x for x in vec if x)<0:
                    vec=tuple(-x for x in vec)
                directions.setdefault(vec,int(actor))
            for vec,actor in directions.items():
                p=next(i for i,x in enumerate(vec) if x)
                basis=np.array([vec[p]*np.array(forms[j])-vec[j]*np.array(forms[p])
                                for j in range(3) if j!=p],dtype=np.int64)
                children[key(basis)]=divmod(actor,256)
            tested=65536
            dimensions={'rank_one_directions':len(directions),
                        'rank_zero_actors':int(np.sum(~np.any(nonzero,axis=1))),
                        'rank_one_actors':int(np.sum(good & np.any(nonzero,axis=1)))}
        else:
            for sigma,tau in orbit_representatives(stabilizers[s['name']]):
                tested+=1
                k,dim=intersection_key(forms,left[tau]-right[sigma])
                dimensions[dim]+=1
                if k is not None:
                    children.setdefault(k,(sigma,tau))
        for k,actor in children.items():
            if k not in lookup:
                report['missing'].append({'parent':s['name'],'actor':actor,'key':k})
        report['checked'].append({'space':s['name'],'dimension':d,
                                  'stabilizer_size':len(stabilizers[s['name']]),
                                  'actors_or_orbits_checked':tested,
                                  'distinct_children_checked':len(children),
                                  'dimension_counts':dict(dimensions)})
        (HERE/'completeness_check.json').write_text(json.dumps(report,indent=2)+'\n')
        if len(report['checked'])%10==0 or report['missing']:
            print('closure',len(report['checked']),'space',s['name'],
                  'children',len(children),'missing',len(report['missing']),
                  'elapsed',round(time.monotonic()-start,1),flush=True)
    report['complete_to_dimension_two']=not report['missing']
    report['elapsed_seconds']=time.monotonic()-start
    (HERE/'completeness_check.json').write_text(json.dumps(report,indent=2)+'\n')
    print('COMPLETE',report['complete_to_dimension_two'],'missing',len(report['missing']),
          'elapsed',round(report['elapsed_seconds'],1),flush=True)


if __name__=='__main__':
    main()
