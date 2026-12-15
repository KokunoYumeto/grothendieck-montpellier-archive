#!/usr/bin/env python3
"""Local cyclic exclusions and the explicit even-Hopf hull isomorphism."""
from itertools import permutations, product
from pathlib import Path
import json
import sympy as sp
from classify import PAIRS,AR,AC,BAND,IDENTITY,mul,comp,aug

HERE=Path(__file__).resolve().parent
CASES={r['number']:r for r in json.loads((HERE/'classification_output.json').read_text())['representatives']}


def ordered_hull(hull):return [IDENTITY]+sorted(BAND)+sorted(set(hull)-BAND-{IDENTITY})


def local_exclusion(number):
    item=CASES[number];h=set(item['hull_actors']);ordered=ordered_hull(h)
    position={a:i for i,a in enumerate(ordered)}
    table=[[position[mul(a,b)] for b in ordered] for a in ordered]
    forms=item['balanced_basis'];acts=[PAIRS[a] for a in ordered]
    def cocycle(form,m,n):
        j,i=acts[m][1][0],acts[n][0][0]
        return form[2*(j-1)+i-1] if i and j else 0
    for form in forms:
        for m,n,p in product(range(len(ordered)),repeat=3):
            assert (cocycle(form,n,p)-cocycle(form,table[m][n],p)
                    +cocycle(form,m,table[n][p])-cocycle(form,m,n))==0
    forbidden={};groups={}
    for m in range(len(ordered)):
        sequence=[];seen={};x=m
        while x not in seen:
            seen[x]=len(sequence);sequence.append(x);x=table[x][m]
        group=sequence[seen[x]:];period=len(group)
        identity=next(e for e in group if all(table[e][g]==table[g][e]==g for g in group))
        generator=table[identity][m]
        residues=[sum(cocycle(form,g,generator) for g in group)%period for form in forms]
        if any(residues):forbidden[m]={'period':period,'residues':residues,'identity':identity,'generator':generator}
    core=frozenset(range(13))
    optional=[m for m in range(13,len(ordered)) if m not in forbidden]
    closed=[]
    for mask in range(1<<len(optional)):
        selected=core|{optional[i] for i in range(len(optional)) if mask&(1<<i)}
        if all(table[a][b] in selected for a,b in product(selected,repeat=2)):
            closed.append(frozenset(selected))
    maximal=[s for s in closed if not any(s<t for t in closed)]
    assert len(maximal)==1
    allowed=maximal[0]
    return {'number':number,'order':len(ordered),'balanced_basis':forms,
            'actor_indices':ordered,'actors':acts,'forbidden':forbidden,
            'optional':optional,'subsets_tested':1<<len(optional),
            'closed_submonoids':len(closed),'unique_maximal_order':len(allowed),
            'unique_maximal_elements':sorted(allowed),
            'unique_maximal_actor_indices':[ordered[i] for i in sorted(allowed)]}


def write_rank_input(stream,number,hull):
    ordered=ordered_hull(hull);position={a:i for i,a in enumerate(ordered)}
    stream.write(f'{number} {len(ordered)}\n')
    for a in ordered:stream.write(' '.join(str(position[mul(a,b)]) for b in ordered)+'\n')
    for a in ordered[13:]:
        s,t=PAIRS[a]
        stream.write(' '.join(str(x) for row in AR[s] for x in row)+'\n')
        stream.write(' '.join(str(x) for row in AC[t] for x in row)+'\n')


def even_hopf_isomorphism():
    target=json.loads((HERE.parent/'c6_rank_two'/'even_hopf23_definition.json').read_text())
    target_actors=[(tuple(s),tuple(t)) for s,t in target['actors']]
    target_set=set(target_actors);ordered=ordered_hull(CASES[46]['hull_actors'])
    matches=[]
    for p,q in product(permutations(range(3)),permutations(range(4))):
        pi=tuple(p.index(i) for i in range(3));qi=tuple(q.index(i) for i in range(4))
        transformed=[]
        for a in ordered:
            s,t=PAIRS[a];transformed.append((comp(comp(p,s),pi),comp(comp(q,t),qi)))
        if set(transformed)==target_set:
            mapping=[target_actors.index(a) for a in transformed]
            positions={a:i for i,a in enumerate(ordered)}
            for a,b in product(range(23),repeat=2):
                assert mapping[positions[mul(ordered[a],ordered[b])]]==target['multiplication_table'][mapping[a]][mapping[b]]
            pullback=sp.Matrix(aug(q)).T*sp.Matrix(target['L'])*sp.Matrix(aug(p))
            source=sp.Matrix(3,2,CASES[46]['balanced_basis'][0])
            assert pullback==source or pullback==-source
            matches.append({'row_permutation':p,'column_permutation':q,
                            'element_map':mapping,'primitive_form_sign':1 if pullback==source else -1})
    assert matches
    return {'source_number':46,'target_definition':'../c6_rank_two/even_hopf23_definition.json',
            'isomorphism':matches[0],'number_of_relabeling_isomorphisms':len(matches),
            'multiplication_pairs_checked':529}


def main():
    exclusions=[local_exclusion(number) for number in (19,48)]
    with (HERE/'pruned_bar_input.txt').open('w') as stream:
        stream.write(str(len(exclusions))+'\n')
        for r in exclusions:write_rank_input(stream,100+r['number'],r['unique_maximal_actor_indices'])
    result={'local_exclusions':exclusions,'even_hopf_isomorphism':even_hopf_isomorphism(),
            'status':'PASS: exact cyclic exclusions and integral relabeling comparison'}
    (HERE/'exception_output.json').write_text(json.dumps(result,indent=2)+'\n')
    for r in exclusions:
        print('case',r['number'],'forbidden',r['forbidden'],'optional',r['optional'])
        print('subsets',r['subsets_tested'],'closed',r['closed_submonoids'],
              'maximal',r['unique_maximal_elements'])
    print(result['even_hopf_isomorphism']);print(result['status'])


if __name__=='__main__':main()
