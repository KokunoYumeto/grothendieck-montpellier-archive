#!/usr/bin/env python3
"""Bind the complete GCT investigation and verify its final exact comparisons."""
from pathlib import Path
from datetime import datetime,timezone
from fractions import Fraction
from math import prod
import json,hashlib,difflib,re,ast
B=Path(__file__).resolve().parents[1];R=B/'records';A=R/'independent/GCT_TRANSFER_RELATIONS_RESEARCH_51';P=A/'POST_01'
start=datetime.now(timezone.utc).isoformat();bound={};historical=[]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text())
def bind(p,h=None,n=None,oldmode=None):
 p=Path(p).resolve();key=str(p)
 if key not in bound:
  bound[key]={'path':key,'bytes':p.stat().st_size,'sha256':digest(p),'mode_observed':oct(p.stat().st_mode&0o777)}
 z=bound[key]
 if h is not None:assert z['sha256']==h,(p,z['sha256'],h)
 if n is not None:assert z['bytes']==n,(p,z['bytes'],n)
 if oldmode is not None and oldmode!=z['mode_observed']:historical.append({'path':key,'historical_mode':oldmode,'current_mode':z['mode_observed'],'bytes_identical':True})
 return z
def rowbind(row):return bind(row['path'],row['sha256'],row['bytes'],row.get('mode',row.get('mode_observed')))
sources=[
 ('GCT_PENDING_GELS_ROOT_VERIFICATION_32.json',['bindings']),
 ('GCT_SUPPORTING_GELS_ROOT_VERIFICATION_38.json',['bindings','linked_artifacts']),
 ('GCT_AUDIT37_ROOT_VERIFICATION_45.json',['bindings']),
 ('GCT_SOURCE35_REPLAY32_ROOT_VERIFICATION_42.json',['bindings']),
 ('GCT_EXTRA_HW33_ROOT_VERIFICATION_36.json',['manifest_bindings']),
 ('GCT_POST32_ROOT_VERIFICATION_52.json',['unique_file_bindings']),
 ('GCT_IDENTITY_ROOT_VERIFICATION_56.json',['bindings'])]
support=[]
for name,fields in sources:
 v=read(R/name);bind(R/name);assert str(v['status']).startswith('PASS')
 for k in fields:
  for row in v[k]:rowbind(row)
 if name=='GCT_EXTRA_HW33_ROOT_VERIFICATION_36.json':
  for k in ['manifest','seal','root_geometry_program','prior_root_character','program','data']:rowbind(v[k])
 support.append({'record':name,'sha256':digest(R/name),'bound_fields':fields,'status':v['status']})
v52=read(R/'GCT_POST32_ROOT_VERIFICATION_52.json');v56=read(R/'GCT_IDENTITY_ROOT_VERIFICATION_56.json')
assert v52['unique_file_binding_count']==192 and v52['post_payload_count']==87
assert v52['counts']=={'source_series_occurrences':43,'weight_record_occurrences':4159,'complements':23,'finite_witness_terms':1344,'small_cases':8,'post_new_small_cases':6,'finite_negative_terms':648,'named_checks':46,'parametric_options':54,'T_options':318,'threshold_options':63}
for row in v52['public_raw_bindings']:rowbind(row)
for name in ['GCT_AUDIT27_LATTICE_ROOT_REPLAY_32.json','GCT_AUDIT29_ROOT_FREEZE_RECHECK_38.json','GCT_ROOT32_LATE_READONLY_PROTECTION_50.json','GCT_CHARACTER_KERNEL_ROOT_PRECOMPARISON_32.md','GCT_CHARACTER_KERNEL_ROOT_COROLLARIES_32.md','GCT_CHARACTER_KERNEL_ROOT_WITNESS_32.json','GCT_CHARACTER_KERNEL_COMPLEMENT_ROOT_32.json','GCT_CHARACTER_KERNEL_SMALL_ROOT_32.json','GCT_CHARACTER_NEGATIVE_ROOT_CONTROLS_41.json','GCT_CHARACTER_KERNEL_ROOT_PRECOMPARISON_32.seal.json','GCT_CHARACTER_KERNEL_ROOT_COROLLARIES_32.md.seal.json']:
 bind(R/name)
v27=read(R/'GCT_AUDIT27_LATTICE_ROOT_REPLAY_32.json')
for z in v27['captures']:
 for k in ['original','copy']:bind(z[k],z['sha256'],z['bytes'])
assert v27['exit_code']==0
prior={p.name:digest(p) for p in R.glob('*_GATE_DECISION_RECEIPT_*.json')}
assert len(prior)==18
for name,h in prior.items():bind(R/name,h)
bind(R/'GCT_GATE_DECISION_RECEIPT_14.json','1a1c10ad664f4877976cda268e638d52c9045485d57d823428499ff64174ef72')
for name in ['GCT_ROOT_GATE_COMPARISON_14.md','GCT_CANONICAL_SQUARE_ROOT_FINAL_VERIFICATION_14.json']:bind(R/name)

# FINAL51 and POST51 are distinct generations, each checked against its own inventory.
gels=[]
for directory,prefix,count in [(A,'FINAL',29),(P,'POST',19)]:
 manifest=directory/f'{prefix}_MANIFEST_51.json';seal=directory/f'{prefix}_FREEZE_51.json';gel=directory/f'{prefix}_GEL_RECEIPT_51.json'
 m=read(manifest);s=read(seal);g=read(gel)
 assert len(m['payload_files'])==m['payload_count']==count
 for z in m['payload_files']:
  actual=bind(directory/z['path'],z['sha256'],z['bytes']);assert actual['mode_observed']==z['mode']=='0o444'
 bind(manifest,s['manifest_sha256']);bind(seal,g['seal_sha256']);bind(gel)
 assert g['manifest_sha256']==digest(manifest) and g['report_sha256']==s['report_sha256']
 for x in (manifest,seal,gel):assert x.stat().st_mode&0o777==0o444
 assert directory.stat().st_mode&0o777==0o555
 gels.append({'directory':str(directory),'payload_count':count,'manifest_sha256':digest(manifest),'seal_sha256':digest(seal),'frozen_at_utc':s['sealed_at_utc']})
for z in read(A/'FINAL_PRIMARY_AUDIT_51.json')['raw_files']:rowbind(z)
capture=read(P/'CAPTURE_RECEIPT_51_POST.json');assert capture['captured_before_semantic_reading'] and len(capture['files'])==9
for z in capture['files']:
 bind(z['source_path'],z['sha256'],z['bytes']);bind(z['capture_path'],z['sha256'],z['bytes'])

def apply_diff(original,patch):
 src=original.splitlines(True);lines=patch.splitlines(True);result=[];pos=0;i=2;hc=added=removed=0
 assert lines[0].startswith('--- ') and lines[1].startswith('+++ ')
 while i<len(lines):
  m=re.match(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',lines[i]);assert m,lines[i]
  a,ac,b,bc=map(int,(m[1],m[2] or 1,m[3],m[4] or 1));anchor=a-1 if ac else a
  result.extend(src[pos:anchor]);pos=anchor;i+=1;used=made=0;hc+=1
  while i<len(lines) and not lines[i].startswith('@@ '):
   tag=lines[i][0];body=lines[i][1:];assert tag in ' +-'
   if tag in ' -':assert src[pos]==body;pos+=1;used+=1
   if tag in ' +':result.append(body);made+=1
   added+=tag=='+';removed+=tag=='-';i+=1
  assert (used,made)==(ac,bc) and len(result)==b-1+bc
 result.extend(src[pos:]);return ''.join(result),{'hunks':hc,'added_lines':added,'removed_lines':removed}
replay=R/'derived/GCT_IDENTITY_ROOT_REPLAY_56'
diffs=[]
triples=[
 (A/'PRE_REPORT_51.md',A/'FINAL_REPORT_51.md',A/'PRE_TO_FINAL_51.diff'),
 (A/'PRE_CANDIDATE_OUTPUT_51.json',A/'FINAL_REPLAY_51/PRE_CANDIDATE_OUTPUT_51.json',A/'FINAL_REPLAY_51/PRE_OUTPUT_TO_FINAL_REPLAY.diff'),
 (A/'PRE_CANDIDATE_OUTPUT_51.json',replay/'PRE_CANDIDATE_OUTPUT_51.json',replay/'ORIGINAL_TO_ROOT_REPLAY.diff'),
 (A/'FINAL_REPLAY_51/PRE_CANDIDATE_OUTPUT_51.json',P/'CAPTURE_ROOT_55_56/records/derived/GCT_IDENTITY_ROOT_REPLAY_56/PRE_CANDIDATE_OUTPUT_51.json',P/'FINAL_REPLAY_TO_ROOT_REPLAY_56.diff'),
 (R/'drafts/GCT_CHARACTER_KERNEL_ROOT_COMPARISON_15_DRAFT.md',R/'GCT_ROOT_GATE_COMPARISON_15.md',R/'GCT_ROOT_GATE_COMPARISON_15_DRAFT_TO_FINAL.diff')]
for old,new,diff in triples:
 for f in [old,new,diff]:bind(f)
 patch=diff.read_text();lines=patch.splitlines()
 exact=''.join(difflib.unified_diff(old.read_text().splitlines(True),new.read_text().splitlines(True),fromfile=lines[0][4:],tofile=lines[1][4:]))
 assert exact==patch
 result,counts=apply_diff(old.read_text(),patch);assert result==new.read_text()
 diffs.append({'old':str(old),'new':str(new),'diff':str(diff),'sha256':digest(diff),'regenerated_and_applied':True,**counts})
def delta(a,b,p=''):
 assert type(a)==type(b),p
 if isinstance(a,dict):
  assert a.keys()==b.keys(),p
  return [z for k in a for z in delta(a[k],b[k],p+'.'+k if p else k)]
 if isinstance(a,list):
  assert len(a)==len(b),p
  return [z for i,(x,y) in enumerate(zip(a,b)) for z in delta(x,y,p+f'[{i}]')]
 return [] if a==b else [{'path':p,'before':a,'after':b}]
data=read(A/'PRE_CANDIDATE_OUTPUT_51.json');post=read(P/'POST_COMPARISON_OUTPUT_51.json');assert post['status']=='PASS'
replay_checks=[]
for folder in [A/'FINAL_REPLAY_51',replay]:
 bind(folder/'compute_candidate51.py',digest(A/'compute_candidate51.py'))
 changes=delta(data,read(folder/'PRE_CANDIDATE_OUTPUT_51.json'))
 assert {x['path'] for x in changes}=={'started_at_utc','finished_at_utc'}
 bind(folder/'PRE_CANDIDATE_OUTPUT_51.json');bind(folder/'stderr.log');bind(folder/'stdout.log')
 assert (folder/'stderr.log').read_bytes()==b''
 replay_checks.append({'folder':str(folder),'prior_actual_execution_only':True,'all_mathematical_fields_identical':True,'only_changes':changes})
assert read(A/'FINAL_REPLAY_RECEIPT_51.json')['returncode']==v56['authentic_unchanged_replay']['returncode']==0
for pk,dk,rk in [('recomputed_parameter_options','all_Npar_options','all_parameter_options'),('recomputed_T_options','all_T_options','all_T_options'),('recomputed_values','values','all_values'),('recomputed_threshold_options','all_threshold_options','all_threshold_options'),('threshold_minima','threshold_minima','threshold_minima')]:assert post[pk]==data[dk]==v56[rk]
assert post['individual_filters']==data['all_necessary_filter_and_strictness_checks'] and all(post['individual_filters'].values())
assert len(post['individual_filters'])==32
classes=data['full_character32']['all_30_cycle_class_contributions'];bridge=post['character_bridge_all_classes'];newton=v56['all_thirty_character_classes_by_Newton']
assert len(classes)==len(bridge)==len(newton)==30
for x,y,z in zip(classes,bridge,newton):
 assert x['cycle']==y['cycle']==z['cycle'] and x['centralizer']==y['centralizer']==z['centralizer']
 assert x['complete_series_through12']==y['common_complete_coefficients']==z['complete_by_Newton']
 assert x['signed_terms']==y['signed_Jacobi_Trudi_terms']
 assert x['trace']==y['trace']==z['trace']
 assert Fraction(x['weighted_contribution'])==Fraction(y['contribution'])==Fraction(z['contribution'])
 assert y['Newton_residuals']==[0]*12
assert sum(Fraction(z['contribution']) for z in bridge)==912
assert post['u100']==v56['exact_u100']==912 and post['u101']==v56['u101']==0 and post['tau11']==v56['tau11']==101
cert=data['ambient_positive_certificate'];vb=post['Vandermonde_termwise_bridge'];mb=post['affine_minor_termwise_bridge'];vi=mi=0
for size in (11,9,3):
 for x in cert['all_R_subset_terms'][str(size)]:
  y=vb[vi];vi+=1;assert (y['size'],y['subset'],y['common_determinant_and_product'],y['square'])==(size,x['subset'],x['Vandermonde'],x['square'])
for block in cert['all_covariance_minor_identity_terms']:
 for x in block['all_affine_minor_terms']:
  y=mb[mi];mi+=1;assert (y['k'],y['subset'],y['common_affine_minor_and_Vandermonde'],y['square'])==(block['k'],x['subset'],x['affine_minor'],x['square'])
assert vi==len(vb)==221 and mi==len(mb)==495
assert post['ambient_block_cap']==cert['per_block_cap']==55 and post['ambient_weight']==[202,11,4]
assert prod(post['factor_values'])==post['ambient_nonzero_evaluation']==cert['exact_nonzero_evaluation']>0
assert post['counts']==v56['counts']=={'parametric_options':70,'T_options':236,'threshold_options':63,'character_classes':30,'Vandermonde_subsets':221,'affine_minors':495}

# The first witness establishes strictness against the previously ADMITTED union.
w=read(R/'GCT_CHARACTER_KERNEL_ROOT_WITNESS_32.json');assert all(w['checks'].values()) and len(w['checks'])==46
assert w['witness']=={'m':54,'n':78,'d':11,'lambda':[699,53,53,53],'mu':[435,53,53,53]}
assert w['ambient_multiplicity']==7337250948354586 and [z['majorant'] for z in w['kernel_majorants']]==[39,0,0]
assert w['values']['threshold_minima']['odd']==100 and w['values']['threshold_minima']['character_kernel']==77
assert w['values']['threshold_minima']['four_block']==79 and 77<=78<100
assert min(77,(11-1)**2)==77
assert data['threshold_minima']['odd']==107 and data['threshold_minima']['full_character32']==101 and (11-1)**2==100

comparison=R/'GCT_ROOT_GATE_COMPARISON_15.md';seal=read(R/'GCT_ROOT_GATE_COMPARISON_15.seal.json')
bind(comparison,seal['final_sha256'],seal['bytes']);bind(R/'GCT_ROOT_GATE_COMPARISON_15.seal.json')
bind(R/'GCT_ROOT_GATE_COMPARISON_15_DRAFT_TO_FINAL.diff',seal['true_diff_sha256'])
for z in seal['source_drafts']:bind(z['path'],z['sha256'])
bind(B/'code/build_gct_comparison_15.py',seal['program_sha256']);bind(Path(__file__))
for file in [P/'compare_post51.py',A/'compute_candidate51.py',B/'code/build_gct_comparison_15.py']:ast.parse(file.read_text())
assert r'H_\dagger(d,\lambda)=\min\{H_*(d,\lambda),(d-1)^2\}' in comparison.read_text()
out=R/'GCT_CHARACTER_KERNEL_ROOT_FINAL_VERIFICATION_15.json';assert not out.exists()
record={'started_at_utc':start,'finished_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','gate_ready_for_root_decision':True,'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; root; effort not exposed','bindings':list(bound.values()),'distinct_binding_count':len(bound),'historical_mode_changes_preserved':historical,'supporting_verifications':support,'FINAL51_POST51_gels':gels,'five_true_diffs_regenerated_and_applied':diffs,'actual_prior_51_replays_checked':replay_checks,'all_51_options_and_character_terms_compared':True,'all_51_Vandermonde_and_affine_minor_terms_compared':True,'all_32_checks_pass':True,'witness':w['witness'],'H_previous_admitted':100,'H_intermediate_unadmitted':79,'H_new':77,'ambient_multiplicity':w['ambient_multiplicity'],'identity_witness':data['parameters'],'identity_H_old_admitted':107,'identity_H_character_candidate':101,'identity_H_new':100,'identity_ambient_lower_bound':1,'identity_ambient_exact_dimension_unknown':True,'permanent_multiplicity':'unknown','preserved_decision_receipts':prior,'one_combined_decision_only':True,'new_independent_uniform_reproof_credit':False,'human_expert_review':'none recorded','new_large_matrix_or_math_program_replay':False,'uniform_proofs_read_and_compared':True,'proof_scope':'All highest-weight copies under the finite block cap; character source is a sufficient majorant, not the actual kernel. Original outer degree retained. Identity is a known canonical consequence included in the same investigation.','public_attribution':'Conca–Herzog product-of-linear-ideals proof developed; Cauchy, Littlewood–Richardson, Weyl and finite-group character methods credited; Sra square bound and Sarkar stability carry declared primary provenance and dates.','central_admission':False,'strict_movement_added':0,'program_sha256':digest(Path(__file__))}
out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'status':'PASS','output':str(out),'sha256':digest(out),'bindings':len(bound),'true_diffs':len(diffs),'H_previous_admitted':100,'H_new':77,'identity_H_new':100,'finished_at_utc':record['finished_at_utc']},ensure_ascii=False))
