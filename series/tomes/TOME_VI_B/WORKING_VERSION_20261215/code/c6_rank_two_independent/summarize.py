#!/usr/bin/env python3
"""Read and validate this independent enumeration; summarize fibre orbits."""
from collections import Counter, defaultdict
from itertools import permutations, product
import hashlib
import json
from pathlib import Path
import check_homology as c


def canonical_fibre_table(profile,table):
    n=len(profile);active=range(17,n)
    fibres={p:tuple(a for a in active if profile[a]==p) for p in set(profile[17:])}
    choices=[[(fibre,permutation) for permutation in permutations(fibre)]
             for fibre in fibres.values()]
    candidates=[]
    for selected in product(*choices):
        mapping=list(range(n))
        for fibre,permutation in selected:
            for a,b in zip(fibre,permutation):mapping[a]=b
        inverse=[mapping.index(a) for a in range(n)]
        candidates.append(tuple(mapping[table[inverse[a]][inverse[b]]]
                                for a in active for b in active))
    return min(candidates)


def main():
    labelled=Counter();orbits=defaultdict(set)
    profile_kinds=Counter();witnesses={};rows={}
    for line,index,profile,table in c.records():
        n=len(profile);q=n-17;active=range(17,n)
        h=c.IMAGES[index-1]['multiplication']
        assert all(profile[table[a][b]]==h[profile[a]][profile[b]]
                   for a,b in product(range(n),repeat=2))
        assert all(table[table[a][b]][cc]==table[a][table[b][cc]]
                   for a,b,cc in product(active,repeat=3))
        labelled[index,n]+=1
        orbits[index,n].add((tuple(profile[20:]),canonical_fibre_table(profile,table)))
        kind=tuple('identity' if p==0 else 'band' if p<=16 else 'other'
                   for p in profile[20:])
        profile_kinds[kind]+=1
        rows[line]=(index,n)
        for a,b in product(active,repeat=2):
            value=table[a][b]
            if value>=20:
                kind='band_profile_product' if 1<=profile[value]<=16 else (
                     'identity_profile_product' if profile[value]==0 else None)
                if kind and kind not in witnesses:
                    assert all(table[table[x][y]][z]==table[x][table[y][z]]
                               for x,y,z in product(range(n),repeat=3))
                    witnesses[kind]={'line':line,'image':index,'order':n,
                        'extra_profiles':profile[20:],'product':[a,b,value],
                        'active_table':[[table[x][y] for y in active] for x in active],
                        'full_associativity_triples_checked':n**3}
    output={
        'labelled_tables':sum(labelled.values()),
        'labelled_by_image_and_order':[[list(k),v] for k,v in sorted(labelled.items())],
        'fibre_orbits_by_image_and_order':[[list(k),len(v)] for k,v in sorted(orbits.items())],
        'profile_kinds':[[list(k),v] for k,v in sorted(profile_kinds.items())],
        'necessary_profile_witnesses':witnesses,
        'lift_tables_sha256':hashlib.sha256((c.HERE/'lift_tables.txt').read_bytes()).hexdigest(),
        'status':'PASS: every emitted table preserves profiles and is associative',
    }
    full=c.HERE/'lift_homology_output.json'
    if full.exists():
        data=json.loads(full.read_text())['results']
        seen=set();homology=Counter()
        for r in data:
            assert r['H3_Q']>0 or r['H5_Q']>0
            for line in r['member_lines']:
                assert line not in seen;seen.add(line)
                index,n=rows[line]
                homology[index,n,r['H3_Q'],r.get('H5_Q')]+=1
        assert seen==set(rows)
        output['homology_by_image_order_betti']=[[list(k),v] for k,v in sorted(homology.items())]
        output['homology_status']='PASS: H3(Q)>0 or H5(Q)>0 on all labelled tables'
    (c.HERE/'independent_summary.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))


if __name__=='__main__':main()
