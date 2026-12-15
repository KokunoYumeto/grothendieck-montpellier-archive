#!/usr/bin/env python3
"""Finite-field H4 branches for the four-by-four product obstruction.

Source-exposed new calculations. The source's expected counts were known;
no old rank certificate is input. The exact sparse bar engine is openly
reused from the completed C6 three-by-five work, with augmentation
dimensions inferred from the literal actors. This program does not prove
the full relation-space classification or the cup-product exceptions.
"""
from collections import Counter,defaultdict
from itertools import combinations,product
from math import gcd
from pathlib import Path
from time import monotonic
import argparse,json,sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'c6_three_by_five'))
from bar_tools import Bar,multiply
from recover_rank_two_hulls import augmentation


def monoid(raw):
    lex=sorted(tuple(map(tuple,a)) for a in raw)
    band=[((i,)*4,(j,)*4) for i in range(4) for j in range(4)]
    actors=band+[a for a in lex if a not in band]
    index={a:i for i,a in enumerate(actors)}
    table=[[index[multiply(a,b)] for b in actors] for a in actors]
    identity=index[(tuple(range(4)),tuple(range(4)))]
    return actors,table,identity


def actors_from_forms(forms):
    """All 256-by-256 actor pairs, matched by exact matrix signatures."""
    maps=list(product(range(4),repeat=4))
    left=defaultdict(list);right=defaultdict(list)
    for f in maps:
        a=augmentation(f)
        row_signature=tuple(sum(form[3*i+k]*a[k][j] for k in range(3))
                            for form in forms for i,j in product(range(3),repeat=2))
        col_signature=tuple(sum(a[k][i]*form[3*k+j] for k in range(3))
                            for form in forms for i,j in product(range(3),repeat=2))
        left[row_signature].append(f)
        right[col_signature].append(f)
    return sorted((sigma,tau) for signature,rows in left.items()
                  for sigma in rows for tau in right.get(signature,()))


def characters(actors,table,forms):
    assert len(forms)==2
    assert gcd(*(forms[0][i]*forms[1][j]-forms[0][j]*forms[1][i]
                 for i,j in combinations(range(9),2)))==1
    cocycles=[]
    for form in forms:
        u=[[form[3*(a[1][0]-1)+b[0][0]-1] if a[1][0] and b[0][0] else 0
            for b in actors] for a in actors]
        assert all(u[b][c]-u[table[a][b]][c]+u[a][table[b][c]]-u[a][b]==0
                   for a,b,c in product(range(len(actors)),repeat=3))
        cocycles.append(u)
    answer=[]
    for a in range(len(actors)):
        powers=[];x=a
        while x not in powers:
            powers.append(x);x=table[x][a]
        group=powers[powers.index(x):]
        identity=next(g for g in group if table[g][g]==g)
        generator=table[identity][a]
        residues=[sum(u[g][generator] for g in group)%len(group) for u in cocycles]
        if any(residues):
            answer.append({'actor':a,'group':group,'identity':identity,
                           'generator':generator,'residues':residues})
    return answer


def bounded346():
    start=monotonic()
    definitions=json.loads((HERE/'four_by_four_auxiliary_definitions.json').read_text())
    h=next(h for h in definitions['hulls'] if h['orbit']==346)
    actors,table,identity=monoid(h['actors'])
    assert sorted(actors)==actors_from_forms(h['balanced_forms'])
    forbidden=characters(actors,table,h['balanced_forms'])
    bad={x['actor'] for x in forbidden}
    optional=sorted(set(range(16,len(actors)))-bad-{identity})
    safe=[];retained=[];profiles=Counter()
    for mask in range(1<<len(optional)):
        subset=tuple(sorted([identity]+[a for j,a in enumerate(optional) if mask>>j&1]))
        full=set(range(16))|set(subset)
        if not all(table[a][b] in full for a,b in product(subset,repeat=2)):
            continue
        safe.append(subset)
        if len(full)>24:continue
        order=list(range(16))+list(subset)
        inverse={a:i for i,a in enumerate(order)}
        a=[actors[i] for i in order]
        t=[[inverse[table[i][j]] for j in order] for i in order]
        bar=Bar(a,t)
        h2=bar.h2_integral()
        if h2['rank']!=2:continue
        computation=bar.homology()
        profiles[tuple(computation['H2_H4_F5'])]+=1
        retained.append({'outside_hull_indices':subset,'order':len(a),
                         'integral_H2':h2,**computation})
    allowed=set(range(len(actors)))-bad
    result={'scope':'Literal hull346 only: every allowed closed image of order at most24 with rational H2 dimension2',
            'source_exposure':'Original expected counts known; current literal definition and reused C6 bar engine are inputs; no old rank certificate',
            'hull':346,'hull_order':len(actors),'actors_band_first':actors,
            'table_band_first':table,'identity':identity,'balanced_forms':h['balanced_forms'],
            'forbidden_characters':forbidden,'allowed_actor_count':len(allowed),
            'allowed_actors_form_submonoid':all(table[a][b] in allowed for a,b in product(allowed,repeat=2)),
            'optional_actor_indices':optional,'subsets_tested':1<<len(optional),
            'safe_subsets':safe,'closed_allowed_submonoids':len(safe),
            'retained_bounded_images':len(retained),
            'homology_profiles':[{'H2_H4_F5':list(p),'count':n} for p,n in sorted(profiles.items())],
            'all_retained_H4_F5_zero':all(r['H2_H4_F5'][2]==0 for r in retained),
            'images':retained,'complete_for_stated_scope':True,
            'seconds':round(monotonic()-start,3)}
    (HERE/'hull346_bounded_h4.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('actors_band_first','table_band_first','safe_subsets','images')},indent=2),flush=True)


def full_hulls():
    start=monotonic()
    lattice=json.loads((HERE/'full_relation_lattice.json').read_text())
    assert lattice['queue_exhausted']
    selected=[h for h in lattice['entries'] if h['rank_two_class']=='remaining two-dimensional form space']
    definitions=[]
    for h in selected:
        raw=actors_from_forms(h['balanced_forms'])
        actors,table,identity=monoid(raw)
        definitions.append((h,actors,table,identity))
    sizes=Counter(len(a) for h,a,t,e in definitions)
    print('HULL SIZES',dict(sorted(sizes.items())),'max q',max(len(a)-17 for h,a,t,e in definitions),flush=True)
    result={'scope':'H4(F5) of every full non-elementary rational-H2-dimension2 hull supplied by the completed current4x4 relation lattice; no global cup assertion',
            'source_exposure':'Original expected count151zero hulls known; current lattice definitions and reused C6 sparse bar engine are inputs; no old homology certificate',
            'hull_count':len(definitions),'hulls':[],'complete_for_supplied_definitions':False}
    for h,actors,table,identity in definitions:
        bar=Bar(actors,table)
        h2=bar.h2_integral()
        assert h2['rank']==2
        computation=bar.homology()
        result['hulls'].append({'orbit':h['orbit'],'order':len(actors),'q':bar.q,
                                'balanced_forms':h['balanced_forms'],
                                'actors_band_first':actors,'table_band_first':table,
                                'identity':identity,'integral_H2':h2,**computation})
        result['seconds']=round(monotonic()-start,3)
        (HERE/'four_by_four_hull_h4.json').write_text(json.dumps(result,indent=2)+'\n')
        print(h['orbit'],'order',len(actors),'H2--H4(F5)',computation['H2_H4_F5'],
              'd3 pivot entries',computation['rank_witnesses'][2]['pivot_nonzero_entries'],
              'seconds',result['seconds'],flush=True)
    result['complete_for_supplied_definitions']=True
    result['zero_H4_count']=sum(h['H2_H4_F5'][2]==0 for h in result['hulls'])
    result['positive_H4_orbits']=[h['orbit'] for h in result['hulls'] if h['H2_H4_F5'][2]]
    (HERE/'four_by_four_hull_h4.json').write_text(json.dumps(result,indent=2)+'\n')
    print('COMPLETE',result['hull_count'],'hulls;',result['zero_H4_count'],'zero H4;',result['positive_H4_orbits'],flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--auxiliary-only',action='store_true')
    parser.add_argument('--full-only',action='store_true')
    args=parser.parse_args()
    if not args.full_only:bounded346()
    if not args.auxiliary_only:full_hulls()
