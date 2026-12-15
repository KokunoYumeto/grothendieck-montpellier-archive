#!/usr/bin/env python3
"""Compare all author18 HW spaces and witness terms with old root definitions."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
from fractions import Fraction
from collections import Counter,defaultdict
from math import factorial,comb
import ast,json
B=Path(__file__).resolve().parents[1];R=B/'records'
P=R/'independent/GCT_TAIL_K2S3_RESEARCH_18'
old=B/'code/verify_gct_tail_candidate_root_01.py'
selected=[];active=False
for node in ast.parse(old.read_text()).body:
    if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='geom' for t in node.targets):active=True
    if active and isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='cases' for t in node.targets):break
    if active:selected.append(node)
exec(compile(ast.Module(body=selected,type_ignores=[]),str(old),'exec'),globals())
def read(name):return json.loads((P/name).read_text())
mom=read('INITIAL_MOMENT_OUTPUT.json');follow=read('INITIAL_FOLLOWUP_OUTPUT.json')
witness=read('INITIAL_WITNESS_OUTPUT.json')
ownw=json.loads((R/'GCT_ODD_BORDER_ROOT_CONTROLS_01.json').read_text())
started=datetime.now(timezone.utc).isoformat()
controls=mom['full_HW_controls']+follow['positive_full_multiplicity_controls']+[
    follow['next_even_threshold_full_HW_control'],follow['odd_hook_counterexample_to_lambda3_or_n_less_K_extension']]
checks=[]
def fullkey(mon,n):
    return tuple(sorted((n-sum(a),*a) for a in mon))
for a in controls:
    z=control(a['n'],a['d'],a['GL4_weight'][1:],a['s'])
    assert (z['weight_dimension'],z['HW_dimension'],z['restriction_rank'])==(
        a['weight_dimension'],a['HW_dimension'],a['restriction_rank'])
    keys=[tuple(tuple(f) for f in mon) for mon in z['basis']]
    other=[fullkey(mon,a['n']) for mon in a['basis']]
    assert len(set(other))==len(other) and set(keys)==set(other)
    pos={k:i for i,k in enumerate(other)};permutation=[pos[k] for k in keys]
    transported=[[Fraction(v[j]) for j in permutation] for v in a['whole_HW_basis']]
    own=[[Fraction(x) for x in v] for v in z['kernels']]
    rank,_=en['rref_kernel'](own+transported,len(keys))
    assert rank==len(own)==len(transported)
    admitted=set(a['admitted_indices'])
    assert {permutation[i] for i,x in enumerate(z['restriction_factors']) if Fraction(x)}==admitted
    scale=[Fraction(x) for x in z['restriction_factors']]
    left=[[v*c for v,c in zip(row,scale)] for row in own]
    right=[[v*c for v,c in zip(row,scale)] for row in transported]
    rank,_=en['rref_kernel'](left+right,len(keys));assert rank==z['restriction_rank']
    z['comparison']={'source_permutation':permutation,'whole_HW_kernel_spaces_equal':True,
                     'image_spaces_equal_after_natural_diagonal_scaling':True}
    checks.append(z)
left={(tuple(p['alpha']),tuple(c['cycles'])):p['sign']*Fraction(c['term'])
      for p in ownw['alternant_terms'] for c in p['cycle_terms']}
right={(tuple(p['alpha']),tuple(c['cycle_type'])):Fraction(p['signed_fraction'])
       for c in witness['all_56_class_records'] for p in c['all_24_terms']}
assert len(left)==1344 and left==right and sum(left.values())==witness['ambient_multiplicity']==ownw['ambient_multiplicity']
assert ownw['values']['Npar_table']==witness['Npar_all_150_rows']
all_T={}
for j in (2,3,4):
    h=witness['witness']['lambda'][j-1];m=witness['witness']['m'];rows=[]
    for p in range(j-1):
        q=j-2-p
        for u in range(h):
            v=h-1-u
            rows.append({'p':p,'q':q,'u':u,'v':v,
                         'value':comb(m+p,p)*comb(5-j+u,u)+comb(m+q,q)*comb(5-j+v,v)})
    for row in rows:row['value']-=1
    assert rows==witness['T_all_terms'][str(j)]['all_terms']
    assert min(x['value'] for x in rows)==ownw['values']['T_minimizers'][str(j)][0]
    all_T[str(j)]=rows
for own,author in [('H5_table','lambda2'),('H_tail_table','tail'),('H_border_table','border'),('H_odd_table','odd18')]:
    assert {int(q):v for q,v in ownw['values'][own].items()}=={
        z['q']:z['N'] for z in witness['thresholds'][author]['all_options']}
counter=follow['next_even_threshold_explicit_counterexample']
poly={fullkey(t['moment_factors'],4):Fraction(t['coefficient']) for t in counter['all_primitive_integer_terms']}
z=checks[-2];assert z['lambda']==(8,5,2,1) and z['HW_dimension']==1
v=[poly.get(tuple(tuple(f) for f in mon),Fraction(0)) for mon in z['basis']]
assert len(poly)==44 and sum(x!=0 for x in v)==44
k=list(map(Fraction,z['kernels'][0]));pivot=next(i for i,x in enumerate(k) if x)
factor=v[pivot]/k[pivot];assert factor and v==[factor*x for x in k]
result={'started_at_utc':started,'finished_at_utc':datetime.now(timezone.utc).isoformat(),
        'status':'PASS','all_9_whole_HW_spaces':checks,'all_1344_signed_terms_equal':True,
        'all_150_parity_options_equal':True,'all_T_tables_compared':all_T,
        'all_four_envelope_tables_equal':True,'quartic_counterexample_all_44_terms_equal_to_own_kernel_up_to_scale':True,
        'quartic_scale_relative_to_root_basis':str(factor),'ambient_multiplicity':witness['ambient_multiplicity'],
        'exposure':'Author18 data read after root preproof and first own control. Prior root mathematics helpers reused; no author18 code imported. This is a targeted cross-comparison.',
        'helpers':[{'path':str(p),'sha256':sha256(p.read_bytes()).hexdigest()} for p in [old,geom,elim]],
        'inputs':[{'path':str(P/n),'sha256':sha256((P/n).read_bytes()).hexdigest()} for n in
                  ['INITIAL_MOMENT_OUTPUT.json','INITIAL_FOLLOWUP_OUTPUT.json','INITIAL_WITNESS_OUTPUT.json']],
        'central_admission':False}
target=R/'GCT_ODD_BORDER_FIRST_ROOT_CROSSCHECK_01.json';assert not target.exists()
target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');target.chmod(0o444)
print(json.dumps({'path':str(target),'sha256':sha256(target.read_bytes()).hexdigest(),'status':'PASS','HW_spaces':len(checks),'terms':len(left)}))
