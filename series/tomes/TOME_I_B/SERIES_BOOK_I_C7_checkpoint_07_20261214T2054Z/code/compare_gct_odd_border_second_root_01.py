#!/usr/bin/env python3
"""Compare all seven FINAL19 HW spaces and all witness terms from old root definitions."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
from fractions import Fraction
from collections import Counter,defaultdict
from math import comb,factorial
import ast,json

B=Path(__file__).resolve().parents[1];R=B/'records'
P=R/'independent/GCT_ODD_BORDER_SECOND_REVIEW_19'
O=R/'GCT_ODD_BORDER_SECOND_ROOT_CROSSCHECK_01.json';assert not O.exists()
started=datetime.now(timezone.utc).isoformat()
old=B/'code/verify_gct_tail_candidate_root_01.py';selected=[];active=False
for node in ast.parse(old.read_text()).body:
    if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='geom' for t in node.targets):active=True
    if active and isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='cases' for t in node.targets):break
    if active:selected.append(node)
exec(compile(ast.Module(body=selected,type_ignores=[]),str(old),'exec'),globals())
hw=json.loads((P/'HIGHEST_WEIGHT_INITIAL.json').read_text())
wc=json.loads((P/'CHARACTER_FILTERS_INITIAL.json').read_text())
ownw=json.loads((R/'GCT_ODD_BORDER_ROOT_CONTROLS_01.json').read_text())
def fullkey(mon,n):return tuple(sorted((n-sum(a),*a) for a in mon))
cases=[];matrix_entries=0;nonzero_entries=0
for a in hw['cases']:
    z=control(a['n'],a['d'],a['lambda'][1:],a['s'])
    assert (z['weight_dimension'],z['HW_dimension'],z['restriction_rank'])==(
        a['weight_space_dimension'],a['HW_dimension'],a['restriction_rank'])
    keys=[tuple(tuple(x) for x in mon) for mon in z['basis']]
    others=[fullkey(mon,a['n']) for mon in a['weight_basis']]
    assert len(keys)==len(set(others)) and set(keys)==set(others)
    index={k:i for i,k in enumerate(others)};permutation=[index[k] for k in keys]
    h=a['HW_dimension'];own=[list(map(Fraction,v)) for v in z['kernels']]
    transported=[[Fraction(a['HW_integral_basis_columns'][j][c]) for j in permutation] for c in range(h)]
    rank,_=en['rref_kernel'](own+transported,len(keys));assert rank==h
    operator_summary=[]
    for op in a['raising_operators']:
        i,j=op['root'];weight=list(a['lambda']);weight[i]+=1;weight[j]-=1
        target=gn['symmetric_basis'](a['n'],a['d'],tuple(weight)) if min(weight)>=0 else []
        targetkeys=[tuple(tuple(v) for v in mon) for mon in target]
        otherkeys=[fullkey(mon,a['n']) for mon in op['target_basis']]
        assert len(set(targetkeys))==len(otherkeys) and set(targetkeys)==set(otherkeys)
        tindex={v:k for k,v in enumerate(otherkeys)}
        sparse={}
        for col,mon in enumerate(keys):
            for f,count in Counter(mon).items():
                if not f[j]:continue
                replacement=list(f);replacement[i]+=1;replacement[j]-=1
                nxt=list(mon);nxt.remove(f);nxt.append(tuple(replacement));key=tuple(sorted(nxt))
                pos=(tindex[key],permutation[col]);sparse[pos]=sparse.get(pos,0)+count*f[j]
        theirs={(row,col):c for row,values in enumerate(op['sparse_rows']) for col,c in values}
        assert sparse==theirs
        matrix_entries+=len(keys)*len(targetkeys);nonzero_entries+=len(sparse)
        operator_summary.append({'root':[i,j],'shape':[len(targetkeys),len(keys)],
                                 'nonzero_entries':len(sparse),'all_entries_equal':True})
    diagonal=list(map(Fraction,z['restriction_factors']))
    scale=Fraction(factorial(a['s']),factorial(a['n']))**a['d']
    factors={x['source_column']:x for x in a['restriction_diagonal_entries']}
    image=[[Fraction(0)]*len(keys) for _ in range(h)]
    for rootcol,authorcol in enumerate(permutation):
        if authorcol not in factors:assert diagonal[rootcol]==0;continue
        entry=factors[authorcol];assert diagonal[rootcol]==scale*entry['factor']
        for c in range(h):
            image[c][rootcol]=scale*a['images_of_all_HW_basis_columns'][entry['target_row']][c]
            assert image[c][rootcol]==transported[c][rootcol]*diagonal[rootcol]
    ownimage=[[x*y for x,y in zip(row,diagonal)] for row in own]
    rank,_=en['rref_kernel'](ownimage+image,len(keys));assert rank==a['restriction_rank']
    z['second_comparison']={'source_basis_permutation':permutation,
       'all_six_positive_root_matrices':operator_summary,
       'entire_HW_spaces_equal':True,'whole_image_spaces_equal':True,
       'tensorial_over_differential_scale':str(scale)}
    cases.append(z)
    print(json.dumps({'case':a['name'],'HW':h,'restriction_rank':rank}),flush=True)

left={(tuple(p['alpha']),tuple(c['cycles'])):p['sign']*Fraction(c['term'])
      for p in ownw['alternant_terms'] for c in p['cycle_terms']}
right={(tuple(p['weight']),tuple(c['cycle_type'])):Fraction(p['signed_trace'],c['z_cycle_type'])
       for c in wc['character']['all_cycle_contributions'] for p in c['weyl_terms']}
assert len(left)==len(right)==1344 and left==right
assert sum(left.values())==wc['character']['multiplicity']==ownw['ambient_multiplicity']
series=[]
for c in wc['character']['all_cycle_contributions']:
    cycles=Counter(c['cycle_type']);expected=c['coefficient_array'];coef=[1]
    for k in range(1,len(expected)):
        val=sum(sum(length*mult for length,mult in cycles.items() if j%length==0)*coef[k-j]
                for j in range(1,k+1))
        assert val%k==0;coef.append(val//k)
    assert coef==expected
    series.append({'cycles':c['cycle_type'],'all_coefficients':coef})
assert ownw['values']['Npar_table']==[{'v':x['v'],'value':x['value']} for x in wc['witness']['Npar']['all_options']]
Trows={}
for j in (2,3,4):
    a=wc['witness']['T'][str(j)];m=wc['witness']['m'];h=a['h'];rows=[]
    for p in range(j-1):
        q=j-2-p
        for u in range(h):
            v=h-1-u;first=comb(m+p,p)*comb(5-j+u,u);second=comb(m+q,q)*comb(5-j+v,v)
            rows.append({'p':p,'q':q,'u':u,'v':v,'first':first,'second':second,'value':first+second-1})
    assert rows==a['all_options'] and min(x['value'] for x in rows)==ownw['values']['T_minimizers'][str(j)][0]
    Trows[str(j)]=rows
for root,name in [('H5_table','H5'),('H_tail_table','H_queue'),('H_border_table','H_plus'),('H_odd_table','H_odd')]:
    assert {int(k):v for k,v in ownw['values'][root].items()}=={a['q']:a['value'] for a in wc['witness']['thresholds'][name]['options']}
result={'started_at_utc':started,'finished_at_utc':datetime.now(timezone.utc).isoformat(),
 'status':'PASS','credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; effort not exposed',
 'all_seven_whole_HW_spaces':cases,'all_six_root_matrix_entries_compared':matrix_entries,
 'all_nonzero_root_matrix_entries_compared':nonzero_entries,
 'all_1344_signed_character_terms_equal':True,'all_56_complete_series_reconstructed':series,
 'all_150_parity_options_equal':True,'all_T_options_equal':Trows,'all_four_envelope_tables_equal':True,
 'ambient_multiplicity':ownw['ambient_multiplicity'],'permanent_multiplicity':'unknown',
 'exposure':'Written after root read complete FINAL19 and its programs. Reuses only older root definitions, not author19 code. Every source basis, six root matrices, HW span and naturally scaled image is reconstructed and compared; a targeted exposed audit, not blind discovery.',
 'helpers':[{'path':str(p),'sha256':sha256(p.read_bytes()).hexdigest()} for p in [old,geom,elim]],
 'inputs':[{'path':str(p),'sha256':sha256(p.read_bytes()).hexdigest()} for p in
           [P/'HIGHEST_WEIGHT_INITIAL.json',P/'CHARACTER_FILTERS_INITIAL.json',R/'GCT_ODD_BORDER_ROOT_CONTROLS_01.json']],
 'code':{'path':str(Path(__file__).resolve()),'sha256':sha256(Path(__file__).read_bytes()).hexdigest()},
 'central_admission':False,'strict_movement_added':0}
O.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');O.chmod(0o444)
print(json.dumps({'status':'PASS','matrix_entries':matrix_entries,'nonzero':nonzero_entries,'sha256':sha256(O.read_bytes()).hexdigest()},indent=2))
