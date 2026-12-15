#!/usr/bin/env python3
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json
B=Path(__file__).resolve().parents[1];R=B/'records';seen={}
def bind(p):
 p=Path(p)
 if not p.is_absolute():
  candidates={q.resolve() for q in (B/p,B.parents[1]/p) if q.is_file()};assert len(candidates)==1;(p,)=candidates
 b=p.read_bytes();x={'path':str(p),'bytes':len(b),'sha256':sha256(b).hexdigest()}
 if str(p) in seen:assert seen[str(p)]==x
 seen[str(p)]=x;return x
def walk(x):
 if isinstance(x,dict):
  if all(k in x for k in ('path','bytes','sha256')):
   a=bind(x['path']);assert a['sha256']==x['sha256'] and a['bytes']==x['bytes'],x['path']
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
sources={
 'GCT_PADDED_FIRST_ROOT_PACKET_VERIFICATION_01.json':'12b19c7912867234e1ebeb5477ec270e311e0b45dc31ac085eb573941d01c812',
 'GCT14_SUPPLEMENT_POST_ROOT_VERIFICATION_01.json':'3797d227b82ff71a9b82cd96682ddb264fc0fb3653b5ec03f4f1b54e30100cba',
 'GCT15_PROGRAMS_ROOT_VERIFICATION_01.json':'b5c279327c768f55c0ed948a731cb5cb485be88f36a8396acf6feb437aebdc16',
 'GCT15_FINAL_PACKET_ROOT_VERIFICATION_01.json':'63cb268f8169b81064dc1c9df1656933adc547985fcc485df5ff20b4e896a03e',
 'GCT15_POST_ROOT_VERIFICATION_01.json':'61a80b60d8999c91afa9708eb8e0513cd58c34aa1514a4fbd31c583c7b630eed',
}
for name,digest in sources.items():
 p=R/name;assert bind(p)['sha256']==digest;d=json.loads(p.read_text());assert d['status']=='PASS';walk(d)
for name in ['GCT_ROOT_GATE_COMPARISON_10.md','GCT15_ROOT_PRIMARY_READING_01.json',
             'IKENMEYER_PROPAGATION_NORMALIZATION_01.md','GCT_GATE_DECISION_RECEIPT_09.json',
             'PICARD_CURVES_GATE_DECISION_RECEIPT_01.json','PICARD_HIGHER_GATE_DECISION_RECEIPT_01.json',
             'independent/GCT_PADDED_MULTI_SECANT_STATEMENT_ONLY_15.md',
             'independent/GCT_PADDED_MULTI_SECANT_STATEMENT_ONLY_15_SUPPLEMENT.md']:
 p=R/name;bind(p)
text=(R/'GCT_ROOT_GATE_COMPARISON_10.md').read_text()
assert 'en attente de clôture' not in text
assert text.count(r'\(')==text.count(r'\)') and text.count(r'\[')==text.count(r'\]')
for x in list(seen.values()):assert bind(x['path'])==x
record={'verified_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
 'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root','effort':'non exposé',
 'all_INITIAL_FINAL_supplement_and_actual_diffs_read':True,'all_three_POST_reports_fully_read_and_replayed':True,
 'decisive_primary_passages_read_at_declared_scopes':True,'CIM_seed_large_computation_rerun':False,
 'independence':'Second INITIAL from statement-only packets; FINAL before first new proofs and new root controls. Expected values supplied; no independent discovery. Root checks targeted, with earlier proof exposure declared.',
 'exact_terms_compared':5568,'new_gate_counts_as_one_movement':True,
 'earlier_nine_GCT_and_both_Picard_reductions_preserved':True,
 'permanent_multiplicities':'unknown','human_expert_review':'none recorded',
 'gate_ready_for_root_decision':True,'central_admission':False,
 'distinct_binding_count':len(seen),'bindings':sorted(seen.values(),key=lambda x:x['path'])}
p=R/'GCT_PADDED_ROOT_FINAL_VERIFICATION_10.json';assert not p.exists();p.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');p.chmod(0o444)
print(json.dumps({'status':'PASS','record':bind(p),'bindings':record['distinct_binding_count']},ensure_ascii=False,indent=2))
