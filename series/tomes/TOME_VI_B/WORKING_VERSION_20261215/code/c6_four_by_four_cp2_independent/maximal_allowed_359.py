#!/usr/bin/env python3
"""Maximal submonoids using only the source-admissible actors of hull 359.

Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B;
SERIES_BOOK_VI_C6. This is an independent exact clique-refinement proof.
"""
import argparse
import json
import sys
from pathlib import Path
from flint import fmpz_mat

DEFAULT_HERE=Path(__file__).resolve().parent


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--data-dir',type=Path,default=DEFAULT_HERE)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    here=args.data_dir.resolve()
    sys.path.insert(0,str(here))
    from check_integral_mod_two import binary_primitive,small_bar,CONST,IDENTITY
    from check_hull_squares import square,actor_product
    case=next(x for x in json.loads((here/'cyclic_restrictions.json').read_text()) if x['name']==359)
    good=set(map(tuple,case['allowed_actors']))
    actors=[tuple(x) for x in case['allowed_actors']
            if not(x[0] in CONST and x[1] in CONST) and tuple(x)!=(IDENTITY,IDENTITY)]
    n=len(actors); pos={a:i for i,a in enumerate(actors)}

    def product_index(a,b):
        c=actor_product(a,b)
        if c not in good:
            return -2
        return pos.get(c,-1)

    mul=[[product_index(a,b) for b in actors] for a in actors]
    visited=set(); leaves=set(); nodes=[]; stats={'containers':0,'cliques':0}

    def inside(c,mask):
        return c==-1 or c>=0 and mask>>c&1

    def maximal_cliques(mask,neighbors):
        result=[]
        def visit(r,p,x):
            if not(p|x):
                result.append(r)
                return
            choices=[v for v in range(n) if (p|x)>>v&1]
            pivot=max(choices,key=lambda v:(p&neighbors[v]).bit_count())
            todo=p&~neighbors[pivot]
            while todo:
                bit=todo&-todo;v=bit.bit_length()-1
                visit(r|bit,p&neighbors[v],x&neighbors[v])
                p&=~bit;x|=bit;todo&=~bit
        visit(0,mask,0)
        return result

    def refine(mask):
        if mask in visited:
            return
        visited.add(mask);stats['containers']+=1
        valid=sum(1<<a for a in range(n) if mask>>a&1 and inside(mul[a][a],mask))
        if valid!=mask:
            nodes.append({'mask':mask,'kind':'square_filter','children':[valid]})
            refine(valid)
            return
        neighbors=[0]*n
        ids=[a for a in range(n) if mask>>a&1]
        for a in ids:
            for b in ids:
                if a!=b and inside(mul[a][b],mask) and inside(mul[b][a],mask):
                    neighbors[a]|=1<<b
        if all(neighbors[a]==mask&~(1<<a) for a in ids):
            assert all(inside(mul[a][b],mask) for a in ids for b in ids)
            leaves.add(mask)
            nodes.append({'mask':mask,'kind':'closed_leaf','children':[]})
            return
        cliques=maximal_cliques(mask,neighbors);stats['cliques']+=len(cliques)
        assert all(c!=mask and c&mask==c for c in cliques)
        nodes.append({'mask':mask,'kind':'maximal_cliques','neighbors':neighbors,'children':cliques})
        for c in cliques:
            refine(c)

    refine((1<<n)-1)
    maximal=[c for c in leaves if not any(c!=d and c&d==c for d in leaves)]
    maximal.sort(key=lambda c:(c.bit_count(),c))
    output={'source_space':359,'form':case['form'],'allowed_nonconstant_nonidentity_actors':actors,
            'search_statistics':stats,'refinement_nodes':nodes,
            'closed_leaf_count':len(leaves),'maximal_closed_count':len(maximal),'maximal_monoids':[]}
    print('STATS',stats,'leaves',len(leaves),'maximal',len(maximal),flush=True)
    for mask in maximal:
        chosen=[actors[a] for a in range(n) if mask>>a&1]
        d1=small_bar(chosen,1);snf=fmpz_mat(d1.tolist()).snf()
        diag=[abs(int(snf[i,i])) for i in range(9) if snf[i,i]]
        result={'actor_mask':mask,'order':17+len(chosen),'actors':chosen,
                'h2_free_rank':9-len(diag),'h2_torsion':[x for x in diag if x>1]}
        if result['h2_free_rank']==1 and not result['h2_torsion']:
            d2=small_bar(chosen,2);F=square(case['form'],chosen)
            result.update(binary_primitive(d2,F))
        assert result['h2_free_rank']>1 or result['h2_torsion'] or result.get('square_zero_mod_two')
        output['maximal_monoids'].append(result)
        print('MAXIMAL',result['order'],'H2',result['h2_free_rank'],result['h2_torsion'],
              'square_mod2',result.get('square_zero_mod_two'),flush=True)
    output['all_maximal_cases_excluded']=True
    path=args.output or here/'maximal_allowed_359.json'
    path.write_text(json.dumps(output,indent=2)+'\n')


if __name__=='__main__':
    main()
