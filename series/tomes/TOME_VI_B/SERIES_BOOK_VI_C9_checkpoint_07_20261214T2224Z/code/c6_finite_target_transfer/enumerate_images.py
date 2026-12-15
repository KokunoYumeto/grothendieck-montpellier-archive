#!/usr/bin/env python3
"""Fresh bounded actor images in the three B581 target hulls.

GPT-6 Astra (OpenAI), ChatGPT Pro mode; 2026-12-13.
Source-exposed reconstruction for B583. The original B583, bounded22,
image24 proofs and their recovered closure/orbit/binary/cup producers were
read after work_notes/b583_statement_derivation.md was written. No saved
closed-subset list, rank output, or cup certificate is an input.

The literal neutral hulls are the current B581 definitions. Closure is
exhausted modulo all preserving row/column permutations and opposites,
retaining every labelled orbit. This is equivalent to exhaustive labelled
closure because relabelling commutes with adjoining and closing. The
rational rank test is exact fmpq arithmetic, with no H2-torsion exclusion.
The two-sided bar formula openly reuses the current C6 generic engine.
All literal parent tables and module identities are verified once; every
closed restricted table inherits them. Binary elimination is new here.
"""
from collections import Counter
from itertools import permutations, product
from pathlib import Path
from time import monotonic
import argparse
import json
import sys

from flint import fmpq_mat

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'c6_three_by_five'))
from bar_tools import Bar, multiply
from classify import augmentation


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length()-1
        mask -= low


def conjugate(f, p):
    inverse = [0]*4
    for i, a in enumerate(p):
        inverse[a] = i
    return tuple(p[f[inverse[i]]] for i in range(4))


def balancing_rows(actor):
    A, B = [augmentation(f) for f in actor]
    rows = []
    for j, i in product(range(3), repeat=2):
        row = [0]*9
        for k in range(3):
            row[3*k+i] += B[k][j]
            row[3*j+k] -= A[k][i]
        if any(row):
            rows.append(row)
    return rows


def prepare(h):
    number = int(h['name'][1:])
    literal = [tuple(map(tuple, a)) for a in h['actors']]
    band = [((i,)*4, (j,)*4) for i in range(4) for j in range(4)]
    actors = band + sorted(a for a in literal if a not in band)
    ix = {a: i for i, a in enumerate(actors)}
    table = [[ix[multiply(a,b)] for b in actors] for a in actors]
    identity = ix[(tuple(range(4)), tuple(range(4)))]
    # This verifies the table and both integer augmentation module laws.
    parent = Bar(actors, table)
    assert parent.one == identity
    form = h['forms'][0]
    raw = [balancing_rows(a) for a in actors]
    assert all(sum(x*y for x,y in zip(row,form)) == 0
               for rows in raw for row in rows)
    def cocycle(a,b):
        j,i = actors[a][1][0],actors[b][0][0]
        return form[3*(j-1)+i-1] if j and i else 0
    forbidden = []
    for a in range(len(actors)):
        powers = []
        x = a
        while x not in powers:
            powers.append(x)
            x = table[x][a]
        group = powers[powers.index(x):]
        e = next(g for g in group if table[g][g] == g)
        generator = table[e][a]
        residue = sum(cocycle(g,generator) for g in group) % len(group)
        if residue:
            forbidden.append(dict(actor=a, group=group, identity=e,
                                  generator=generator, residue=residue))
    bad = {a['actor'] for a in forbidden}
    optional = [a for a in range(16,len(actors)) if a != identity and a not in bad]
    full_symmetries = set()
    for p,q in product(permutations(range(4)), repeat=2):
        for opposite in (False,True):
            transformed = []
            for a,b in actors:
                if opposite:
                    a,b = b,a
                pair = conjugate(a,p),conjugate(b,q)
                if pair not in ix:
                    break
                transformed.append(ix[pair])
            else:
                full_symmetries.add(tuple(transformed))
    symmetry_list = sorted(full_symmetries)
    assert all({g[a] for a in bad} == bad for g in symmetry_list)
    optional_index = {a:i for i,a in enumerate(optional)}
    symmetries = [tuple(optional_index[g[a]] for a in optional) for g in symmetry_list]
    products = []
    for a in optional:
        row = []
        for b in optional:
            c = table[a][b]
            row.append(-1 if c in bad else 1 << optional_index[c]
                       if c in optional_index else 0)
        products.append(row)
    return dict(number=number, actors=actors, table=table, identity=identity,
                form=form, forbidden=forbidden, optional=optional,
                symmetries=symmetries, full_symmetries=symmetry_list,
                products=products, relation_rows=raw, parent=parent)


def closure(mask, added, products, bound):
    mask |= 1 << added
    if mask.bit_count() > bound:
        return None
    elements = list(bits(mask))
    # Reconsider all pairs after each enlargement. At most six actors occur.
    at = 0
    while at < len(elements):
        a = elements[at]
        for b in elements:
            for outcome in (products[a][b],products[b][a]):
                if outcome < 0:
                    return None
                if outcome and not mask & outcome:
                    if len(elements) == bound:
                        return None
                    mask |= outcome
                    elements.append(outcome.bit_length()-1)
        at += 1
    return mask


def orbit_of(mask, symmetries):
    positions = list(bits(mask))
    return {sum(1 << g[a] for a in positions) for g in symmetries}


def enumerate_closed(h, bound):
    start = monotonic()
    optional, products = h['optional'],h['products']
    queue = [0]
    sizes = [1]
    seen = {0}
    trials = 0
    at = 0
    while at < len(queue):
        mask = queue[at]
        if mask.bit_count() < bound:
            for a in range(len(optional)):
                if mask >> a & 1:
                    continue
                trials += 1
                new = closure(mask,a,products,bound)
                if new is None or new in seen:
                    continue
                orbit = orbit_of(new,h['symmetries'])
                assert not orbit & seen
                seen.update(orbit)
                # The lexicographically least optional-actor tuple is the name.
                representative = min(orbit,key=lambda m: tuple(bits(m)))
                queue.append(representative)
                sizes.append(len(orbit))
        at += 1
        if at % 2000 == 0:
            print('hull',h['number'],'processed',at,'closed orbits',len(queue),
                  'labelled',len(seen),'seconds',round(monotonic()-start,2),flush=True)
    assert sum(sizes) == len(seen)
    closed_counts = Counter()
    rank_one_counts = Counter()
    candidates = []
    for mask,size in zip(queue,sizes):
        extra = [optional[a] for a in bits(mask)]
        order = 17 + len(extra)
        closed_counts[order] += size
        raw = [row for a in extra for row in h['relation_rows'][a]]
        rank = fmpq_mat(raw).rank() if raw else 0
        if rank == 8:
            rank_one_counts[order] += size
            candidates.append(dict(optional_actors=extra,orbit_size=size,order=order))
    candidates.sort(key=lambda c: c['optional_actors'])
    for index,c in enumerate(candidates):
        c['case'] = index
    summary = dict(hull=h['number'],full_order=len(h['actors']),
                   forbidden_actors=len(h['forbidden']),
                   allowed_actors=len(h['actors'])-len(h['forbidden']),
                   optional_actors=len(optional),symmetry_count=len(h['symmetries']),
                   bound=bound,queue_exhausted=(at == len(queue)),
                   closed_orbits=len(queue),labelled_closed_sets=len(seen),
                   closed_labelled_by_order=dict(sorted(closed_counts.items())),
                   rank_one_labelled_by_order=dict(sorted(rank_one_counts.items())),
                   rank_one_orbits_by_order=dict(sorted(Counter(c['order'] for c in candidates).items())),
                   trials=trials,seconds=round(monotonic()-start,3))
    print('ENUMERATION',json.dumps(summary),flush=True)
    return summary,candidates


class RestrictedBar(Bar):
    """Restrict an already verified parent table without repeating its laws."""
    def __init__(self,h,extra):
        names=list(range(16))+[h['identity']]+extra
        index={a:i for i,a in enumerate(names)}
        self.actors=[h['actors'][a] for a in names]
        self.table=[[index[h['table'][a][b]] for b in names] for a in names]
        self.one=16
        self.vdim=self.wdim=3
        self.dimension=9
        self.band=16
        self.letters=list(range(17,len(names)))
        self.q=len(extra)
        letter_index={a:i for i,a in enumerate(self.letters)}
        self.products=[[letter_index.get(self.table[a][b],-1)
                        for b in self.letters] for a in self.letters]
        self.v=[augmentation(self.actors[a][0]) for a in self.letters]
        self.w=[augmentation(self.actors[a][1]) for a in self.letters]


def binary_rank(columns,upper_bound=None):
    pivots={}
    processed=0
    for col in columns:
        processed+=1
        bits_value=sum(1 << i for i,x in col.items() if x % 2)
        while bits_value:
            pivot=bits_value.bit_length()-1
            if pivot not in pivots:
                pivots[pivot]=bits_value
                break
            bits_value ^= pivots[pivot]
        if upper_bound is not None and len(pivots) == upper_bound:
            break
    return len(pivots),processed


def binary_homology(bar):
    r1,n1=binary_rank(bar.columns(1))
    r2,n2=binary_rank(bar.columns(2),9*bar.q-r1)
    r3,n3=binary_rank(bar.columns(3),9*bar.q**2-r2)
    betti=[9-r1,9*bar.q-r1-r2,9*bar.q**2-r2-r3]
    assert all(x>=0 for x in betti)
    return dict(bar_ranks_F2=[r1,r2,r3],H2_H4_F2=betti,
                columns_examined=[n1,n2,n3])


def scan_homology(h,candidates):
    start=monotonic()
    for index,c in enumerate(candidates):
        bar=RestrictedBar(h,c['optional_actors'])
        c.update(binary_homology(bar))
        if index % 500 == 0 or index+1 == len(candidates):
            print('hull',h['number'],'bar',index+1,'/',len(candidates),
                  'seconds',round(monotonic()-start,2),flush=True)
    return dict(binary_seconds=round(monotonic()-start,3),
                positive_H4_by_order=dict(sorted(Counter(c['order'] for c in candidates if c['H2_H4_F2'][2]).items())),
                positive_H4_zero_H3_by_order=dict(sorted(Counter(c['order'] for c in candidates if c['H2_H4_F2'][2] and not c['H2_H4_F2'][1]).items())))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--hull',type=int,choices=[216,217,221])
    parser.add_argument('--enumeration-only',action='store_true')
    parser.add_argument('--resume',action='store_true')
    args=parser.parse_args()
    source=HERE.parent/'c6_four_by_four_cp2/three_target_hulls_definitions.json'
    hulls=json.loads(source.read_text())['hulls']
    for neutral in hulls:
        if args.hull and int(neutral['name'][1:]) != args.hull:
            continue
        h=prepare(neutral)
        filename=HERE/f'hull_{h["number"]}_images.json'
        if args.resume and filename.exists():
            result=json.loads(filename.read_text())
            summary,candidates=result['summary'],result['representatives']
        else:
            summary,candidates=enumerate_closed(h,6)
            result=dict(scope='Every allowed closed actor image of order at most23 and rational H2 dimension1 in this literal hull',
                        source_exposure='Old expected counts and algorithms known; no old closed-subset list or rank/cup certificate is an input',
                        summary=summary,balanced_form=h['form'],
                        actors_band_first=h['actors'],table_band_first=h['table'],
                        identity=h['identity'],forbidden_characters=h['forbidden'],
                        allowed_optional_indices=h['optional'],
                        full_symmetries=h['full_symmetries'],representatives=candidates)
            filename.write_text(json.dumps(result,indent=2)+'\n')
        if not args.enumeration_only:
            summary.update(scan_homology(h,candidates))
            result['complete_binary_scan']=True
            filename.write_text(json.dumps(result,indent=2)+'\n')
        print('COMPLETE',json.dumps(summary),flush=True)


if __name__ == '__main__':
    main()
