"""Apply the actual incoming correction without changing earlier review evidence."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
R=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
now=datetime.now(timezone.utc).isoformat()
source=R.parent/'incoming_telegram005.md'
review_path=R/'records/progress/REVIEW_03.json'
review=json.loads(review_path.read_text())
dest=R/'records/progress/REVIEW_03_TELEGRAM005_RECOUNT.json'
assert not dest.exists()
assert review['row_decisions_since_previous_review']==len(review['row_changes'])==93
assert len(review['new_admissions'])==1
rule=('Movement is any of: (a) an entry decided at its exact scope; '
      '(b) a chapter or section integrated; (c) an actual proof check for an undecided entry '
      'recorded in CHECK_EVENTS.tsv; (d) a main question proved to reduce to a strictly smaller gate. '
      'Provenance rows, gate answers, abstracts, builds and receipts do not count by themselves.')
record={'at':now,'message':'005','input_drive_id':'1eIQe9vBiHFuy0xsYP81dPtU4ZvRbjNc_',
 'saved_input_sha256':sha(source),'rule_applies_to_both_prompt_locations':rule,
 'original_review_sha256':sha(review_path),'review_originally_at':review['at'],
 'category_a_decided_entries':93,'category_b_integrated_chapters':1,
 'category_c_additional_undecided_entry_checks':[],
 'category_d_proved_strict_gate_reductions':[],
 'movement':True,'consecutive_reviews_without_movement':0,'decision':'continue',
 'next_formal_review_due':review['next_review_due'],
 'evidence_scope':'Same 93 exact row changes and Chapter 5 admission as the immutable original review. No new movement is inferred from reclassification or this receipt.'}
dest.write_text(json.dumps(record,indent=2)+'\n')
p=R/'records/TELEGRAM_RECEIPTS.json';old=json.loads(p.read_text())
assert not any(x['number']=='005' for x in old)
old.append({'number':'005','drive_id':record['input_drive_id'],'read_at':now,
 'saved_input_sha256':sha(source),
 'action':'Applied the unified four-part movement definition to both prompt locations and recounted REVIEW_03 in a separate immutable addendum. Movement and continue decision are unchanged; no old review is overwritten.'})
p.write_text(json.dumps(old,indent=2)+'\n')
for n in ['PROGRESS_LEDGER.md','TOME_PLAN.md']:
 p=R/n;s=p.read_text();assert '## Telegram 005' not in s
 p.write_text(s.rstrip()+'\n\n## Telegram 005, received '+now+'\n\n'+rule+'\n\n'
  'This definition governs both progress-review passages. The last formal review was recounted: '
  '93 exact entry decisions and one integrated chapter, with zero consecutive reviews without movement. '
  'No additional proof-check or gate-reduction credit is asserted. The original review is preserved; '
  'records/progress/REVIEW_03_TELEGRAM005_RECOUNT.json binds the recount. '
  'The next review remains due 2026-12-11 04:19:03 UTC.\n')
print(json.dumps(record,indent=2))
