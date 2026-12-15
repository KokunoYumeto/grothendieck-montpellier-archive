#!/usr/bin/env python3
"""Later source exposure: compare saved B626 data only.

No monoid classification, bar differential, homology rank, Smith form,
cyclic-character evaluation, or cup equation is recomputed.
Small rational row operations are solely for comparing recorded bases.
"""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter,defaultdict
import json

ROOT=Path(__file__).resolve().parent
BOOK=ROOT.parents[1]
SRC=BOOK/'code/c6_three_by_five'
IND=BOOK/'code/c6_three_by_five_independent'

def read(folder,name):return json.loads((folder/name).read_text())
def rref(rows):
    a=[[Q(x) for x in row] for row in rows];at=0
    for j in range(8):
        p=next((i for i in range(at,len(a)) if a[i][j]),None)
        if p is None:continue
        a[at],a[p]=a[p],a[at]
        c=a[at][j];a[at]=[x/c for x in a[at]]
        for i in range(len(a)):
            if i!=at and a[i][j]:
                c=a[i][j];a[i]=[x-c*y for x,y in zip(a[i],a[at])]
        at+=1
        if at==len(a):break
    return tuple(tuple(row) for row in a[:at])
def global_index(actor):
    s,t=actor
    ri=ci=0
    for x in s:ri=3*ri+x
    for x in t:ci=5*ci+x
    return 3125*ri+ci
def basis_change(target,source):
    d=len(source);ans=[]
    if d==1:
        j=next(j for j,x in enumerate(source[0]) if x)
        ans=[[Q(target[0][j],source[0][j])]]
    else:
        assert d==2
        j,k=next((j,k) for j,k in combinations(range(8),2)
                 if source[0][j]*source[1][k]!=source[0][k]*source[1][j])
        det=source[0][j]*source[1][k]-source[0][k]*source[1][j]
        for row in target:
            ans.append([Q(row[j]*source[1][k]-row[k]*source[1][j],det),
                        Q(source[0][j]*row[k]-source[0][k]*row[j],det)])
    assert all(x.denominator==1 for row in ans for x in row)
    ans=[[int(x) for x in row] for row in ans]
    assert all(sum(ans[i][k]*source[k][j] for k in range(d))==target[i][j]
               for i in range(d) for j in range(8))
    det=ans[0][0] if d==1 else ans[0][0]*ans[1][1]-ans[0][1]*ans[1][0]
    assert abs(det)==1
    return ans

classification=read(SRC,'classification.json')
source={x['orbit']:x for x in classification['hulls']}
neutral={x['name']:x['row_major_forms'] for x in read(SRC,'three_by_five_neutral_spaces.json')['candidate_form_spaces']}
independent={x['name']:x for x in read(IND,'three_by_five_independent_output.json')['spaces']}
closure=read(IND,'three_by_five_closure_output.json')
assert set(source)==set(neutral)==set(independent)==set(range(214))
assert classification['proper_sum_spaces']==closure['relabelled_space_count']==68719
assert classification['ambient_actors']==84375
literal=[];cross=Counter();change={}
for number in range(214):
    s=source[number];i=independent[number]
    assert s['balanced_forms']==neutral[number]
    assert rref(s['balanced_forms'])==rref(neutral[number])
    assert len(s['relation_space'])+s['dimension']==8
    assert len(rref(s['relation_space']))==len(s['relation_space'])
    assert all(sum(x*y for x,y in zip(row,form))==0
               for row in s['relation_space'] for form in s['balanced_forms'])
    assert [global_index(a) for a in s['actors_lexicographic']]==i['hull_actors']
    assert s['order']==i['hull_order']
    assert s['dimension']==i['dimension']==len(s['balanced_forms'])
    rec={'name':number,'dimension':s['dimension'],'order':s['order'],
         'literal_form_definition_equal':True,'literal_hull_equal':True}
    if s['dimension'] in (1,2):
        assert rref(i['integral_basis'])==rref(s['balanced_forms'])
        change[number]=basis_change(i['integral_basis'],s['balanced_forms'])
        assert s['column_classes']==i['column_classes']
        cross[(s['dimension'],s['reduction'],i['disposition'])]+=1
        rec.update(source_category=s['reduction'],independent_category=i['disposition'],
                   integral_basis_change=change[number])
    literal.append(rec)

hulls=read(SRC,'hull_checks.json')
by_hull={x['orbit']:x for x in hulls['hulls']}
definitions={int(x['name'][1:]):x for x in read(SRC,'three_by_five_exceptional_definitions.json')['hulls']}
probes={int(x['name'][1:]):x for x in read(IND,'three_by_five_exception_probe.json')['exceptional_hulls']}
exception_records=[]
for number in sorted(definitions):
    s=by_hull[number];n=definitions[number];i=independent[number];p=probes[number]
    sg=[global_index(a) for a in s['actors_band_first']]
    ng=[global_index(a) for a in n['actors']]
    assert set(sg)==set(ng)==set(i['hull_actors'])==set(p['hull_actors'])
    assert n['forms']==s['balanced_forms']
    assert ng==p['neutral_actor_index_to_global_index']
    position={a:j for j,a in enumerate(ng)}
    index_map=[position[a] for a in sg]
    assert all(index_map[s['table_band_first'][a][b]]==
               n['multiplication'][index_map[a]][index_map[b]]
               for a in range(len(sg)) for b in range(len(sg)))
    forbidden={sg[x['actor']]:x for x in s['forbidden_characters']}
    assert set(forbidden)==set(map(int,i['forbidden']))
    residue_rows=[]
    for a,c in forbidden.items():
        own=i['forbidden'][str(a)];r=len(c['group'])
        assert r==own['period']
        assert sg[c['identity']]==own['identity']
        assert sg[c['generator']]==own['generator']
        transformed=[sum(v*x for v,x in zip(row,c['residues']))%r
                     for row in change[number]]
        assert transformed==own['residues']
        residue_rows.append({'global_actor':a,'source_hull_actor':c['actor'],
                             'period':r,'source_residues':c['residues'],
                             'independent_residues':own['residues']})
    assert len(s['maximal_allowed'])==1
    maximal=s['maximal_allowed'][0]
    mg=set(sg[:15])|{sg[j] for j in maximal['outside_hull_indices']}
    assert mg==set(i['allowed_actors'])
    exception_records.append({'name':number,'dimension':i['dimension'],
        'full_order':i['hull_order'],'allowed_order':i['allowed_order'],
        'literal_actor_set_and_table_equal':True,
        'source_to_neutral_actor_indices':index_map,
        'integral_basis_change':change[number],
        'forbidden_actors_equal':True,'residue_comparison':residue_rows,
        'maximal_allowed_equals_independent_survivor_set':True,
        'source_full_betti_F5':s['H2_H4_F5'],
        'source_allowed_betti_F5':maximal['H2_H4_F5'],
        'independent_disposition':i['disposition']})

zero_source=[x for x in hulls['hulls'] if not x['H2_H4_F5'][2]]
assert len(zero_source)==58
zero_cross=defaultdict(list)
for h in zero_source:zero_cross[independent[h['orbit']]['disposition']].append(h['orbit'])

small=read(SRC,'small_image_checks.json')
ownsmall=read(IND,'three_by_five_small_images_output.json')
a164=by_hull[164];sg=[global_index(a) for a in a164['actors_band_first']]
one=sg[a164['identity']]
source_bounded=[x for x in a164['safe_subsets'] if len(x)+15<=22]
assert len(source_bounded)==small['bounded_closed_submonoids']==1385
source_counts=Counter(15+len(x) for x in source_bounded)
assert dict(source_counts)=={int(k):v for k,v in ownsmall['closed_by_order'].items()}
ownsets={tuple(sorted(x['outside_actors'])):x for x in ownsmall['images']}
assert len(ownsets)==len(ownsmall['images'])==846
source_retained={}
for item in small['records']:
    key=tuple(sorted(sg[j] for j in item['outside_hull_indices'] if sg[j]!=one))
    assert key not in source_retained
    source_retained[key]=item
assert set(ownsets)==set(source_retained)
assert all(ownsets[key]['order']==item['order'] for key,item in source_retained.items())
assert all(x['integral_H2']=={'rank':1,'torsion':[]} for x in small['records'])
assert all(x['cup_primitive'] is not None for x in ownsets.values())
source_retained_counts=Counter(x['order'] for x in small['records'])
assert dict(source_retained_counts)=={int(k):v for k,v in ownsmall['retained_by_order'].items()}
four=[]
for item in small['exceptions']:
    key=tuple(sorted(sg[j] for j in item['outside_hull_indices'] if sg[j]!=one))
    own=ownsets[key]
    assert item['order']==22 and item['H2_H4_F5']==[1,1,2]
    four.append({'source_index':item['index'],'source_outside_band_including_identity':item['outside_hull_indices'],
                 'independent_outside_global_indices':list(key),'source_bar_ranks':item['bar_ranks'],
                 'source_betti_F5':item['H2_H4_F5'],
                 'independent_primitive':own['cup_primitive'],
                 'primitive_nonzero_entries':len(own['cup_primitive'][0])})

cup=read(SRC,'cup_primitives.json')
short=read(SRC,'short_cup_hypotheses.json')
cup_agreement=[]
for h in cup['hulls']:
    number=h['orbit'];ng=[global_index(a) for a in h['actors_identity_first']]
    assert set(ng)==set(independent[number]['hull_actors'])
    assert h['forms']==source[number]['balanced_forms']
    assert h['all_integer_identities_hold']
    assert independent[number]['disposition']=='cup_primitives'
    meta=[{k:v for k,v in p.items() if k!='nonzero_values'}|{'nonzero_values_count':len(p['nonzero_values'])}
          for p in h['primitives']]
    c=next(x for x in short if x['hull']=='A'+str(number))
    assert c['all_row_action_identities_hold'] and c['integer_row_action_identities']==36
    cup_agreement.append({'name':number,'source_primitives':meta,
                          'independent_primitives_present':True,'source_short_hypotheses_recorded':True})

out={'scope':'Later source-exposed exact cross-comparison of saved B626 outputs; no homology or cup arithmetic rerun',
     'literal_spaces_and_hulls_compared':214,'literal_spaces_and_hulls_all_equal':True,
     'total_relabelled_spaces_equal':68719,'integral_basis_lattices_compared':164,
     'all_integral_basis_changes_unimodular':True,
     'literal_inventory':literal,
     'disposition_cross_table':[{'dimension':d,'source':s,'independent':i,'count':n}
         for (d,s,i),n in sorted(cross.items())],
     'source_zero_H4_cases_by_independent_disposition':dict(zero_cross),
     'exceptional_definitions':exception_records,
     'small_images':{'source_all_order_closed':len(a164['safe_subsets']),
         'bounded_closed_count':1385,'closed_counts_by_order':dict(source_counts),
         'retained_set_exact_equality':True,'retained_count':846,
         'retained_counts_by_order':dict(source_retained_counts),
         'source_H2_distribution':small['H2_counts'],
         'source_H4_zero_count':small['H4_zero_images'],'remaining_four':four},
     'direct_ordinary_and_contracted_cup_comparison':cup_agreement}
path=ROOT/'three_by_five_comparison_data.json'
path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in
    ['literal_inventory','exceptional_definitions','direct_ordinary_and_contracted_cup_comparison']},indent=2))
print('Saved',path)
