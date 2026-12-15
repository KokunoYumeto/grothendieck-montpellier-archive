#!/usr/bin/env python3
"""Verify frozen post-comparisons after root reading; no prior artifact changed."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

B=Path(__file__).resolve().parents[1];R=B/'records'
P=R/'independent/GCT_ALL_DEGREE_FRONTIER_REVIEW_10/POST_COMPARISON_01'
Q=R/'independent/GCT_NO_EQUATIONS_DEGREE_TEN_REVIEW_11'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
checked={}
def bind(x):
 p=Path(x['path']);p=p if p.is_absolute() else B/p
 assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256'],p
 checked[str(p)]={'path':str(p),'bytes':x['bytes'],'sha256':x['sha256']}
def walk(v):
 if isinstance(v,dict):
  if {'path','bytes','sha256'}<=v.keys():bind(v)
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
records=[P/'POST_MANIFEST.json',P/'POST.seal.json',Q/'POST_FREEZE.json',Q/'POST_COMPARISON_CHECKS.json',
 R/'GCT_DEGREE_TEN_FIRST_ROOT_PACKET_VERIFICATION_01.json',R/'GCT_DEGREE_TEN_SECOND_ROOT_PACKET_VERIFICATION_01.json']
for p in records:
 bind({'path':str(p),'bytes':p.stat().st_size,'sha256':sha(p)})
 walk(json.loads(p.read_text()))
code=(P/'compare_root_outputs.py').read_text()
marker="(HERE / 'ROOT_COMPARISON_OUTPUT.json').write_text"
assert code.count(marker)==1
ns={'__file__':str(P/'compare_root_outputs.py')}
exec(compile(code.split(marker,1)[0],str(P/'compare_root_outputs.py'),'exec'),ns)
observed=ns['result'];saved=json.loads((P/'ROOT_COMPARISON_OUTPUT.json').read_text())
def normalized(v):
 v=dict(v);v.pop('started_at_utc',None);v.pop('finished_at_utc',None)
 return json.loads(json.dumps(v))
assert normalized(observed)==normalized(saved)
q=json.loads((Q/'POST_COMPARISON_CHECKS.json').read_text())
assert q['result']=='PASS' and q['root_weight_coefficients_vs_own_direct_multisets']==24
assert q['root_cyclic_contributions_vs_own_formula']==264
assert q['first_reader_cycle_class_comparisons']==11
assert q['ambient_multiplicity']==276
for x in list(checked.values()):bind(x)
result={'verified_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
 'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root',
 'verified_artifacts':list(checked.values()),
 'post_reports_read_in_full':True,
 'first_post_mathematical_code_read_and_prefix_replayed':True,
 'first_post_all_saved_fields_equal_except_actual_times':True,
 'second_post_code_read':True,
 'second_post_code_not_replayed':'Root already independently replayed both original mathematical codes and compared all24 weights and11 class numerators; no new mathematical gap required another write-producing replay.',
 'all_prior_frozen_artifacts_unchanged':True,
 'primary_sources_read_by_root':['CIM2015 exact map and Theorem6(a), full computation argument','Ikenmeyer2015 Theorem1.3 and propagation proof','Landsberg2014 Sections2.2 and7, Proposition7.6 proof','Simis–Ulrich2000 Definition1.1, Proposition2.1, Theorems2.2–2.3, Proposition3.1(i) proof, Theorem4.4 and Corollary4.5','Kumar2011v1 first page and Remark5.5(d) pp.15–16; v2 gap caveat','Sidman–Sullivant2008 comultiplication and Section4'],
 'human_priority':'Secant bound belongs to Simis–Ulrich; determinant inclusion is stated by Landsberg. No priority claim for the assembled degree-ten consequence.',
 'Kumar_conditional_nonvanishing_imported':False,
 'AI_exposures':'Post-INITIAL search snippets retained in both dossiers and post-FINAL first-reader search; excluded from human provenance; no claim of unexposed FINAL.',
 'central_approval':False,'strict_movement_added':0}
target=R/'GCT_DEGREE_TEN_ROOT_POST_VERIFICATION_08.json'
with target.open('x') as f:json.dump(result,f,ensure_ascii=False,indent=2);f.write('\n')
target.chmod(0o444)
print(json.dumps({'status':'PASS','path':str(target),'sha256':sha(target),'bindings':len(checked)}))
