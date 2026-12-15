#!/usr/bin/env python3
"""Universal partial affine-cocycle certificates, invariant under rational V iso.

No literal three-point realization is fixed for the displacement variables.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6.
"""
from collections import Counter
from pathlib import Path
import json
import sys

BASE=Path(__file__).resolve().parent
OLD=BASE.parent/'c6_six_row_census_independent'
sys.path.insert(0,str(OLD))
from classify_pairs import fmpq,fmpq_mat,kernel


def affine_equations(record,matrices):
    equations=[]; labels=[]
    for i in range(1,7):
        a,b,d=matrices[record['actions'][i]]
        matrix=((a,b),(0,d))
        for j in range(1,7):
            u=record['table'][7*i+j]
            if not u:continue  # a band product has its own constant displacement
            for r in range(2):
                row=[0]*12
                row[2*(u-1)+r]+=1
                row[2*(i-1)+r]-=1
                for k in range(2):row[2*(j-1)+k]-=matrix[r][k]
                equations.append(row);labels.append([i,j,u,r])
    return equations,labels,kernel(equations,12)


def combination_certificate(equations,labels,target):
    m=len(equations)
    augmented=[[equations[j][i] for j in range(m)]+[target[i]] for i in range(12)]
    rr,rank=fmpq_mat(augmented).rref()
    solution=[fmpq(0)]*m
    for i in range(rank):
        p=next(j for j in range(m+1) if rr[i,j])
        if p==m:return None
        solution[p]=rr[i,m]
    assert all(sum((solution[j]*equations[j][i] for j in range(m)),fmpq(0))==target[i]
               for i in range(12))
    return [dict(product=labels[j][:3],coordinate=labels[j][3],coefficient=str(x))
            for j,x in enumerate(solution) if x]


def main():
    matrices=[x['upper_triangular'] for x in json.loads((OLD/'row_actions.json').read_text())['matrices']]
    cache={}; counts=Counter(); output=[]
    for line in (BASE/'arrow_ideals.jsonl').open():
        record=json.loads(line)
        result=record['disposition']
        if result=='unresolved: equal columns but possibly different constant rows':
            identifier=record['independent_pair_line']
            if identifier not in cache:cache[identifier]=affine_equations(record,matrices)
            equations,labels,nullspace=cache[identifier]
            s,t=record['support']
            certs=[]
            for r in range(2):
                target=[0]*12
                target[2*(s-1)+r]=1;target[2*(t-1)+r]=-1
                certs.append(combination_certificate(equations,labels,target))
            if all(c is not None for c in certs):
                result='universal affine equations force equal actor images'
            else:
                result='unresolved: affine displacement difference survives'
            record['affine_difference_certificates']=certs
            record['partial_affine_cocycle_dimension']=len(nullspace)
        record['universal_disposition']=result
        output.append(record);counts[record['ideal_name'],result]+=1
    with (BASE/'universal_arrow_cases.jsonl').open('w') as f:
        for item in output:f.write(json.dumps(item,separators=(',',':'))+'\n')
    summary=dict(attribution='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6',
                 arrow_ideal_records=len(output),
                 scope='Arbitrary rationally isomorphic row augmentation realizations; all nonzero outside products retained.',
                 cases=[dict(ideal=name,disposition=result,count=n) for (name,result),n in sorted(counts.items())])
    (BASE/'universal_arrow_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__=='__main__':main()
