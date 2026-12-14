#!/usr/bin/env python3
"""Extend this worker's prior lattice closure proof from dimension two to one.

Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B;
SERIES_BOOK_VI_C6. All new rank-one intersections are checked exactly.
"""
import json
import math
import sys
import time
from pathlib import Path
import numpy as np
from flint import fmpq_mat

HERE=Path(__file__).resolve().parent
OLD=HERE.parent/'c6_four_by_four_independent'
sys.path.insert(0,str(OLD))
from analyze_spaces import NEUTRAL,A
from verify_completeness import KRON,key,orbit_representatives


def primitive(vector):
    v=tuple(map(int,vector)); g=math.gcd(*v)
    assert g
    v=tuple(x//g for x in v)
    return tuple(-x for x in v) if next(x for x in v if x)<0 else v


def primitive_rows(a):
    g=np.gcd.reduce(np.abs(a),axis=1)
    assert np.all(g)
    b=a//g[:,None]
    p=np.argmax(b!=0,axis=1)
    sign=np.sign(b[np.arange(len(b)),p])
    return b*sign[:,None]


def main():
    start=time.monotonic()
    prior=json.loads((OLD/'completeness_check.json').read_text())
    assert prior['complete_to_dimension_two'] and not prior['missing']
    spaces=json.loads(NEUTRAL.read_text())['spaces']
    lines=[s for s in spaces if len(s['balanced_forms'])==1]
    lookup={}; overlap=[]
    for s in lines:
        forms=np.array(s['balanced_forms'],dtype=np.int64)
        images=np.einsum('di,gij->gdj',forms,KRON).reshape(576,9)
        for im in images:
            k=primitive(im)
            if k in lookup and lookup[k]!=s['name']:
                overlap.append((lookup[k],s['name']))
            lookup[k]=s['name']
    report={'prior_dimension_two_closure_used':True,'line_representatives':len(lines),
            'distinct_labelled_lines':len(lookup),'overlapping_line_orbits':sorted(set(overlap)),
            'checked':[],'missing':[]}
    for s in spaces:
        forms=s['balanced_forms']; d=len(forms)
        if d<2:
            continue
        f=np.array(forms,dtype=np.int64); fs=f.reshape(d,3,3)
        left=np.einsum('tji,djk->tdik',A,fs).transpose(0,2,3,1).reshape(256,9,d)
        right=np.einsum('dij,tjk->tdik',fs,A).transpose(0,2,3,1).reshape(256,9,d)
        children={}; checked=0; rank_one_actors=None
        if d in (2,3):
            diff=(left[None,:,:,:]-right[:,None,:,:]).reshape(65536,9,d)
            nonzero=np.any(diff!=0,axis=2)
            pivot=np.argmax(nonzero,axis=1)
            first=diff[np.arange(65536),pivot,:]
            if d==2:
                determinants=diff[:,:,0]*first[:,None,1]-diff[:,:,1]*first[:,None,0]
                good=np.all(determinants==0,axis=1)&np.any(nonzero,axis=1)
                null=np.stack((-first[good,1],first[good,0]),axis=1)
            else:
                cross=np.cross(first[:,None,:],diff)
                nonzero_cross=np.any(cross!=0,axis=2)
                second=np.argmax(nonzero_cross,axis=1)
                normal=cross[np.arange(65536),second,:]
                dots=np.einsum('aij,aj->ai',diff,normal)
                good=np.any(nonzero_cross,axis=1)&np.all(dots==0,axis=1)
                null=normal[good]
            rank_one_actors=int(np.sum(good))
            actors=np.flatnonzero(good)
            directions,where=np.unique(primitive_rows(null),axis=0,return_index=True)
            for vec,index in zip(directions,where):
                children[primitive(vec@f)]=divmod(int(actors[index]),256)
            checked=65536
        else:
            own=key(f)
            images=np.einsum('di,gij->gdj',f,KRON)
            stabilizer=[g for g,im in enumerate(images) if key(im)==own]
            for sigma,tau in orbit_representatives(stabilizer):
                checked+=1
                rr,rank=fmpq_mat((left[tau]-right[sigma]).tolist()).rref()
                if rank!=d-1:
                    continue
                piv=[next(j for j in range(d) if rr[i,j]) for i in range(rank)]
                free=next(j for j in range(d) if j not in piv)
                coeff=fmpq_mat(1,d); coeff[0,free]=1
                for i,j in enumerate(piv):
                    coeff[0,j]=-rr[i,free]
                row=coeff*fmpq_mat(forms)
                den=math.lcm(*(int(row[0,j].q) for j in range(9)))
                children[primitive(int(row[0,j]*den) for j in range(9))]=(sigma,tau)
        for k,actor in children.items():
            if k not in lookup:
                report['missing'].append({'parent':s['name'],'actor':actor,'line':k})
        report['checked'].append({'space':s['name'],'dimension':d,
                                  'actors_or_orbits_checked':checked,
                                  'labelled_line_children':len(children),
                                  'actors_cutting_to_a_line':rank_one_actors})
        if len(report['checked'])%20==0 or report['missing']:
            (HERE/'line_completeness.json').write_text(json.dumps(report,indent=2)+'\n')
            print('checked',len(report['checked']),'space',s['name'],
                  'line children',len(children),'missing',len(report['missing']),
                  'elapsed',round(time.monotonic()-start,1),flush=True)
    report['complete_to_dimension_one']=not report['missing']
    report['elapsed_seconds']=time.monotonic()-start
    (HERE/'line_completeness.json').write_text(json.dumps(report,indent=2)+'\n')
    print('COMPLETE',report['complete_to_dimension_one'],'labelled lines',len(lookup),
          'elapsed',round(report['elapsed_seconds'],1),flush=True)


if __name__=='__main__':
    main()
