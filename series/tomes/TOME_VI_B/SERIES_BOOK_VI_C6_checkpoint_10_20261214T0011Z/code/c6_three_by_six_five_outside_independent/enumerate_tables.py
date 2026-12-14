#!/usr/bin/env python3
"""Exhaust all bounded triangular-row quotient tables from row_targets.py."""
from itertools import product,permutations
from collections import Counter
from pathlib import Path
import json
from row_targets import row_assignments,choices

def canonical(table,rows):
    n=len(rows)
    fibers=[tuple(i for i,s in enumerate(rows) if s==r) for r in dict.fromkeys(rows)]
    answer=None
    for blocks in product(*(list(permutations(f)) for f in fibers)):
        p=list(range(n))
        for f,b in zip(fibers,blocks):
            for i,j in zip(f,b):p[i]=j
        inverse=[p.index(i) for i in range(n)]
        key=tuple(p[table[inverse[a]][inverse[b]]] for a in range(n) for b in range(n))
        if answer is None or key<answer:answer=key
    return answer

raw=associative=0;by_size=Counter();records=[];classes={}
for rows in row_assignments():
    cells=choices(rows);n=len(rows)
    varying=[(a,b) for a in range(n) for b in range(n) if len(cells[a][b])>1]
    fixed=[[x[0] for x in row] for row in cells]
    for values in product(*(cells[a][b] for a,b in varying)):
        raw+=1
        table=[row[:] for row in fixed]
        for (a,b),c in zip(varying,values):table[a][b]=c
        if any(table[table[a][b]][c]!=table[a][table[b][c]]
               for a,b,c in product(range(n),repeat=3)):continue
        associative+=1;by_size[n-1]+=1
        key=(rows,canonical(table,rows))
        if key in classes:
            classes[key]['labelled_tables']+=1
            continue
        flat=key[1]
        rec={'index':len(records),'nonzero_elements':n-1,
             'row_words':['0' if not s else ''.join(map(str,s)) for s in rows],
             'table':[list(flat[a*n:(a+1)*n]) for a in range(n)],
             'labelled_tables':1}
        records.append(rec);classes[key]=rec
assert raw==1422
result={'scope':'All zero-reflective, identity-reflective triangular-row quotient tables with at most five nonzero elements, under the necessary separated-column fiber identities',
        'raw_tables':raw,'associative_tables':associative,'row_preserving_isomorphism_classes':len(records),
        'associative_by_nonzero_elements':dict(by_size),
        'classes_by_nonzero_elements':dict(Counter(x['nonzero_elements'] for x in records)),
        'tables':records}
out=Path(__file__).with_name('quotient_tables.json')
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='tables'},indent=2))
