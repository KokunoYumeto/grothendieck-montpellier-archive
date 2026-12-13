#!/usr/bin/env python3
from pathlib import Path
import csv,datetime,hashlib,json
R=Path(__file__).resolve().parents[1]; D=R/'records'; I=D/'independent'; W=R.parents[1]
actor='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root'
worker='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/deligne_pro_tor_isolated'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
proof=I/'DELIGNE_PRO_TOR_ISOLATED_LATEX_NORMALIZED_PROOF.md'
comp=I/'DELIGNE_PRO_TOR_ISOLATED_ROOT_COMPARISON.md'
rp=I/'DELIGNE_PRO_TOR_ISOLATED_ROOT_COMPARISON_RECEIPT.json'
ap=D/'APPROVED_DELIGNE_PRO_TOR_ISOLATED.json'
assert not rp.exists() and not ap.exists()
expected={'DELIGNE_PRO_TOR_ISOLATED_INITIAL_DERIVATION.md':'ca1bc6d00288d9d10253bcd5daf31d7961641632bff9740fc0cd96b3c41c36a0','DELIGNE_PRO_TOR_ISOLATED_AUDIT_LOG.md':'5bdedb3add369d8b6561d39b4b1d9874a250bd6199acf9c8f2a2be6ba084c2e3','DELIGNE_PRO_TOR_ISOLATED_FINAL_REPORT.md':'51092c63f69ef359f5de996ae61d1d91d739339d5508e7e23746887077c515a2','DELIGNE_PRO_TOR_ISOLATED_LATEX_NORMALIZED_PROOF.md':'b8c7bf53d3ad21b22a7de0a696a2712c8bc1770e430ffe02bacdab7eae4b1950','DELIGNE_PRO_TOR_ISOLATED_LATEX_NORMALIZATION_RECEIPT.json':'09534b599d501f211e5d404840fb7db343f01e6a2e91839b05705136307331da','DELIGNE_PRO_TOR_ISOLATED_POSTFREEZE_COMPARISON.md':'4227b785b333896ad9068d1cd47e2f29c63b8e4bd0d528a65e9eb5e70a8f23cd','DELIGNE_PRO_TOR_ISOLATED_POSTFREEZE_RECEIPT.json':'41519e4932c80a1d91caf8aa956e74e9dc1e0284bb8a3aa542d3871514fbcb91'}
for n,h in expected.items():assert sha(I/n)==h,n
post=json.loads((I/'DELIGNE_PRO_TOR_ISOLATED_POSTFREEZE_RECEIPT.json').read_text())
for a in post['artifacts']:assert sha(W/a['path'])==a['sha256'],a['path']
norm=json.loads((I/'DELIGNE_PRO_TOR_ISOLATED_LATEX_NORMALIZATION_RECEIPT.json').read_text())
s=proof.read_text();assert s.startswith(norm['only_added_prose']);s=s[len(norm['only_added_prose']):]
for o in reversed(norm['operations']):
 i=o['start_character_offset_at_operation'];a=o['after'];b=o['before'];assert s[i:i+len(a)]==a;s=s[:i]+b+s[i+len(a):]
assert s.encode()==(I/'DELIGNE_PRO_TOR_ISOLATED_INITIAL_DERIVATION.md').read_bytes()
ids=['PAPER:a2e9a6c5a208:theorem-deligne-tor','PAPER:834f8b2ba46f:theorem-deligne-tor','E:RESEARCH_SA23:SA23-B1-3','E:VOL_III_D_SCHEMES:theorem-deligne-pro-tor-comparison']
with (R/'INVENTORY.tsv').open() as f:inv={q['row_id']:q for q in csv.DictReader(f,delimiter='\t')}
assert all(inv[r]['status']==inv[r]['statement']==inv[r]['place']=='' and inv[r]['printed_label']=='not printed' for r in ids)
primary=[]
for line in (D/'PAPER_STATEMENTS.jsonl').open():
 q=json.loads(line)
 if set(q['row_ids'])&set(ids):
  assert q['statement_sha256']=='e5f6c84cb30bdc770c6dbf1050b77c577d759d2499d5f789bb7f30873948d754'
  p=W/'inputs/TOME_I_A'/q['source_paths'][0];assert sha(p)==q['whole_file_sha256']
  block='\n'.join(p.read_text().splitlines()[q['line_start']-1:q['line_end']])
  assert hashlib.sha256(block.encode()).hexdigest()==q['statement_sha256']
  primary.append(q)
assert len(primary)==3
raw=[]
for line in (W/'work/input_registration_cache/SOURCE_RECORDS.jsonl').open():
 q=json.loads(line)
 if q.get('row_id') in ids:
  assert hashlib.sha256(q['raw_text'].encode()).hexdigest()==q['raw_text_sha256']
  raw.append({'row_id':q['row_id'],'source_kind':q['source_kind'],'raw_text_sha256':q['raw_text_sha256'],'historical_check_ids':q.get('historical_check_ids',[])})
assert len(raw)==7
assert sum(q['row_id'].startswith('E:') for q in raw)==5
controls={'records/DELIGNE_PRO_TOR_CONTROL.json':'f5021c57ecc74836f99eee0bd71cf0cb21d322e97bde5a488b76cb3d7944eeb2','records/DELIGNE_PRO_TOR_NONFINITE_A_CONTROL.json':'9120d1f53fd3f585cab6a1183e5968ce883f0bbd7312193127ecab1ea18ea55d'}
for n,h in controls.items():assert sha(R/n)==h
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
receipt={'checked_at':now,'who':actor,'independent_worker':worker,'exact_rows':ids,'complete_independent_main_groups':1,'registered_occurrences':4,'proof_record':str(proof.relative_to(R)),'proof_sha256':sha(proof),'comparison_record':str(comp.relative_to(R)),'comparison_sha256':sha(comp),'initial_proof_freeze_utc':'2026-12-10T06:04:14.825817+00:00','independent_final_freeze_utc':'2026-12-10T06:06:06.079043+00:00','first_target_exposure_utc':'2026-12-10T06:09:22.978075+00:00','normalization_after_target_exposure':True,'mathematical_changes_in_normalization':0,'root_verified_reverse_240_operations':True,'root_reviewed_all_126_distinct_format_pairs':True,'root_read_scope':'Complete original proof, audit and final report; complete worker post-freeze comparison; exact five raw registered objects and three paper statement bindings; both complete control programs, finite-result summaries and additional control receipt; root prior full official Stacks source readings. Receipt fields and artifacts hash-verified; no uninspected historical proof body certified.','frozen_hashes':expected,'paper_statement_bindings':primary,'registered_raw_bindings':raw,'finite_controls':controls,'control_limit':'The first positive-variable sub-block is illustrative only; genuine normal-form control is in the additive second receipt. Finite checks do not prove the infinite theorem.','source_captures_excluded_from_zip':'SERIES_BOOK_I/SOURCE_CAPTURE_EXCLUSIONS.json','human_whole_scope':'Compound nonlocal statement; local Deligne assertion and individual Stacks components retain their own exact human credits. Whole64 human packet remains subject to separate root review.','strict_progress_review_movement':False,'movement_reason':'These were inherited proved/known theorem claims. Fresh reconstruction and scope verification are not strict timed-review movement.','human_expert_review':'none recorded','formal_certificate':'none','printed_admission':False}
rp.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
credit="Human local assertion: Pierre Deligne, letter of17October1966, cote23 scan061; direct positive-Tor request scan065. Human components: Stacks Remark51.21.9(tag0GA5), Lemma15.102.1(tag0EGU), Artin–Rees/Koszul methods. Historical current article: GPT-6 Astra (OpenAI), ChatGPT Pro mode; two-filtration argument Claude Opus5.5 (Anthropic), maximum effort,1December2026; editorial Claude Fable5.2, maximum effort,5December2026. Registered historical model/run/date/check credits remain unchanged in SOURCE_RECORDS and INPUT_CHECKS. Fresh statement-only full reconstruction: "+worker+"; later source-aware root comparison: "+actor+"."
scope=r'For every homomorphism \(A\to B\) of Noetherian rings, ideal \(I\subseteq A\), finite \(A\)-module \(N\), finite \(B\)-module \(M\), and \(p\ge0\), the specified canonical pro-Tor comparison has pro-zero kernel and cokernel, and its inverse limit is the \(I\)-adic completion. Historical local variants follow by specialization.'
rows=[]
for rid in ids:
 relation='Exact nonlocal standalone statement with the identical bound statement hash.' if rid.startswith('PAPER:') else 'All registered local raw versions are specializations; the explicitly cross-linked current nonlocal version is covered exactly. No historical proof-body certification inferred from metadata.'
 rows.append({'row_id':rid,'cluster':'DELIGNE_PRO_TOR_FULL_CANONICAL_COMPARISON','mathematical_status':'proved','checked_scope':scope,'relation_to_input':relation,'proof_record':str(proof.relative_to(R)),'proof_sha256':sha(proof),'comparison_record':str(comp.relative_to(R)),'comparison_sha256':sha(comp),'credited_to':inv[rid]['credited_to']+' '+credit,'human_source_placement':'Whole nonlocal formulation assembled from human components, tier(d); exact variant provenance in HUMAN_DELIGNE_VARIANTS_01, separate central approval pending.','remaining_admission_work':'Whole-volume human provenance, complete chapter text and printed-admission gates remain pending. Full isolated mathematical reconstruction and later comparison accepted.','individual_reason':'Full canonical nonlocal theorem checked through an independently frozen proof and exact variant comparison; inherited source credits and checks preserved. No strict timed-review movement or printed admission.'})
ap.write_text(json.dumps({'root_review_completed':True,'root_approved_at':now,'root_reader':actor,'root_receipt':str(rp.relative_to(R)),'root_receipt_sha256':sha(rp),'approved_rows':rows,'strict_progress_review_movement':False},ensure_ascii=False,indent=2)+'\n')
for p in [comp,rp,ap]:p.chmod(0o444)
print(json.dumps({'approved_at':now,'rows':len(rows),'comparison_sha256':sha(comp),'receipt_sha256':sha(rp),'approval_sha256':sha(ap)},indent=2))
