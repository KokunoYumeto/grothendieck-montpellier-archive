#!/usr/bin/env python3
"""Reconstruct the second reader's eleven HW spaces with prior root definitions."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
from fractions import Fraction
from collections import Counter,defaultdict
from math import factorial
import ast,json

B=Path(__file__).resolve().parents[1]
R=B/'records'
P=R/'independent/GCT_EVEN_BORDER_SECOND_REVIEW_17'
old=B/'code/verify_gct_tail_candidate_root_01.py'
selected=[];active=False
for node in ast.parse(old.read_text()).body:
    if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='geom' for t in node.targets):
        active=True
    if active and isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='cases' for t in node.targets):
        break
    if active:selected.append(node)
exec(compile(ast.Module(body=selected,type_ignores=[]),str(old),'exec'),globals())
author=json.loads((P/'INITIAL_CALCULATIONS.json').read_text())
started=datetime.now(timezone.utc).isoformat()
out=[]
def key(mon):
    return tuple(sorted(tuple(f) for f in mon))
for a in author['whole_highest_weight_controls']:
    z=control(a['n'],a['d'],a['lambda'][1:],a['s'])
    assert (z['weight_dimension'],z['HW_dimension'],z['restriction_rank'])==(
        a['weight_dimension'],a['HW_dimension'],a['restriction_rank_on_HW'])
    ownkeys=[key(mon) for mon in z['basis']]
    otherkeys=[key(mon) for mon in a['source_basis']]
    assert len(set(ownkeys))==len(ownkeys) and set(ownkeys)==set(otherkeys)
    otherpos={k:i for i,k in enumerate(otherkeys)}
    permutation=[otherpos[k] for k in ownkeys]
    transported=[[Fraction(v[j]) for j in permutation] for v in a['whole_HW_kernel_basis']]
    own=[[Fraction(x) for x in v] for v in z['kernels']]
    rank,_=en['rref_kernel'](own+transported,len(ownkeys))
    assert rank==len(own)==len(transported)
    assert [Fraction(a['restriction_factors'][j]) for j in permutation]==[
        Fraction(x) for x in z['restriction_factors']]
    z['comparison']={'label':a['label'],'source_permutation':permutation,
                     'whole_kernel_row_spaces_equal':True,
                     'all_natural_restriction_factors_equal':True}
    out.append(z)
oldroot=json.loads((R/'GCT_BORDER_ROOT_CONTROLS_01.json').read_text())
left={}
for p in oldroot['alternant_terms']:
    for c in p['cycle_terms']:
        left[(tuple(p['alpha']),tuple(c['cycles']))]=p['sign']*Fraction(c['term'])
right={}
for c in author['ambient']['cycle_records']:
    for p in c['all_24_contributions']:
        right[(tuple(p['weight']),tuple(c['cycle_type']))]=Fraction(p['signed_contribution'])
assert len(left)==1344 and left==right
assert sum(left.values())==oldroot['ambient_multiplicity']==author['ambient']['multiplicity']
result={'started_at_utc':started,'finished_at_utc':datetime.now(timezone.utc).isoformat(),
        'status':'PASS','own_helpers_precede_this_second_review':True,
        'exposure':'Parameters and author outputs are read for comparison after root preproof and first own even-border controls. This is a cross-check, not blind discovery.',
        'whole_HW_spaces':out,'all_1344_signed_cycle_contributions_equal':True,
        'ambient_multiplicity':author['ambient']['multiplicity'],
        'helper_paths_and_hashes':[{'path':str(p),'sha256':sha256(p.read_bytes()).hexdigest()}
                                  for p in (old,geom,elim)],
        'author_output_sha256':sha256((P/'INITIAL_CALCULATIONS.json').read_bytes()).hexdigest(),
        'old_root_output_sha256':sha256((R/'GCT_BORDER_ROOT_CONTROLS_01.json').read_bytes()).hexdigest(),
        'central_admission':False}
target=R/'GCT_BORDER_SECOND_ROOT_CROSSCHECK_01.json'
assert not target.exists()
target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');target.chmod(0o444)
print(json.dumps({'path':str(target),'sha256':sha256(target.read_bytes()).hexdigest(),
                  'status':'PASS','whole_HW_spaces':len(out),'cycle_contributions':len(left)}))
