#!/usr/bin/env python3
"""Independent definitions for the B629 triangular-row reduction.

The input consists only of transformations of {0,1,2} preserving
Q([1]-[0]); no B629 source data are imported.
"""
from itertools import product,combinations_with_replacement
from fractions import Fraction as Q
from math import prod
from collections import Counter

ZERO=()
IDENTITY=(0,1,2)
WORDS=[s for s in product(range(3),repeat=3)
       if (s[0]==s[1] or {s[0],s[1]}=={0,1}) and len(set(s))>1]
assert len(WORDS)==12 and IDENTITY in WORDS
OTHER=[s for s in WORDS if s!=IDENTITY]

def aug(s):
    if not s:return ((0,0),(0,0))
    return tuple(tuple(int(s[j]==i)-int(s[0]==i) for j in (1,2)) for i in (1,2))
def flatten(a):return sum((tuple(r) for r in a),())
def compose(s,t):
    if not s or not t:return ZERO
    z=tuple(s[t[i]] for i in range(3))
    return z if len(set(z))>1 else ZERO
def rank(rows):
    a=[[Q(x) for x in r] for r in rows];k=0
    for j in range(len(a[0]) if a else 0):
        p=next((i for i in range(k,len(a)) if a[i][j]),None)
        if p is None:continue
        a[k],a[p]=a[p],a[k];v=a[k][j];a[k]=[x/v for x in a[k]]
        for i in range(k+1,len(a)):
            if a[i][j]:
                v=a[i][j];a[i]=[x-v*y for x,y in zip(a[i],a[k])]
        k+=1
    return k
def kind(s):
    if s==IDENTITY:return 'identity'
    if compose(s,s)==ZERO:return 'nilpotent'
    if compose(s,s)==s:return 'idempotent'
    if compose(s,s)==IDENTITY:return 'involution'
    assert compose(compose(s,s),s)==s
    return 'negative_projection'

def row_assignments():
    """All possible sorted nonidentity fibers, with <=5 nonzero elements.

    Zero and identity have singleton fibers. Equal idempotent-row actors
    form a right-zero band. Negative-projection and involution fibers
    are singleton at this bound, by the elementary finite-affine argument.
    """
    for k in range(1,5):
        for words in combinations_with_replacement(OTHER,k):
            counts=Counter(words)
            if any(n>1 and kind(s) in ('involution','negative_projection') for s,n in counts.items()):continue
            if rank([flatten(aug(s)) for s in (IDENTITY,)+words])!=3:continue
            images={ZERO,IDENTITY,*words}
            if any(compose(s,t) not in images for s,t in product(images,repeat=2)):continue
            yield (ZERO,IDENTITY)+words

def choices(rows):
    n=len(rows)
    fiber={s:tuple(i for i,t in enumerate(rows) if t==s) for s in set(rows)}
    table=[[None]*n for _ in range(n)]
    for a,b in product(range(n),repeat=2):
        if not a or not b:table[a][b]=(0,)
        elif a==1:table[a][b]=(b,)
        elif b==1:table[a][b]=(a,)
        elif rows[a]==rows[b] and kind(rows[a])=='idempotent':
            table[a][b]=(b,)
        else:table[a][b]=fiber[compose(rows[a],rows[b])]
    return table

def bound():
    rows=list(row_assignments());records=[]
    for r in rows:
        c=choices(r);size=prod(len(x) for row in c for x in row)
        records.append({'rows':['0' if not s else ''.join(map(str,s)) for s in r],
                        'nonzero_elements':len(r)-1,'raw_tables':size,
                        'variable_cells':sum(len(x)>1 for row in c for x in row)})
    return {'row_multisets':len(rows),'total_raw_tables':sum(x['raw_tables'] for x in records),
            'largest_raw_table_family':max(x['raw_tables'] for x in records),
            'by_nonzero_elements':dict(Counter(x['nonzero_elements'] for x in records)),
            'families':records}

if __name__=='__main__':
    import json
    from pathlib import Path
    result=bound()
    Path(__file__).with_name('enumeration_bound.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='families'},indent=2))
