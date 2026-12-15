#!/usr/bin/env python3
"""Small unpruned character-majorant controls, all cardinalities and Weyl terms."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
from itertools import permutations
import json
B=Path(__file__).resolve().parents[1];R=B/'records'
p=B/'code/verify_gct_character_kernel_root_witness_32.py'
text=p.read_text();prefix=text.split('\nm, n, d = 54, 78, 11',1)[0];assert len(prefix)<len(text)
ns={'__file__':str(p),'__name__':'character_definitions_only'};exec(compile(prefix,str(p),'exec'),ns)
weight=ns['invariant_weight'];comps=ns['compositions3'];character=ns['character']
controls=[]
parameters=[(5,3,(5,5,4)),(5,3,(5,5,5)),(6,3,(5,5,4)),(6,3,(5,5,5)),
            (5,3,(6,5,4)),(5,3,(6,6,4)),(4,5,(9,6,6)),(5,3,(5,4,4))]
for d,s,nu in parameters:
    K=sum(nu);cap=max(nu)+2;rho=(2,1,0);branches=[]
    for c in range(2,d+1):
        outermax=K-c*s-1;terms=[];value=0
        for perm in permutations(range(3)):
            sign=(-1)**sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
            alpha=tuple(nu[i]+rho[i]-rho[perm[i]] for i in range(3))
            conv=[];coefficient=0
            for j in range(outermax+1):
                for outside in comps(j):
                    inside=tuple(alpha[i]-outside[i] for i in range(3))
                    left=weight(c,True,inside,cap)
                    right=weight(d-c,False,outside,max(0,outermax))
                    product=left*right;coefficient+=product
                    conv.append({'outside_degree':j,'inside':inside,'outside':outside,'left':left,'right':right,'product':product})
            value+=sign*coefficient
            terms.append({'permutation':perm,'sign':sign,'weight':alpha,'weight_coefficient':coefficient,'all_convolution_terms':conv})
        assert value>=0
        branches.append({'c':c,'maximum_outside_degree':outermax,'all_six_Weyl_terms':terms,'multiplicity':value})
    ambient,classes,dimension=character(d,nu)
    controls.append({'d':d,'s':s,'nu':nu,'K':K,'majorant':sum(b['multiplicity'] for b in branches),'all_cardinalities':branches,
                     'stable_ambient':ambient,'all_ambient_classes':classes,'identity_dimension':dimension})
extra_ambient=[]
for d,nu in [(6,(9,9,9))]:
    value,classes,dimension=character(d,nu)
    extra_ambient.append({'d':d,'nu':nu,'stable_ambient':value,'all_ambient_classes':classes,'identity_dimension':dimension,'majorant_not_computed':True})
assert next(c for c in controls if c['d']==6 and c['nu']==(5,5,4))['majorant']==0
assert next(c for c in controls if c['d']==6 and c['nu']==(5,5,4))['stable_ambient']==1
assert next(c for c in controls if c['nu']==(9,6,6))['majorant']==1
out=R/'GCT_CHARACTER_KERNEL_SMALL_ROOT_32.json';assert not out.exists()
record={'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS unpruned small-character calculations',
 'controls':controls,'additional_ambient_probe':extra_ambient,'all_character_series':ns['class_data'],
 'all_invariant_weight_calculations':ns['weight_data'],
 'exposure':'Root already knows the general proof and large witness; these are targeted finite controls. Reader33 received only the new full-HW control parameters before these majorants were calculated. Its program and results remain unread; no reader32 results received.',
 'central_admission':False,'new_progress_units':0,'program_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
 'reused_definition_program':{'path':str(p),'sha256':sha256(p.read_bytes()).hexdigest(),'prefix_sha256':sha256(prefix.encode()).hexdigest()},
 'positive_majorant_not_equivalent_to_actual_kernel':True}
out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'path':str(out),'bytes':out.stat().st_size,'sha256':sha256(out.read_bytes()).hexdigest(),
 'controls':[{k:c[k] for k in ['d','s','nu','majorant','stable_ambient']} for c in controls]},indent=2))
