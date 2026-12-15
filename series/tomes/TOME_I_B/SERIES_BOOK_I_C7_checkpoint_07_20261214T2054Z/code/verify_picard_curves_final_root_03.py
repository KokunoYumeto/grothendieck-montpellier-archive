#!/usr/bin/env python3
"""Bind the read curve proofs, actual diffs, POST and human placement."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
ROOT=Path('/workspace/scratch/318630248380')
B=ROOT/'SERIES_BOOK_I/TOME_I_B';R=B/'records'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def binding(p):return dict(path=str(p),bytes=p.stat().st_size,sha256=sha(p))
seen={};counts={}
def check(q):
 p=Path(q['path']);p=p if p.is_absolute() else ROOT/p
 assert p.stat().st_size==q['bytes'] and sha(p)==q['sha256'],p
 seen[str(p)]=binding(p)
first=json.loads((R/'PICARD_CURVES_FIRST_RESEARCH_ROOT_VERIFICATION_02.json').read_text())
assert first['status']=='PASS'
counts['first_root_packet']=len(first['material_bindings_verified'])
for q in first['material_bindings_verified']:check(q)
second=R/'independent/PICARD_CURVE_CLOSEDNESS_SECOND_REVIEW'
for name in ['FINAL_FREEZE.json','POST_FREEZE.json']:
 j=json.loads((second/name).read_text());counts[name]=len(j['file_bindings'])
 for q in j['file_bindings']:check(q)
 check(binding(second/name))
approval=R/'APPROVED_HUMAN_PICARD_PLACEMENTS_09.json'
j=json.loads(approval.read_text());assert j['root_approval'] and len(j['human_placements'])==1
assert j['human_placements'][0]['human_tier']=='d'
for q in j['frozen_human_packet_bindings']:check(q)
for n in ['PICARD_CURVES_FIRST_RESEARCH_ROOT_VERIFICATION_02.json',
          'PICARD_CURVES_SECOND_ROOT_PACKET_VERIFICATION_02.json',
          'PICARD_CURVES_ROOT_READING_02.md','PICARD_CURVES_ROOT_PRIMARY_READING_02.json',
          'PICARD_CURVES_ROOT_PRIMARY_READING_03.json','APPROVED_HUMAN_PICARD_PLACEMENTS_09.json',
          'PICARD_HUMAN_APPROVAL_RECEIPT_09.json','PICARD_CURVES_ROOT_COMPARISON_03.md']:
 check(binding(R/n))
assert sha(second/'POST.md')=='97a709f842f0658eb427691801fb9d68b3c3f1583b180d8c32436783cae12b23'
assert sha(second/'POST_FREEZE.json')=='10f93cff317ccb3a15c5a911b8a44aa687f04bf024109044af0d236bfed8e12b'
post=json.loads((second/'POST_AI_EXPOSURE.json').read_text())
assert not post['dedicated_HIGHER_DIMENSION_path_opened'] and not post['root_comparison_03_opened']
report=dict(verified_at_utc=datetime.now(timezone.utc).isoformat(),
 credit='GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; SERIES_BOOK_I / TOME_I_B; effort not exposed',
 status='PASS',binding_counts_before_deduplication=counts,
 verified_artifacts=list(seen.values()),distinct_verified_artifacts=len(seen),
 complete_root_reads='First research and human placement/corrigendum; second INITIAL, FINAL, entire real diff, POST and exposure journals; decisive human proofs at the exact root receipts. Second packet code and both author verification programs read.',
 prior_exact_replays='First actual draft/diff applied; second actual diff regenerated and applied; second finite polynomial/matrix controls exactly replayed. Not formal geometric certificates.',
 independent_scope='Second A–D reconstruction before first candidate proof. Supplied conclusions, earlier Picard exposure and method hint declared. POST and root comparisons are source-aware.',
 no_new_mathematical_discrepancy_in_post=True,
 operative_limits=['All of the original higher-dimensional question is not solved.','Curve statement assumes the represented Picard and open numerical subspace of the supplied context.','Integral image is on the split trait.','Regular coverage is given, not asserted to exist.','Correction divisors are subtracted.','No historical priority or expert human verification claimed.'],
 proposed_movement='One complete curve-domain classification reduces the general inherited question; no separate movement for B,C,D.',
 central_admission=False)
p=R/'PICARD_CURVES_ROOT_FINAL_VERIFICATION_03.json'
with p.open('x') as f:json.dump(report,f,ensure_ascii=False,indent=2);f.write('\n')
p.chmod(0o444);(R/'PICARD_CURVES_ROOT_COMPARISON_03.md').chmod(0o444)
print(json.dumps(dict(status='PASS',receipt=str(p),sha256=sha(p),distinct_verified_artifacts=len(seen),binding_counts=counts)))
