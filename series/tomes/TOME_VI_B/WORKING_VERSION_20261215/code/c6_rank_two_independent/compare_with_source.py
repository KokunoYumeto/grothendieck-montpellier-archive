#!/usr/bin/env python3
"""Post-completion source-exposed comparison; no homology is recomputed."""
from collections import Counter, defaultdict
from itertools import permutations, product
import json
from pathlib import Path
import re
import check_homology as c


def fibre_orbit(extras,flat):
    n=20+len(extras);q=n-17
    profile=list(range(20))+list(extras)
    active=range(17,n)
    fibres={p:tuple(a for a in active if profile[a]==p)
            for p in set(profile[17:])}
    choices=[[(fibre,p) for p in permutations(fibre)] for fibre in fibres.values()]
    result=set()
    for selected in product(*choices):
        mapping=list(range(n))
        for fibre,permutation in selected:
            for a,b in zip(fibre,permutation):mapping[a]=b
        inverse=[mapping.index(a) for a in range(n)]
        result.add(tuple(mapping[flat[(inverse[a]-17)*q+inverse[b]-17]]
                         for a in active for b in active))
    return result


def main():
    other=c.HERE.parent/'c6_rank_two'
    ranks=json.loads((c.HERE/'lift_homology_output.json').read_text())['results']
    by_line={line:(r['H3_Q'],r.get('H5_Q'))
             for r in ranks for line in r['member_lines']}
    independent={}
    labelled_counts=Counter()
    for line,index,profile,table in c.records():
        flat=tuple(table[a][b] for a in range(17,len(profile))
                   for b in range(17,len(profile)))
        key=(index-1,tuple(profile[20:]),flat)
        assert key not in independent
        independent[key]=by_line[line]
        labelled_counts[index-1,len(profile)]+=1
    lifts=[json.loads(line) for line in (other/'rank_two_lifts.jsonl').open()]
    source=json.loads((other/'rank_two_lift_tor_exact.json').read_text())
    assert source['complete'] and len(lifts)==source['source_count']
    assert len(lifts)==len(source['source_to_algebra'])
    expanded={};class_keys=set();source_counts=Counter();classes=Counter()
    for position,item in enumerate(lifts):
        index=item['image'];extras=tuple(item['extras'])
        flat=tuple(item['outside_products'])
        key=index,extras,flat
        assert key not in class_keys;class_keys.add(key)
        orbit=fibre_orbit(extras,flat)
        assert flat==min(orbit)
        result=source['algebras'][source['source_to_algebra'][position]]['Tor_dimensions']
        pair=(result['1'],result.get('3'))
        for table in orbit:
            expanded_key=index,extras,table
            assert expanded_key not in expanded
            expanded[expanded_key]=pair
        n=20+len(extras)
        classes[index,n]+=1
        source_counts[n,'H3' if pair[0] else 'H5']+=1
    assert set(expanded)==set(independent)
    mismatches=[key for key in independent if independent[key]!=expanded[key]]
    assert not mismatches
    for line in (other/'rank_two_lifts_counts.txt').open():
        index,n,class_count,labelled_count,nodes=map(int,line.split())
        assert classes[index,n]==class_count
        assert labelled_counts[index,n]==labelled_count
    assert {f'{n}_{kind}':value for (n,kind),value in source_counts.items()}==source['counts']

    chapter=(c.HERE.parent.parent/'chapters'/'finmon_rank_two_inflations.tex').read_text()
    printed={}
    for match in re.finditer(r'H_([1-8])&([0-3]{4})&([0-3]{4})&([0-3]{4})&([0-3]{4})&([0-3]{4})&([0-3]{4})',chapter):
        index=int(match.group(1))-1
        pairs=[(tuple(map(int,match.group(j))),tuple(map(int,match.group(j+1))))
               for j in (2,4,6)]
        actors=[(tuple(a),tuple(b)) for a,b in c.IMAGES[index]['actors']]
        assert set(pairs)==set(actors[17:20])
        ordered=[actors.index(p) for p in pairs]
        x,y,z=ordered
        assert c.IMAGES[index]['multiplication'][x][y]==z
        printed[index+1]=ordered
    assert len(printed)==8
    output={
        'comparison_type':'The independent proof author now performs source-exposed comparison; no third checker.',
        'independent_labelled_tables':len(independent),
        'source_fibre_classes':len(class_keys),
        'source_expanded_labelled_tables':len(expanded),
        'labelled_table_sets_identical':True,
        'rational_H3_H5_mismatches':len(mismatches),
        'source_normalized_algebra_count':source['distinct_normalized_algebras'],
        'independent_literal_algebra_module_count':len(ranks),
        'printed_x_y_z_in_neutral_element_numbers':printed,
        'homology_recomputed':False,
        'status':'PASS: exact table-set and rational homology agreement',
    }
    (c.HERE/'source_comparison_output.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))


if __name__=='__main__':main()
