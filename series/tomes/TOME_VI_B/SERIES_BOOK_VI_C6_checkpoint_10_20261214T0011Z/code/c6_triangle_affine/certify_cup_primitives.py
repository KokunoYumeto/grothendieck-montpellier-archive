"""Exact matrix-valued cup primitives on the literal 24-element sources.

Reuses openly the checked C6 balanced_cup_primitives.py method, but permits
different source labels with identical actors and takes the literal table
as input. Finite fields propose solutions only. Every returned identity is
checked over the integers, after clearing denominators. Failed proposals
are not cohomological exclusions. Completed cases are resumed, not replayed.
"""
from collections import Counter
from itertools import product
from math import lcm
from pathlib import Path
import argparse
import gzip
import json
import sys
import time

HERE=Path(__file__).parent
sys.path.insert(0,str(HERE.parent/'c6_rank_two'))
from balanced_cup_primitives import aug,reconstruct,PRIME


def certify(record):
    actors=[(tuple(a),tuple(b)) for a,b in record['actors']]
    table=record['table'];size=len(table);r,c=2,5;width=r*c
    assert actors[0]==(tuple(range(3)),tuple(range(6)))
    row,col=[aug(a) for a,b in actors],[aug(b) for a,b in actors]
    forms=[[list(f[2*j:2*j+2]) for j in range(5)] for f in record['balanced_forms']]
    assert len(forms)==2
    for n in range(size):
        for form in forms:
            assert all(sum(col[n][h][j]*form[h][i] for h in range(c))
                       ==sum(form[j][h]*row[n][h][i] for h in range(r))
                       for j,i in product(range(c),range(r)))
    pairs=list(product(range(2),repeat=2))
    def variable(n,j,i):return (n-1)*width+j*r+i
    def equations():
        for n,p in product(range(1,size),repeat=2):
            z=table[n][p];an,bp=actors[n][0][0],actors[p][1][0]
            for j,i in product(range(c),range(r)):
                terms={}
                def add(k,x):
                    terms[k]=terms.get(k,0)+x
                    if not terms[k]:del terms[k]
                if z:add(variable(z,j,i),1)
                for h in range(c):add(variable(p,h,i),-col[n][h][j])
                for h in range(r):add(variable(n,j,h),-row[p][h][i])
                rhs=[forms[a][j][an-1]*forms[b][bp-1][i] if an and bp else 0 for a,b in pairs]
                yield terms,rhs
    pivots={};failed=[False]*4;number=0
    for left,right in equations():
        number+=1
        v={j:x%PRIME for j,x in left.items() if x%PRIME};rhs=[x%PRIME for x in right]
        while v:
            k=min(v)
            if k not in pivots:
                inverse=pow(v[k],-1,PRIME)
                pivots[k]=({j:x*inverse%PRIME for j,x in v.items()},[x*inverse%PRIME for x in rhs])
                break
            old,old_rhs=pivots[k];z=v[k]
            for j,x in old.items():
                value=(v.get(j,0)-z*x)%PRIME
                if value:v[j]=value
                else:v.pop(j,None)
            rhs=[(x-z*y)%PRIME for x,y in zip(rhs,old_rhs)]
        if not v:failed=[a or bool(b) for a,b in zip(failed,rhs)]
    output={k:record[k] for k in ('case_index','source_index','column_index','row_index')}
    output.update(order=size,equations_per_product=number,unknowns=(size-1)*width,
                  proposal_prime=PRIME,proposal_rank=len(pivots),primitives=[],failed_pairs=[])
    for target,pair in enumerate(pairs):
        if failed[target]:
            output['failed_pairs'].append(pair);continue
        solution=[0]*((size-1)*width)
        for k in sorted(pivots,reverse=True):
            v,rhs=pivots[k]
            solution[k]=(rhs[target]-sum(x*solution[j] for j,x in v.items() if j!=k))%PRIME
        rational=[reconstruct(x) for x in solution]
        denominator=lcm(*(x.denominator for x in rational))
        integers=[int(x*denominator) for x in rational]
        for left,right in equations():
            assert sum(x*integers[j] for j,x in left.items())==denominator*right[target]
        sparse=[[j//width+1,(j%width)//r,j%r,x] for j,x in enumerate(integers) if x]
        output['primitives'].append({'pair':pair,'denominator':denominator,'nonzero_matrix_entries':sparse,
                                     'integer_matrix_equations_checked':number})
    output['all_products_certified']=not output['failed_pairs']
    return output


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--limit',type=int,default=None);args=parser.parse_args()
    start=time.monotonic();path=HERE/'cup_primitive_certificates.jsonl'
    completed={}
    if path.exists():
        completed={r['case_index']:r for r in map(json.loads,path.read_text().splitlines())}
    new=0
    with gzip.open(HERE/'full_source_cases.jsonl.gz','rt') as source,path.open('a') as output:
        for r in map(json.loads,source):
            if r['case_index'] in completed:continue
            if args.limit is not None and new>=args.limit:break
            result=certify(r);completed[r['case_index']]=result
            output.write(json.dumps(result)+'\n');output.flush();new+=1
            if new%25==0 or result['failed_pairs']:
                print('case',r['case_index'],'source',r['source_index'],'certified',result['all_products_certified'],
                      'seconds',round(time.monotonic()-start,2),flush=True)
    count=Counter(r['source_index'] for r in completed.values() if r['all_products_certified'])
    summary={'completed_cases':len(completed),'certified_cases':sum(count.values()),
             'certified_by_source':dict(count),'failed_cases':[r['case_index'] for r in completed.values() if not r['all_products_certified']],
             'new_cases_this_run':new,'seconds_this_run':time.monotonic()-start}
    (HERE/'cup_primitive_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2),flush=True)


if __name__=='__main__':main()
