#!/usr/bin/env python3
"""All literal row lifts on outside labels, with nonzero products retained.

This is a necessary actual-source gate, not a reconstruction of a band source.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import json

BASE=Path(__file__).resolve().parent
OLD=BASE.parent/'c6_six_row_census_independent'


def main():
    row=json.loads((OLD/'row_actions.json').read_text())
    transforms=[r['transformations'] for r in row['matrices']]
    cache={}
    cases=[]
    totals=Counter()
    for line in (BASE/'arrow_ideals.jsonl').open():
        record=json.loads(line)
        identifier=record['independent_pair_line']
        if identifier not in cache:
            table=record['table']; choices=[transforms[a] for a in record['actions'][1:]]
            lifts=[]
            for maps in product(*choices):
                full=[None]+list(maps)
                valid=True
                for i in range(1,7):
                    for j in range(1,7):
                        comp=[full[i][full[j][x]] for x in range(3)]
                        result=table[7*i+j]
                        if result:
                            if comp!=full[result]:valid=False;break
                        else:
                            assert len(set(comp))==1
                    if not valid:break
                if valid:lifts.append(full[1:])
            cache[identifier]=dict(independent_pair_line=identifier,lifts=lifts,
                                   table=table,actions=record['actions'])
        lifts=cache[identifier]['lifts']
        record['row_lift_count']=len(lifts)
        record['column_fixed_point_counts']=[x+1 for x in record['column_augmentation_traces']]
        if not lifts:
            result='no actual outside-row lift'
        elif any(x<0 or x>6 for x in record['column_fixed_point_counts']):
            result='impossible column fixed-point count'
        elif record['disposition']=='unresolved: equal columns but possibly different constant rows':
            s,t=record['support']
            distinct=[i for i,maps in enumerate(lifts) if maps[s-1]!=maps[t-1]]
            record['different_row_constant_lift_indices']=distinct
            result=('unresolved: distinct row constants survive outside products' if distinct
                    else 'actual row lifts force equal actor images')
        else:
            result=record['disposition']
        record['row_gate_disposition']=result
        cases.append(record);totals[record['ideal_name'],result]+=1
    with (BASE/'outside_row_lifts.jsonl').open('w') as f:
        for item in cache.values():f.write(json.dumps(item,separators=(',',':'))+'\n')
    with (BASE/'row_gate_cases.jsonl').open('w') as f:
        for item in cases:f.write(json.dumps(item,separators=(',',':'))+'\n')
    summary=dict(attribution='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B; SERIES_BOOK_VI_C6',
                 pairs=len(cache),arrow_ideals=len(cases),
                 row_lift_counts=dict(sorted(Counter(len(v['lifts']) for v in cache.values()).items())),
                 cases=[dict(ideal=name,disposition=result,count=n) for (name,result),n in sorted(totals.items())])
    (BASE/'row_gate_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__=='__main__':main()
