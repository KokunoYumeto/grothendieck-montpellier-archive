#!/usr/bin/env python3
"""Compare all universal entries and all character contributions, with fresh numeric minima."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
from fractions import Fraction
from math import comb
import json
R=Path(__file__).resolve().parents[1]/'records'
P=R/'independent/GCT_NEXT_EVEN_BORDER_SECOND_REVIEW_21'
def read(p):return json.loads(p.read_text())
def canon(mon):return tuple(sorted(map(tuple,mon)))
root=read(R/'GCT_NEXT_EVEN_UNIVERSAL_MOMENTS_ROOT_01.json')
other=read(P/'INITIAL_UNIFORM_BOUNDARY_CONTROLS.json')
checks=[]
def require(value,name):assert value,name;checks.append(name)
counts=[]
for a,b in zip(root['controls'],other['cases']):
    require(a['weight']==b['weight'],'same weight')
    ac=[canon(m) for m in a['columns']];bc=[canon(m) for m in b['source_basis']]
    require(set(ac)==set(bc),'every source monomial '+str(a['weight']))
    at=[(x[0],canon(x[1])) for x in a['targets']];bt=[]
    for op,block in enumerate(b['target_blocks']):
        require(block['offset']==len(bt),'all block offsets')
        bt.extend((op,canon(m)) for m in block['target_basis'])
    require(set(at)==set(bt),'every target monomial '+str(a['weight']))
    am={(at[i],ac[j]):v for i,j,v in a['entries']}
    bm={(bt[i],bc[j]):v for i,j,v in b['all_integer_entries']}
    require(am==bm,'every integer entry '+str(a['weight']))
    require(a['rank']==b['exact_modular_rank_certificate']['rank']==len(ac),'full ranks independently certified')
    counts.append({'weight':a['weight'],'columns':len(ac),'rows':len(at),'nonzero_entries':len(am),
                   'root_prime':103,'second_prime':b['exact_modular_rank_certificate']['prime']})

a=read(R/'GCT_NEXT_EVEN_ROOT_CONTROLS_01.json');b=read(P/'INITIAL_WITNESS_CONTROLS.json')
old={}
for term in a['alternant_terms']:
    for cy in term['cycle_terms']:
        old[tuple(cy['cycles']),tuple(term['alpha'])]=(term['sign'],cy['z'],term['sign']*Fraction(cy['term']))
new={}
for term in b['ambient_character']['all_contributions']:
    new[tuple(term['cycle_partition']),tuple(term['weight'])]=(term['sign'],term['z_nu'],Fraction(term['rational_contribution']))
require(len(old)==len(new)==1344 and old==new,'all1344 signed rational contributions')
require(sum(v[2] for v in old.values())==b['ambient_character']['A_lambda']==a['ambient_multiplicity'],'ambient sum exact')
require([(x['v'],x['value']) for x in a['values']['Npar_table']]==[(x['v'],x['value']) for x in b['Npar']['all_options']],'all150 parallel options')
T_options=0
for j,t in b['T'].items():
    jj=int(j);h=t['h'];generated=[]
    for p in range(jj-1):
        q=jj-2-p
        for u in range(h):
            v=h-1-u;left=comb(150+p,p)*comb(5-jj+u,u);right=comb(150+q,q)*comb(5-jj+v,v)
            generated.append({'p':p,'q':q,'u':u,'v':v,'left':left,'right':right,'value':left+right-1})
    require(generated==t['all_options'],'all branching options '+j);T_options+=len(generated)
    require(min(x['value'] for x in generated)==t['minimum']==a['values']['T_minimizers'][j][0],'branch minimum '+j)
mapping={'H5':'H5_table','H_queue':'H_tail_table','H_plus':'H_border_table','H_odd':'H_odd_table','H21':'H_next_table'}
for name,key in mapping.items():
    own={int(q):v for q,v in a['values'][key].items()}
    theirs={x['q']:x['value'] for x in b['H_thresholds'][name]['all_options']}
    require(own==theirs,'all threshold options '+name)
require(all(a['checks'].values()) and all(b['all_legacy_predicates'].values()),'legacy checks all true')
replay=read(R/'replays/GCT_NEXT_EVEN_SECOND_INITIAL_ROOT_01/INITIAL_MATERIAL_VERIFICATION.json')
initial=read(P/'INITIAL_MATERIAL_VERIFICATION.json')
require(replay['status']==initial['status']=='PASS','full source verifier replay')
require(set(initial['checks']).issubset(set(replay['checks'])),'all original material assertions replayed')
extras=sorted(set(replay['checks'])-set(initial['checks']))
require(extras==['Python parsed INITIAL_FREEZE.py','Python parsed PRESERVED_INITIAL_HW_ATTEMPT_01.py','Python parsed PRESERVED_INITIAL_HW_ATTEMPT_02.py'],'extra checks are the freeze script and two preserved failed-attempt sources')
paths=[Path(__file__),R/'GCT_NEXT_EVEN_UNIVERSAL_MOMENTS_ROOT_01.json',R/'GCT_NEXT_EVEN_ROOT_CONTROLS_01.json',
       P/'INITIAL_UNIFORM_BOUNDARY_CONTROLS.json',P/'INITIAL_WITNESS_CONTROLS.json',P/'INITIAL_MATERIAL_VERIFICATION.json',
       R/'replays/GCT_NEXT_EVEN_SECOND_INITIAL_ROOT_01/INITIAL_MATERIAL_VERIFICATION.json',R/'GCT_INITIAL21_INITIAL23_ROOT_FREEZE_CHECK_01.json']
out=R/'GCT_NEXT_EVEN_SECOND_INITIAL_ROOT_CROSSCHECK_01.json';assert not out.exists()
record={'verified_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','checks':checks,'matrices':counts,
        'all1344_character_terms_equal':True,'all150_parallel_options_equal':True,'branch_options':T_options,
        'replayed_assertions':replay['assertions'],'original_assertions':initial['assertions'],'extra_unique_checks':extras,
        'bindings':[{'path':str(p.resolve()),'bytes':p.stat().st_size,'sha256':sha256(p.read_bytes()).hexdigest()} for p in paths],
        'central_admission':False}
out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'path':str(out),'sha256':sha256(out.read_bytes()).hexdigest(),'checks':len(checks),'extra_checks':extras}))
