#!/usr/bin/env python3
"""Close the root comparison of both half-degree proof packets and POSTs."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,subprocess,sys,difflib

B=Path(__file__).resolve().parents[1];R=B/'records';verified={}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def bind(p):
 p=Path(p);return {'path':str(p),'bytes':p.stat().st_size,'sha256':sha(p)}
def check(x):
 p=Path(x['path'])
 if not p.is_absolute():
  candidates=[q.resolve() for q in (B/p,B.parents[1]/p) if q.is_file()]
  assert len(set(candidates))==1,(p,candidates)
  p=candidates[0]
 assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256'],p
 verified[str(p)]={'path':str(p),'bytes':p.stat().st_size,'sha256':sha(p)}
def walk(x):
 if isinstance(x,dict):
  if all(k in x for k in ('path','bytes','sha256')):check(x)
  for y in x.values():walk(y)
 elif isinstance(x,list):
  for y in x:walk(y)
sources=[
 ('GCT_SECANT_FIRST_ROOT_PACKET_VERIFICATION_01.json','c4cde465fa3ddf94b15e4d99b449167c44ac3fda1852607865da1aa3f630e766'),
 ('GCT_SECANT_SECOND_ROOT_PACKET_VERIFICATION_01.json','781dfc39e19e2b10c8c75b294d89e093b6d17a9fed030ccfa60abd648914ddbd'),
 ('GCT_SECANT_FIRST_ROOT_POST_VERIFICATION_01.json','58dd6eeae2e3aeaeff156e16b6ff03db5e1fe5297044f563ed5720eaab2f89e5'),
 ('GCT13_INITIAL_ROOT_CONTROLS_01.json','f0633dc553749a3b2dd4acc6e06539e0d0384eaf0fdb62e259c4d7573e25a0eb'),
 ('GCT13_ROOT_ETINGOF_PRIMARY_READING_01.json','99c9f26f95bc7041131cba2d2bc11e14330eaeda1feee17f3b9c4526e1a9bd82')]
for name,digest in sources:
 p=R/name;assert sha(p)==digest;check(bind(p));walk(json.loads(p.read_text()))
P=R/'independent/GCT_SECANT_AMPLIFICATION_SECOND_REVIEW_13/POST_COMPARISON_01'
freeze=P/'POST_FREEZE.json'
assert sha(freeze)=='6893e232807c1d8a97d8989d30395b5a3167bb467c2de38fe4e98f5e11a43128'
check(bind(freeze));walk(json.loads(freeze.read_text()))
for name in ('POST_VERIFICATION.json','COMPARISON_VERIFIED.json','HUMAN_SOURCE_CARDS.json','AI_EXPOSURE.json','COMPARISON_VERIFICATION_FIX.json'):
 p=P/name;check(bind(p));walk(json.loads(p.read_text()))
old=(P/'compare_exact.py').read_text().splitlines(keepends=True)
new=(P/'compare_exact_v2.py').read_text().splitlines(keepends=True)
assert ''.join(difflib.unified_diff(old,new,fromfile='compare_exact.py',tofile='compare_exact_v2.py'))==(P/'COMPARISON_VERIFICATION_FIX.diff').read_text()
replay=subprocess.run([sys.executable,str(P/'freeze_post.py'),'--verify'],check=True,capture_output=True,text=True)
replay=json.loads(replay.stdout);assert replay['status']=='PASS'
counts=replay['comparison_exact_replay']['counts']
assert counts['unsigned_root_fractions']==counts['own_first_signed_terms']==1344 and counts['jacobi_trudi_characters']==56
for p in [R/'GCT_ROOT_GATE_COMPARISON_09.md',R/'GCT_SECANT_AMPLIFICATION_ROOT_WITNESS_01.json',R/'independent/GCT_SECANT_AMPLIFICATION_STATEMENT_ONLY_13.md']:
 check(bind(p))
for x in list(verified.values()):check(x)
report={'verified_at_utc':datetime.now(timezone.utc).isoformat(),'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root','effort':'not exposed; not inferred','status':'PASS','both_POST_reports_read_by_root':True,'both_INITIAL_FINAL_and_diffs_read_by_root':True,'own_arithmetic_before_candidate_code_opening':True,'verified_artifacts':list(verified.values()),'distinct_binding_count':len(verified),'read_only_second_POST_replay':replay,'serialization_fix_diff_regenerated_exactly':True,'root_verifier_incident':'An initial attempt required every saved binding path to be absolute and stopped before any report or mutation. The resolver now accepts a uniquely existing path relative to the tome or workspace and still verifies exact bytes and SHA256.','precise_independence':'Second INITIAL reconstructed from statement-only packet, with earlier degree-ten and human-source exposure declared; first new candidate code and proof opened only after FINAL. Conclusions and numerical values were supplied. POST is source-aware comparison, not another independent proof.','primary_sources':'All decisive primary passages separately read by root at the exact locators in comparison09 and bound source receipts; not all recursive historical references reopened.','terminology_correction':'Second POST section5.3 uses an ambiguous French word for actual sums. Comparison09 explicitly retains algebraically closed characteristic-zero fields and makes no real-Waring-rank claim. Frozen POST unchanged.','scope':r'All copies with \(\ell(\lambda)\le4\), \(q\ge6\), \(n\ge B(q)\), \(0\le d\le2q\); all older filters retained.','permanent_multiplicity':'unknown; no positivity or nullity asserted','gate_ready_for_root_decision':True,'central_admission':False,'strict_movement_added':0,'human_expert_review':'none recorded','formal_geometry_certificate':False}
target=R/'GCT_SECANT_ROOT_FINAL_VERIFICATION_09.json'
with target.open('x') as f:json.dump(report,f,ensure_ascii=False,indent=2);f.write('\n')
target.chmod(0o444)
print(json.dumps({'status':'PASS','path':str(target),'sha256':sha(target),'distinct_bindings':len(verified),'counts':counts}))
