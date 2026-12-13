"""Freeze the coordinator's concrete reviewed V2 decision; does not apply it."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,csv,re
r=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=r/'records/CH03_SCOPED_APPLICATION_MANIFEST_V2.json'
assert sha(manifest)=='4e7b9c52976aec46d47b1526d9856216e3666b343fe6ea68e2071d58d6ab832c'
program=r/'code/apply_ch03_scoped_packet.py'
assert sha(program)=='1465181794620b9e8959cf66ed91b2c7dcc5124e7189d6c5334fa4f611e52de9'
mapping=r/'records/CH03_SCOPED_APPLICATION_EVENT_BINDINGS_V2.tsv'
assert sha(mapping)=='3df952f480629bc5307fb7cfe0e2e8273390932b553391a8ddb9e8390e5bec19'
ideas=r/'records/CH03_SCOPED_APPLICATION_IDEA_STATUS_CORRECTIONS_V2.tsv'
assert sha(ideas)=='41e232dc28698bf0a9231aa86978912a68c8c1725868debc7bb2fc4c56835fbc'
events=list(csv.DictReader((r/'records/CH03_SCOPED_APPLICATION_NEW_EVENTS_V2.tsv').open(),delimiter='\t'))
labels=set(re.findall(r'\\newlabel\{([^}]+)\}',(r/'TOME.aux').read_text()))
assert len(events)==144 and all(e['statement_id'] in labels and 'TOME_II_B' in e['who'] for e in events)
approval={
 'approved_by':'/root',
 'approved_utc':datetime.now(timezone.utc).isoformat(),
 'decision':'approve concrete Chapter3 scoped placement and evidence imports',
 'manifest_sha256':sha(manifest),
 'safe_apply_program_sha256':sha(program),
 'global_proposals_remain_open':True,
 'authorization_message':'The user authorized complete autonomous construction and exact source/check reconciliation. Root approves only this hash-pinned V2 payload after the recorded mathematical, attribution, documentary, application-code, build/layout and event-binding reviews. No user confirmation is requested or needed.',
 'root_current_review':{
  'metadata':'All182 exact V1 current-field differences and14 full documentary reasons are accepted in CH03_ROOT_APPLICATION_METADATA_REVIEW.json; four further IDEA status/reason values were read in full and accepted here.',
  'event_mapping':'All144 primary/additional assignments and individual rationales were read. The initial1–72 display was truncated in35–44; those ten rows were retrieved separately. Rows73–108 and109–144 were read in bounded complete displays.',
  'semantic_audit':'Root read the complete V1 audit and V2 core verdict/identity/scope/read-limit sections and finalization limit. The repeated144 disposition objects and146 repeated anchor metadata objects in the large V2 audit were not all reread; root separately read the complete mapping, and the independent reviewer inspected every anchor context.',
  'source_and_proof_reviews':'The exact four mathematical-review receipts in the manifest and their frozen source/method comparisons remain authoritative; this approval adds no mathematical proof or source opening.',
  'program':'Final application code1–218 and the independent bounded code audit were reviewed; documented interruption-recovery limits are retained.',
  'v1_rejection':'V1 is not applied. The missing tome-identity and printed-label fields are corrected in V2 while original event history remains intact.'
 },
 'reviewed_v2_hashes':{
  str(mapping.relative_to(r)):sha(mapping),str(ideas.relative_to(r)):sha(ideas),
  'records/CH03_SCOPED_APPLICATION_V2_EVENT_SEMANTIC_AUDIT_2026-12-05.json':sha(r/'records/CH03_SCOPED_APPLICATION_V2_EVENT_SEMANTIC_AUDIT_2026-12-05.json')},
 'scope_limits':['Four global surface conclusions remain OPEN, with three unsuccessful strict main-theorem attempts and their exposed followups retained.','General K3 vanishing is not proved by its determinant equivalences; conditional Kuga–Satake constructions retain an actual-cycle premise.','137 amendments,275 additions,144 evidence imports and62 backlink placements only; original18335 event bytes and protected statement/source fields must be preserved.','This is master-record approval, not yet chapter admission or whole-book completion.'],
 'no_human_verification':True,
 'chapter_admission_performed':False
}
out=r/'records/CH03_ROOT_SCOPED_APPLICATION_APPROVAL_V2.json'
with out.open('x') as f:json.dump(approval,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'approval':str(out),'sha256':sha(out),'manifest_sha256':sha(manifest)},indent=2))
