#!/usr/bin/env python3
"""Definition-only check of the seven allowed nonconstant row actors.

This is not the historical 104+20 row-record census.  It checks at most
63 subsets of six optional maps, using only three-point transformations
derived in the independent B616 proof.  The proof of completeness and
the column trace exclusions are mathematical, outside this program.
"""
from itertools import combinations
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
NAMES = ["1", "p0", "p1", "q0", "q1", "n", "m"]
MAPS = [(0,1,2), (0,0,2), (1,1,2), (0,1,0), (0,1,1),
        (0,0,1), (1,1,0)]
LOOKUP = {x:i for i,x in enumerate(MAPS)}
TABLE = []
for s in MAPS:
    row=[]
    for t in MAPS:
        u=tuple(s[t[i]] for i in range(3))
        row.append(-1 if len(set(u))==1 else LOOKUP[u])
    TABLE.append(row)

def vector(i):
    a=[0]*7
    if i>=0:a[i]=1
    return tuple(a)

def add(*vv):
    return tuple(map(sum,zip(*vv)))

def neg(v):
    return tuple(-x for x in v)

def mul(v,w):
    z=[0]*7
    for i,x in enumerate(v):
        if x:
            for j,y in enumerate(w):
                if y and TABLE[i][j]>=0:z[TABLE[i][j]]+=x*y
    return tuple(z)

ZERO=(0,)*7
ONE=vector(0)

def rank(vectors):
    # Integral vectors here have tiny coefficients; rational elimination
    # is used solely to verify the displayed change of basis.
    from fractions import Fraction
    rows=[list(map(Fraction,v)) for v in vectors]
    r=0
    for j in range(7):
        p=next((i for i in range(r,len(rows)) if rows[i][j]),None)
        if p is None:continue
        rows[r],rows[p]=rows[p],rows[r]
        c=rows[r][j];rows[r]=[x/c for x in rows[r]]
        for i in range(r+1,len(rows)):
            c=rows[i][j]
            if c:rows[i]=[x-c*y for x,y in zip(rows[i],rows[r])]
        r+=1
    return r

def peirce_basis(selected):
    pp=[i for i in (1,2) if i in selected]
    qq=[i for i in (3,4) if i in selected]
    nn=[i for i in (5,6) if i in selected]
    assert pp or qq
    radical=[vector(i) for i in nn]
    if not qq:
        e=vector(pp[0]);f=add(ONE,neg(e))
        ids=[e,f]
        radical += [add(vector(i),neg(e)) for i in pp[1:]]
        case="p_only"
    elif not pp:
        f=vector(qq[0]);e=add(ONE,neg(f))
        ids=[e,f]
        radical += [add(vector(i),neg(f)) for i in qq[1:]]
        case="q_only"
    elif len(pp)==len(qq)==1:
        e=vector(pp[0]);q=vector(qq[0]);h=mul(q,e)
        f=add(q,neg(h));g=add(ONE,neg(e),neg(f))
        ids=[e,f,g]
        case="one_p_one_q"
    elif len(pp)==2 and len(qq)==1:
        q=vector(qq[0])
        pzero=next(i for i in pp if mul(q,vector(i))==ZERO)
        pother=next(i for i in pp if i!=pzero)
        e=vector(pzero);f=q;h=mul(f,vector(pother))
        g=add(ONE,neg(e),neg(f))
        radical += [add(vector(pother),neg(e),neg(h))]
        ids=[e,f,g]
        case="two_p_one_q"
    elif len(pp)==1 and len(qq)==2:
        e=vector(pp[0])
        qzero=next(i for i in qq if mul(vector(i),e)==ZERO)
        qother=next(i for i in qq if i!=qzero)
        f=vector(qzero);h=mul(vector(qother),e)
        g=add(ONE,neg(e),neg(f))
        radical += [add(vector(qother),neg(f),neg(h))]
        ids=[e,f,g]
        case="one_p_two_q"
    else:
        raise AssertionError("Both pairs force all seven nonzero actors")
    assert add(*ids)==ONE
    for i,x in enumerate(ids):
        for j,y in enumerate(ids):
            assert mul(x,y)==(x if i==j else ZERO)
    assert len(ids)+len(radical)==len(selected)
    assert rank(ids+radical)==len(selected)
    assert all(not v[i] for v in ids+radical for i in range(7) if i not in selected)
    blocks=[]
    for u in radical:
        support=[]
        for i,e in enumerate(ids):
            for j,f in enumerate(ids):
                value=mul(mul(e,u),f)
                assert value in (ZERO,u)
                if value==u:support.append([i,j])
        assert len(support)==1 and support[0][0]!=support[0][1]
        blocks.append(support[0])
    assert all(mul(u,v)==ZERO for u in radical for v in radical)
    # No composable pair of nonzero radical Peirce blocks.
    assert all(j!=k for i,j in blocks for k,l in blocks)
    return {"case":case,"idempotents":ids,"radical_basis":radical,
            "radical_blocks":blocks}

def main():
    # Verify the compact product formulas used in the proof.
    for p in (1,2):
        for q in (1,2):assert TABLE[p][q]==p
    for p in (3,4):
        for q in (3,4):assert TABLE[p][q]==q
    assert [[TABLE[q][p] for p in (1,2)] for q in (3,4)]==[[-1,6],[5,-1]]
    for p in (1,2):
        for q in (3,4):assert TABLE[p][q]==-1
    for h in (5,6):
        for p in (1,2):assert TABLE[p][h]==-1 and TABLE[h][p]==h
        for q in (3,4):assert TABLE[q][h]==h and TABLE[h][q]==-1
        for k in (5,6):assert TABLE[h][k]==-1
    tested=0;closed=0;records=[];no_idempotent=[]
    for k in range(6):
        for optional in combinations(range(1,7),k):
            tested+=1
            selected=(0,)+optional
            if any(TABLE[i][j]>=0 and TABLE[i][j] not in selected
                   for i in selected for j in selected):
                continue
            closed+=1
            if not any(i in selected for i in (1,2,3,4)):
                no_idempotent.append([NAMES[i] for i in selected])
                continue
            rec={"actors":[NAMES[i] for i in selected],**peirce_basis(selected)}
            records.append(rec)
    assert tested==63
    out={"scope":"New seven-actor structural check only; no claim about the historical104+20 record counts",
         "actors":dict(zip(NAMES,MAPS)),
         "multiplication_table_zero_is_minus_one":TABLE,
         "raw_subsets_tested":tested,"closed_subsets":closed,
         "hereditary_Peirce_decompositions":len(records),
         "remaining_subsets_with_row_span_dimension_at_most_two":no_idempotent,
         "records":records}
    (HERE/"seven_actor_check.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps({k:v for k,v in out.items() if k not in
                     ("records","multiplication_table_zero_is_minus_one")},indent=2))

if __name__=="__main__":main()
