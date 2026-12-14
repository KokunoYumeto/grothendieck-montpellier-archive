#!/usr/bin/env python3
"""Bounded upper-model search in the four independently defined F3 hulls.

Exactly 1,915 subsets of at most four optional aperiodic actors are tested.
Only multiplication closure and integral second homology are tested here;
no Moore-space homotopy conclusion is claimed by this program.
"""
from itertools import combinations
from collections import Counter
from pathlib import Path
import json
from sympy import Matrix,ZZ
from sympy.matrices.normalforms import smith_normal_form
from form_hulls import ROW_ID,COL_ID,mul,aug

HERE=Path(__file__).resolve().parent
FIXED=[(ROW_ID,COL_ID)]+[((i,i,i),(j,j,j,j)) for i in range(3) for j in range(4)]

def rank_mod(a,p):
    a=[[x%p for x in row] for row in a];k=0
    for j in range(len(a[0]) if a else 0):
        pivot=next((i for i in range(k,len(a)) if a[i][j]),None)
        if pivot is None:continue
        a[k],a[pivot]=a[pivot],a[k]
        inverse=pow(a[k][j],-1,p);a[k]=[(x*inverse)%p for x in a[k]]
        for i in range(k+1,len(a)):
            if a[i][j]:
                c=a[i][j];a[i]=[(x-c*y)%p for x,y in zip(a[i],a[k])]
        k+=1
    return k

def relation_matrix(extras):
    columns=[]
    for s,t in extras:
        a=aug(s);b=aug(t)
        for j in range(3):
            for i in range(2):
                columns.append([b[k][j]*int(l==i)-int(k==j)*a[l][i]
                                for k in range(3) for l in range(2)])
    return [list(row) for row in zip(*columns)] if columns else [[] for _ in range(6)]

def main():
    definitions=json.loads((HERE/'form_hulls.json').read_text())
    raw=0;closed=Counter();candidates=[];by_hull=[]
    for rec in definitions['hulls']:
        optional=[tuple(map(tuple,a)) for a in rec['aperiodic_optional']]
        counts=Counter()
        for k in range(min(4,len(optional))+1):
            for indices in combinations(range(len(optional)),k):
                raw+=1
                extras=[optional[j] for j in indices]
                actors=FIXED+extras;actor_set=set(actors)
                if any(mul(a,b) not in actor_set for a in extras for b in extras):continue
                counts[k]+=1;closed[k]+=1
                relations=relation_matrix(extras)
                if rank_mod(relations,3)!=5 or rank_mod(relations,5)!=6:continue
                smith=smith_normal_form(Matrix(relations),domain=ZZ)
                invariants=[abs(int(smith[j,j])) for j in range(6)]
                if invariants!=[1,1,1,1,1,3]:continue
                lookup={a:j for j,a in enumerate(actors)}
                candidates.append({'index':len(candidates),'hull':rec['index'],
                                   'form_mod_three':rec['form'],
                                   'optional_indices':indices,'order':len(actors),
                                   'actors':actors,
                                   'table':[[lookup[mul(a,b)] for b in actors] for a in actors],
                                   'h2_relation_matrix':relations,'h2_smith_diagonal':invariants})
        by_hull.append({'hull':rec['index'],'closed_by_optional_count':dict(counts)})
    assert raw==1915
    summary={'subsets_tested':raw,'closed_by_optional_count':dict(closed),
             'integral_H2_Z3_candidates':len(candidates),
             'candidate_orders':dict(Counter(r['order'] for r in candidates)),
             'candidate_hulls':dict(Counter(r['hull'] for r in candidates))}
    (HERE/'candidate_models.json').write_text(json.dumps({'summary':summary,
                    'closure_counts':by_hull,'candidates':candidates},indent=2)+'\n')
    print(json.dumps(summary,indent=2))
    for r in candidates:
        print('candidate',r['index'],'hull',r['hull'],'optional',r['optional_indices'],'actors',r['actors'][13:])

if __name__=='__main__':main()
