#!/usr/bin/env python3
"""Bind full comparison, sources, immutable histories, exact replay and strict witness."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import ast,difflib,json
B=Path(__file__).resolve().parents[1];R=B/'records';bindings=[];checks=[]
def bind(path,expected=None,size=None):
    p=Path(path);data=p.read_bytes();h=sha256(data).hexdigest()
    if expected is not None:assert h==expected,(str(p),h,expected)
    if size is not None:assert len(data)==size,(p,len(data),size)
    bindings.append({'path':str(p.resolve()),'bytes':len(data),'sha256':h});return data
def load(path,**kwargs):return json.loads(bind(path,**kwargs))
def check(name,condition):assert condition,name;checks.append({'check':name,'pass':True})
prior=load(R/'GCT_ODD_BORDER_ROOT_FINAL_VERIFICATION_13.json',expected='ab8cdf46fbcbba4dbf6ac417d45da699fbad13d98e8a57b5daa98329862a3ef5')
for item in prior['bindings']:bind(item['path'],item['sha256'],item['bytes'])
receipt13=load(R/'GCT_GATE_DECISION_RECEIPT_13.json',expected='be49b3e49648f142299b92ca6cb6199ac0062bcff14a1c243b51a75f7c562c13')
check('all thirteen previous GCT gates retained',receipt13['gct_gate_reductions_cumulative']==13)
replay=load(R/'GCT_CANONICAL_SQUARE_POST24_ROOT_REPLAY_01.json',expected='0a7f3c931ecf200dc764d3bf59f592233c82bbedbe1b04845c28e8a4f7f4ba46')
check('root actual unmodified program replays pass',replay['status']=='PASS' and len(replay['wrapper_executions'])==4 and replay['programs_executed_in_five_inner_runs']==5)
for item in replay['bindings']:bind(item['path'],item['sha256'],item['bytes'])
derived=R/'derived/GCT_CANONICAL_SQUARE_POST24_ROOT_REPLAY_01'
for item in replay['preserved_outputs']:bind(derived/item['path'],item['sha256'],item['bytes'])
check('all prior gels unchanged before and after replay',replay['all_four_prior_gels_unchanged_before_and_after'])
check('exposure correction applied only to derived copies',replay['derived_exposure_correction_applied'] and not replay['mathematical_changes'])

P=R/'independent/GCT_QUADRATIC_FOULKES_SECOND_REVIEW_24'
for name in ['INITIAL.seal.json','FINAL.seal.json','POST.seal.json']:
    bind(P/name)
initial=bind(P/'INITIAL/INITIAL_REPORT.md').decode();final=bind(P/'FINAL/FINAL_REPORT.md').decode()
diff=bind(P/'FINAL/INITIAL_TO_FINAL.diff').decode()
check('actual INITIAL to FINAL diff exact',diff==''.join(difflib.unified_diff(initial.splitlines(True),final.splitlines(True),fromfile='INITIAL/INITIAL_REPORT.md',tofile='FINAL/FINAL_REPORT.md')))
check('INITIAL general proof gap explicit','lacune' in initial and 'ni démontrée ni réfutée' in initial)
check('no mathematical FINAL correction in POST',len(bind(P/'POST/FINAL_MATHEMATICAL_CORRECTIONS.diff'))==0)
seal=load(R/'GCT_ROOT_GATE_COMPARISON_14.seal.json')
for key in ['draft','final','actual_diff']:
    item=seal[key];bind(item['path'],item['sha256'],item['bytes'])
a=Path(seal['draft']['path']).read_text();b=Path(seal['final']['path']).read_text()
check('root draft to final diff exact',Path(seal['actual_diff']['path']).read_text()==''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='records/drafts/GCT_CANONICAL_SQUARE_ROOT_COMPARISON_01_DRAFT.md',tofile='records/GCT_ROOT_GATE_COMPARISON_14.md')))
for left,right in [(r'\(',r'\)'),(r'\[',r'\]')]:check('balanced '+left+' '+right,b.count(left)==b.count(right))
check('no dollar delimiters or Unicode math stand-ins in new comparison',not any(x in b for x in ['$', '≤','≥','⊗','∈','ℂ','ℚ']))
source=load(R/'GCT_ROOT_SOURCE_READING_24_26.json',expected='4e0e99a56763edc461a0cd9438e05556f4dd365469cecac9d336a27843e06c61')
for row in source['sources']:
    item=row['binding'];bind(item['path'],item['sha256'],item['bytes'])
    if 'selected_text_binding' in row:
        item=row['selected_text_binding'];bind(item['path'],item['sha256'],item['bytes'])
check('source readings retain exact scope and mixed provenance','Mixed human/AI' in source['sources'][1]['provenance'] and source['source_texts_not_included_in_checkpoint'])

witness=load(R/'GCT_SQUARE_BOUND_ROOT_WITNESS_24.json',expected='85ba0093ec50dba395d776d4b625a6ef6446ed58754bbebc9af9d12b804a24dc')
check('all thirty-eight filters true',len(witness['checks'])==38 and all(witness['checks'].values()))
check('strict witness exactly supplied',witness['witness']=={'m':170,'n':250,'d':11,'lambda':[2510,200,20,20],'mu':[1630,200,20,20]})
v=witness['values'];check('strict improvement for actually admitted detector',v['old_threshold_minima']['odd']==355 and v['new_threshold_minima']['odd']==119 and 119<=250<355)
check('strict witness survives every old detector including pending stronger ones',all(250<x for x in v['old_threshold_minima'].values()))
check('ambient multiplicity positive but no permanent computation',witness['ambient_multiplicity']==4838381482620535147 and witness['ambient_multiplicity']>0)
canon=load(P/'POST/POST_CANONICAL_POWER_COMPARISON.json')
wc=load(P/'POST/POST_WITNESS_COMPARISON.json')
check('all maps, powers and dualities compared',len(canon['maps'])==8 and len(canon['polarizations'])==8 and len(canon['dualities'])==4)
check('all matrix entries covered',sum(x['all_positions_covered'] for x in canon['maps'])==984738 and sum(x['all_positions_covered'] for x in canon['polarizations'])==717)
check('all replay JSON compared',len(canon['replays'])==36 and all(x['all_other_fields_equal'] for x in canon['replays']))
check('all cyclotomic contributions and tables compared',len(wc['all_1344_cycle_term_comparisons'])==1344 and len(wc['all_24_alternant_terms'])==24 and wc['all_recomputed_values_and_tables']==v)
check('all independently recalculated named filters agree',wc['all_38_recomputed_checks']==witness['checks'])
check('separate witness predates result exposure',wc['all_contributions_equal_to_prior_independent_freeze'])
check('all old and new seed options pointwise monotone',all(x['threshold']<=y['threshold'] for name in v['rhos'] for x,y in zip(v['all_new_threshold_options'][name],v['all_old_threshold_options'][name])))
for p in [B/'code/verify_gct_canonical_square_post24_root_01.py',B/'code/finalize_gct_canonical_square_comparison_14.py',Path(__file__)]:
    ast.parse(bind(p).decode());check('Python parses '+p.name,True)
unique=list({x['path']:x for x in bindings}.values())
result={'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','gate_ready_for_root_decision':True,
 'distinct_binding_count':len(unique),'bindings':unique,'checks':checks,'named_checks':len(checks),
 'witness':witness['witness'],'ambient_multiplicity':witness['ambient_multiplicity'],'permanent_multiplicity':'unknown',
 'H_previous_admitted':355,'H_new_with_previous_detector':119,
 'exact_scope':'Known canonical square bound, fully reconstructed and checked after public source import, applied to all-copy determinant comparison; one strict gate improvement.',
 'uniform_proof_independence':'No independent re-proof credit for the uniform bound. INITIAL24 has a declared gap; FINAL24 imports and develops the public proof. Separate elementary proofs and witness computations retain their narrower chronology.',
 'root_proof_review':'Both root precomparisons; full INITIAL24 and FINAL24 plus actual generated diff; full POST24, source audit and all mathematical programs involved. Full root final comparison and genuine draft-final diff. Large data checked computationally.',
 'source_body_copies_excluded_from_deliverables':True,'human_review':'none recorded','lean_certificate':False,
 'only_one_proposed_strict_reduction':True,'pending_three_row_or_four_block_propositions_used_as_premises':False,
 'central_admission':False}
out=R/'GCT_CANONICAL_SQUARE_ROOT_FINAL_VERIFICATION_14.json';assert not out.exists()
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'path':str(out),'sha256':sha256(out.read_bytes()).hexdigest(),'bindings':len(unique),'checks':len(checks),'status':'PASS'}))
