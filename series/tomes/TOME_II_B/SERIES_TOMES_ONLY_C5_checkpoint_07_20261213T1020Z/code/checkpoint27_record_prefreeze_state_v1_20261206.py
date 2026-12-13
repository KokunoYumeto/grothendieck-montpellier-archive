"""Record the actual accepted scope, current masters and next gate before CP27."""
from pathlib import Path
import csv,datetime,hashlib,json
R=Path(__file__).resolve().parents[1]
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def ident(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return {'path':str(p.relative_to(R)),'bytes':p.stat().st_size,'sha256':h.hexdigest()}
csv.field_size_limit(100000000);stamp=now()
application=json.loads((R/'records/CH04_GEOMETRIC_TELEGRAM004_MASTER_APPLICATION_V1_20261206/APPLICATION_RECEIPT.json').read_text())
assert application['status'].startswith('PASS_PUBLISHED')
checker=json.loads((R/'records/CH04_GEOMETRIC_TELEGRAM004_UNMODIFIED_CHECKER_V1_20261206/RECEIPT.json').read_text())
assert checker['exit_code']==0 and checker['last_line']=='complete'
assert (R/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
counts={}
for name,key,expected in [('INVENTORY.tsv','inventory',9776),('CHECK_EVENTS.tsv','check_events',18819),('LIBRARY_LINKS.tsv','library_links',149),('LITERATURE.tsv','literature',232)]:
 with (R/name).open(newline='') as f:counts[key]=sum(1 for _ in csv.DictReader(f,delimiter='\t'))
 assert counts[key]==expected
summary=('The geometric all-ample and real mixed statements IDX-07291/07292 are fully proved and printed, with all retained supplied methods, '
         'and the three required Telegram004 supplements IDX-05510/05531/05532 have complete proofs and checks. '
         'Both complete editions have530/535physical pages, stable auxiliary streams and actual review of47selected pages per edition; '
         'zero overflow above2pt, missing glyphs, vertical overflow or unresolved references. '
         'The scoped master transaction was actually published at'+application['actual_completed_utc']+'. '
         'It updates five existing rows, appends twelve explicit rows and49correctly labelled/type-qualified events, refreshes145old backlinks and adds465.39/.40. '
         'All8436original identities/order and all historical check prefixes remain. '
         'Chapters1–3 retain their prior admissions at their recorded scopes, with the three required supplements backfilled; Chapter4 remains the sole active forward chapter and is not admitted. '
         'The unmodified supplied checker returned complete at'+checker['completed_utc']+', a mechanical result only. REPORT remains INCOMPLETE.')
for name in ['REPORT.md','TOME_PLAN.md','PROGRESS_LEDGER.md']:
 with (R/name).open('a') as f:f.write('\n\n## Actual geometric/Telegram004 publication before checkpoint27 — '+stamp+'\n\n'+summary+'\n')
with (R/'PROGRESS_LEDGER.md').open('a') as f:f.write('\nReview33 already counted closure of these mathematical/public-proof gates. This later table publication, validation and packaging must not be counted again as new mathematical movement in review34. Review33 counter remains0; next scheduled review23:15UTC. The exact simultaneous IDX-07311 full ratio interval and finite closed-point prescription is the next selected main gate; statement-only planning is not movement.\n')
with (R/'OPEN_DECISIONS.md').open('a') as f:f.write('\n\n## Check-event vocabulary and bounded runtime layout — '+stamp+'\n\nThe prompt requires each new event to use a printed label and its actual check kind. The independently reviewed publication maps34descriptive staged kinds to the task vocabulary, retaining every original kind literally in provenance and every older event byte. Root-route-hinted Chapter3 derivations are targeted proof checks, not clean independent reproofs. All prior candidate packets remain.\n\nShared workspace free space fell below one temporary inventory copy during publication preparation. Only this task’s reusable tex4ht runtime subtree was copied to shared memory, fully byte/mode/link checked, and exposed at the same interface by symlink. The original final assertion compared a root symlink with a root directory and failed after the successful relocation; a separate physical-destination readback corrected that interface-only check. No attachment, checkpoint or deliverable was removed. Actual records retain both stages.\n')
draft=(R/'records/CHECKPOINT27_OUTGOING_STATE_DRAFT_V1_20261206.md').read_text()
draft=draft.replace('# TOME_II_B checkpoint27 outgoing telegram — prepublication draft','# TOME_II_B checkpoint27 outgoing telegram',1)
old='This draft will be followed by the actual table-application and archive-freeze state.'
new=('Actual scoped table publication completed at'+application['actual_completed_utc']+'. Current totals:9,776inventory rows,18,819check events,149library links and232literature rows. '
     'All8,436original source/index identities/order remain. The unmodified checker returned complete mechanically, without a mathematical completion claim. '
     'Thirty-four descriptive new event types were normalized to the prompt vocabulary, preserving their exact prior types in provenance; no inherited event was rewritten. '
     'The next selected gate is IDX-07311 in its full simultaneous ratio interval and finite point-prescription scope. The statement/exposure plan is retained and is not proof or movement.')
assert old in draft;draft=draft.replace(old,new)
out=R/'TOME_II_B_checkpoint_27_out.md';assert not out.exists();out.write_text(draft)
receipt={'actual_recorded_utc':stamp,'checkpoint':27,'counts':counts,'current_master_identities':[ident(R/name) for name in ['INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','LITERATURE.tsv','records/INVENTORY_AMENDMENTS.jsonl']],'current_pdfs':[ident(R/name) for name in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']],'mathematical_state':'INCOMPLETE; Chapter4 active and unadmitted','latest_review':33,'no_movement_counter':0,'next_review_utc':'2026-12-06T23:15:00+00:00','no_duplicate_movement_credit':True,'outgoing_message':ident(out),'archive_runtime_gates_not_yet_performed':True}
p=R/'records/CHECKPOINT27_ACTUAL_PREFREEZE_STATE_V1_20261206.json'
with p.open('x') as f:json.dump(receipt,f,indent=2);f.write('\n')
print(json.dumps(receipt,indent=2))
