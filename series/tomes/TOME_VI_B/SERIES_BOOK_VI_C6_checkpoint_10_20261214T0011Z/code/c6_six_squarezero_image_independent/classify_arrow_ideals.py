#!/usr/bin/env python3
"""Literal named arrow ideals, derived from the independent saved B618 pairs.

No B619/B622 source proof, program or dispositions are inputs.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6.
"""
from collections import Counter
from fractions import Fraction
from functools import reduce
from math import gcd,lcm
from pathlib import Path
import json
import sys

BASE=Path(__file__).resolve().parent
OLD=BASE.parent/'c6_six_row_census_independent'
sys.path.insert(0,str(OLD))
from classify_pairs import corners, fmpq


def primitive(v):
    v=[Fraction(str(x)) for x in v]
    denominator=lcm(*(x.denominator for x in v))
    numerators=[int(x*denominator) for x in v]
    divisor=reduce(gcd,(abs(x) for x in numerators),0)
    sign=1 if next(x for x in numerators if x)>0 else -1
    return [sign*x//divisor for x in numerators]


def main():
    matrices=[x['upper_triangular'] for x in json.loads((OLD/'row_actions.json').read_text())['matrices']]
    cache={}
    records=[]
    counts=Counter()
    pairs=Counter()
    for line in (OLD/'survivors.jsonl').open():
        pair=json.loads(line)
        family=pair['family']
        if family not in ('parallel_two_then_one','triangle_bypass'):
            continue
        pairs[family]+=1
        table=tuple(pair['table'])
        characters=pair['characters']
        if table not in cache:
            radical=[tuple(fmpq(x) for x in row) for row in pair['radical_basis']]
            cache[table]=corners(table,radical,[],characters)[0]
        co=cache[table]
        e,f=pair['top_character'],pair['socle_character']
        g=next(i for i in range(3) if i not in (e,f))
        choices=[('P(a)',g,f,3,1,1)] if family=='parallel_two_then_one' else [
            ('T(a)',f,g,3,1,1),('T(b)',g,e,2,2,1)]
        for name,target,source,we,wf,wg in choices:
            ideal=co[target,source]
            assert len(ideal)==1
            v=primitive(ideal[0])
            support=[i+1 for i,x in enumerate(v) if x]
            assert all(sum(v[i-1]*matrices[pair['actions'][i]][j] for i in range(1,7))==0
                       for j in range(3))
            if len(support)==1:
                result='basis actor becomes a band constant'
            elif len(support)==2 and sorted(v[i-1] for i in support)==[-1,1]:
                s,t=support
                assert matrices[pair['actions'][s]]==matrices[pair['actions'][t]]
                if matrices[pair['actions'][s]]!=[0,0,0]:
                    result='equal nonconstant row and column transformations'
                else:
                    result='unresolved: equal columns but possibly different constant rows'
            else:
                result='unresolved: nonelementary basis relation'
            weights=[0,0,0]
            weights[e],weights[f],weights[g]=we,wf,wg
            traces=[sum(weights[j]*characters[j][i] for j in range(3)) for i in range(6)]
            record=dict(independent_pair_line=pair['enumeration_line'],family=family,
                        ideal_name=name,ideal_corner=[target,source],ideal_vector=v,
                        support=support,vertex_dimensions=weights,column_augmentation_traces=traces,
                        disposition=result,table=pair['table'],actions=pair['actions'],
                        characters=characters,top_character=e,socle_character=f)
            records.append(record)
            counts[name,result]+=1
    with (BASE/'arrow_ideals.jsonl').open('w') as f:
        for record in records:f.write(json.dumps(record,separators=(',',':'))+'\n')
    report=dict(attribution='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6',
                input='Independent saved actual tables and radical witnesses; checked B621 arrow definitions.',
                pair_counts=dict(pairs),actual_monoids=len(cache),arrow_ideal_records=len(records),
                counts=[dict(ideal=name,disposition=result,count=n) for (name,result),n in sorted(counts.items())])
    (BASE/'arrow_ideal_summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    other=[r for r in records if r['disposition']=='unresolved: nonelementary basis relation']
    print('Nonelementary coefficient patterns:',dict(Counter(tuple(sorted(x for x in r['ideal_vector'] if x)) for r in other)))


if __name__=='__main__':main()
