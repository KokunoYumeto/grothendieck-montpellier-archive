#!/usr/bin/env python3
"""Complete fresh classification of commuting unital images in T_3.

All functions are literal triples. Submonoids are enumerated by adjoining
each missing function and taking exact multiplication closure. Every
commuting ordered pair receives a directly checked structural witness.
No source census, target program, or old output is imported.
"""
from collections import Counter, deque
from itertools import product, permutations
from pathlib import Path
import csv, gzip, json, time

OUT = Path(__file__).resolve().parent
T = list(product(range(3), repeat=3))
INDEX = {f:i for i,f in enumerate(T)}
COMPOSE = [[INDEX[tuple(f[g[x]] for x in range(3))] for g in T] for f in T]
ID = INDEX[(0,1,2)]
IDMASK = 1 << ID
ALL = (1 << len(T))-1
PERMS = [INDEX[p] for p in permutations(range(3))]
PERMMASK = sum(1<<p for p in PERMS)
IDEMPOTENTS = sum(1<<i for i in range(27) if i!=ID and COMPOSE[i][i]==i)
CENT = [sum(1<<j for j in range(27) if COMPOSE[i][j]==COMPOSE[j][i]) for i in range(27)]

def members(mask):
    while mask:
        b=mask & -mask
        yield b.bit_length()-1
        mask-=b

def closure(mask, new):
    """Given a closed mask, adjoin new and close by a work queue."""
    if mask & (1<<new):
        return mask
    old=list(members(mask)); pending=deque([new]); mask|=1<<new
    while pending:
        a=pending.popleft()
        # Products with earlier processed elements and with a itself suffice.
        # Pairs of two pending elements are handled when the later is processed.
        for b in old+[a]:
            for c in (COMPOSE[a][b],COMPOSE[b][a]):
                if not mask & (1<<c):
                    mask|=1<<c; pending.append(c)
        old.append(a)
    return mask

def conjugate(mask, p):
    inverse = next(q for q in PERMS if COMPOSE[p][q]==ID and COMPOSE[q][p]==ID)
    return sum(1 << COMPOSE[COMPOSE[p][x]][inverse] for x in members(mask))

def main():
    started=time.monotonic()
    known={IDMASK}; todo=deque([IDMASK]); transitions=0
    while todo:
        mask=todo.popleft()
        for t in members(ALL ^ mask):
            child=closure(mask,t); transitions+=1
            if child not in known:
                known.add(child); todo.append(child)
    monoids=sorted(known)
    # Literal postcondition: every generated object is a unital submonoid.
    for mask in monoids:
        assert mask & IDMASK
        assert all(mask & (1<<COMPOSE[a][b]) for a in members(mask) for b in members(mask))
    A0=sum(1<<INDEX[t] for t in [(0,1,2),(0,1,0),(0,1,1)])
    B0=sum(1<<INDEX[t] for t in [(0,1,2),(0,0,0),(1,1,1)])
    residual={}
    for p in PERMS:
        a,b=conjugate(A0,p),conjugate(B0,p)
        residual.setdefault((a,b),(p,0))
        residual.setdefault((b,a),(p,1))
    stats={}
    for mask in monoids:
        central=ALL; fixed=7
        for a in members(mask):
            central &= CENT[a]
            fixed &= sum(1<<i for i in range(3) if T[a][i]==i)
        stats[mask]=(central,fixed)
    counts=Counter(); failures=[]; total=0
    with gzip.open(OUT/'commuting_pair_witnesses.tsv.gz','wt',compresslevel=6,newline='') as fh:
        writer=csv.writer(fh,delimiter='\t',lineterminator='\n')
        writer.writerow(['left_mask_hex','right_mask_hex','case','witness'])
        for a in monoids:
            ca,fa=stats[a]
            for b in monoids:
                if b & ~ca:
                    continue
                total+=1; cb,fb=stats[b]
                # Verify all commuting equations independently of the mask test.
                assert all(COMPOSE[x][y]==COMPOSE[y][x] for x in members(a) for y in members(b))
                fixed=fa & fb
                if fixed:
                    case='common_fixed_state'; w=(fixed & -fixed).bit_length()-1
                    assert all(T[x][w]==w for x in members(a|b))
                elif not (a|b) & ~PERMMASK:
                    case='both_permutation'; w=''
                    assert all(len(set(T[x]))==3 for x in members(a|b))
                elif a==IDMASK or b==IDMASK:
                    case='trivial_side'; w='left' if a==IDMASK else 'right'
                elif (ca & cb & IDEMPOTENTS):
                    z=ca & cb & IDEMPOTENTS; w=(z & -z).bit_length()-1
                    case='common_proper_idempotent'
                    assert COMPOSE[w][w]==w and w!=ID and len(set(T[w]))<3
                    assert all(COMPOSE[w][x]==COMPOSE[x][w] for x in members(a|b))
                elif (a,b) in residual:
                    case='residual'; p,swap=residual[a,b]; w=f'{p},{swap}'
                    aa,bb=conjugate(A0,p),conjugate(B0,p)
                    assert (a,b)==((bb,aa) if swap else (aa,bb))
                else:
                    case='FAILURE'; w=''; failures.append([a,b])
                counts[case]+=1
                writer.writerow([f'{a:x}',f'{b:x}',case,w])
    (OUT/'all_unital_submonoids.json').write_text(json.dumps({
        'functions':T,'identity_index':ID,'composition':COMPOSE,
        'submonoid_masks_hex':[f'{m:x}' for m in monoids]},separators=(',',':'))+'\n')
    result={'complete':not failures,'transformation_count':len(T),
        'unital_submonoid_count':len(monoids),'adjoin_closure_transitions':transitions,
        'commuting_ordered_pairs':total,'disjoint_case_counts':dict(counts),
        'failures':failures,'residual_ordered_pairs':[
            {'left':[T[x] for x in members(a)],'right':[T[x] for x in members(b)]}
            for a,b in sorted(residual)],'seconds':time.monotonic()-started}
    (OUT/'classification_summary.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
    assert not failures, failures

if __name__=='__main__':
    main()
