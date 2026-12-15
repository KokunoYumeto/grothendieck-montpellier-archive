#!/usr/bin/env python3
"""Exact complete relation-space classification for shape 3 by 5.

Source-exposed reconstruction of the original FINMON orbit ordering.
The actor-conjugation implementation reuses the mathematical design of
the C6 three-by-four classification by the attachment_state worker;
this program was written after the old three-by-five proof was read.
All joins are exact rational joins. No old certificate is input.
"""
from collections import Counter
from itertools import permutations, product
from math import gcd, lcm
from pathlib import Path
from time import monotonic
import json

from flint import fmpz_mat
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

HERE = Path(__file__).resolve().parent
R, S, D = 3, 5, 8
ROWS = tuple(product(range(R), repeat=R))
COLS = tuple(product(range(S), repeat=S))
ROW_INDEX = {x:i for i,x in enumerate(ROWS)}
COL_INDEX = {x:i for i,x in enumerate(COLS)}


def canonical(rows):
    if not rows:
        return ()
    a, denominator, rank = fmpz_mat(rows).rref()
    result = []
    for i in range(rank):
        row = tuple(int(a[i,j]) for j in range(D))
        divisor = gcd(*row)
        if next(x for x in row if x) < 0:
            divisor = -divisor
        result.append(tuple(x//divisor for x in row))
    return tuple(result)


def augmentation(f):
    return tuple(tuple(int(f[j]==i)-int(f[0]==i)
                       for j in range(1,len(f))) for i in range(1,len(f)))


def raw_relation(a,b):
    return tuple(tuple(int(v==i)*b[u][j]-int(u==j)*a[v][i]
                       for u,v in product(range(S-1),range(R-1)))
                 for j,i in product(range(S-1),range(R-1)))


def null_basis(space):
    pivots = [next(j for j,x in enumerate(row) if x) for row in space]
    result = []
    for free in range(D):
        if free in pivots:
            continue
        denominator = lcm(*(row[p] for row,p in zip(space,pivots))) if space else 1
        vector = [0]*D
        vector[free] = denominator
        for row,p in zip(space,pivots):
            vector[p] = -row[free]*(denominator//row[p])
        divisor = gcd(*vector)
        result.append(tuple(x//divisor for x in vector))
    return tuple(result)


def saturated_basis(space):
    basis = null_basis(space)
    if len(basis) != 2:
        return basis
    pivots = [next(j for j,x in enumerate(row) if x) for row in space]
    free = [j for j in range(D) if j not in pivots]
    rational = [[sp.Rational(x, v[j]) for x in v] for v,j in zip(basis,free)]
    denominator = lcm(*(x.q for v in rational for x in v))
    residues = [(a,b) for a,b in product(range(denominator),repeat=2)
                if all((a*x+b*y).q==1 for x,y in zip(*rational))]
    parameters = hermite_normal_form(sp.Matrix(residues+[(denominator,0),(0,denominator)]).T)
    answer = []
    for j in range(2):
        vector = [parameters[0,j]*x+parameters[1,j]*y for x,y in zip(*rational)]
        assert all(x.q==1 for x in vector)
        answer.append(tuple(map(int,vector)))
    # A full-rank integer row lattice is saturated iff its maximal minors
    # have gcd one. This also checks the preceding parameter construction.
    from itertools import combinations
    assert gcd(*(answer[0][i]*answer[1][j]-answer[0][j]*answer[1][i]
                 for i,j in combinations(range(D),2))) == 1
    return tuple(answer)


def annihilates(rows, forms):
    return all(all(sum(x*y for x,y in zip(row,form))==0
                   for form in forms) for row in rows)


def conjugations(transforms, index):
    answer = []
    for p in permutations(range(len(transforms[0]))):
        inverse = tuple(p.index(i) for i in range(len(p)))
        answer.append(tuple(index[tuple(p[f[inverse[i]]] for i in range(len(p)))]
                            for f in transforms))
    return answer


def rank_one(v):
    return all(v[2*i]*v[2*j+1]==v[2*i+1]*v[2*j]
               for i,j in product(range(4),repeat=2))


def main():
    start = monotonic()
    ar, ac = [augmentation(x) for x in ROWS], [augmentation(x) for x in COLS]
    actors_by_relation = {}
    actor_relations = []
    intern = {}
    for i,a in enumerate(ar):
        for j,b in enumerate(ac):
            relation = canonical(raw_relation(a,b))
            relation = intern.setdefault(relation, relation)
            actor_relations.append(relation)
            if len(relation)<D:
                actors_by_relation.setdefault(relation, []).append((i,j))
        if i%9==8:
            print('row maps',i+1,'proper individual spaces',len(actors_by_relation),
                  'seconds',round(monotonic()-start,2),flush=True)
    individuals = sorted(actors_by_relation, key=lambda x:(len(x),x))
    nonzero = [x for x in individuals if x]
    row_conj = conjugations(ROWS,ROW_INDEX)
    col_conj = conjugations(COLS,COL_INDEX)
    seen = {()}
    queue = [()]
    generators = [()]
    sizes = [1]
    at = 0
    joins = 0
    while at<len(queue):
        space = queue[at]
        witnesses = generators[at]
        forms = null_basis(space)
        at += 1
        for other in nonzero:
            joins += 1
            if len(other)<len(space) and annihilates(other,forms):
                continue
            joined = canonical(space+other)
            if len(joined)==D or joined in seen:
                continue
            new_witnesses = witnesses+(actors_by_relation[other][0],)
            orbit = set()
            for rp in row_conj:
                for cp in col_conj:
                    transformed = [actor_relations[rp[i]*len(COLS)+cp[j]]
                                   for i,j in new_witnesses]
                    orbit.add(canonical(tuple(row for rel in transformed for row in rel)))
            assert joined in orbit and not(orbit&seen)
            seen.update(orbit)
            queue.append(joined)
            generators.append(new_witnesses)
            sizes.append(len(orbit))
        if at%10==0 or at==len(queue):
            print('processed',at,'of',len(queue),'spaces',len(seen),
                  'seconds',round(monotonic()-start,2),flush=True)

    records = []
    split = Counter()
    for number,space in enumerate(queue):
        forms = saturated_basis(space)
        pairs = sorted(pair for relation, pairs in actors_by_relation.items()
                       if annihilates(relation,forms) for pair in pairs)
        assert canonical(tuple(row for i,j in pairs
                               for row in actor_relations[i*len(COLS)+j]))==space
        actors = [(ROWS[i],COLS[j]) for i,j in pairs]
        item = {'orbit':number, 'relation_space':space, 'balanced_forms':forms,
                'dimension':D-len(space), 'orbit_size':sizes[number],
                'generating_actor_indices':generators[number],
                'actors_lexicographic':actors, 'order':len(actors)}
        if len(forms) in (1,2):
            all_rank_one = all(rank_one(v) for v in forms) and all(
                rank_one(tuple(x+y for x,y in zip(v,w))) for v,w in product(forms,repeat=2))
            values = [tuple(0 for _ in range(2*len(forms)))] + [
                tuple(x for form in forms for x in form[2*j:2*j+2]) for j in range(4)]
            classes = [[j for j,v in enumerate(values) if v==value]
                       for value in dict.fromkeys(values)]
            category = 'all rank one' if all_rank_one else (
                'common repeated columns' if len(classes)<5 else 'new hull')
            item.update({'all_rank_one':all_rank_one, 'column_classes':classes,
                         'reduction':category})
            split[len(forms),category] += 1
        records.append(item)
    result = {'scope':'Complete exact rational relation-space lattice for shape3x5',
              'ambient_actors':len(actor_relations), 'proper_individual_counts':dict(Counter(map(len,individuals))),
              'proper_sum_spaces':len(seen), 'orbit_count':len(queue),
              'nonzero_individual_joins_considered':joins,
              'all_individual_joins_including_zero':len(queue)*len(individuals),
              'classification_split':[{'dimension':d,'category':c,'count':n} for (d,c),n in sorted(split.items())],
              'hulls':records, 'complete':at==len(queue),
              'seconds':round(monotonic()-start,3)}
    (HERE/'classification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='hulls'},indent=2),flush=True)


if __name__=='__main__':
    main()
