"""Fresh root attestation after actual retention and all three writer pauses."""
from pathlib import Path
import datetime, hashlib, json, os, stat
R=Path(__file__).resolve().parents[1]
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def ident(name):
    p=R/name
    assert p.is_file() and not p.is_symlink()
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''): h.update(b)
    return {'path':name,'bytes':p.stat().st_size,'sha256':h.hexdigest(),'mode':stat.S_IMODE(p.stat().st_mode)}
masters=['INVENTORY.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv','LIBRARY_LINKS.tsv',
         'records/INVENTORY_AMENDMENTS.jsonl','records/INVENTORY_NEW_FINDINGS_CANDIDATES.tsv','NEW_FINDINGS.md']
pdfs=['TOME.pdf','TOME.aux','TOME_WITH_HIS_TEXT.pdf','TOME_WITH_HIS_TEXT.aux']
metadata=['REPORT.md','TOME_PLAN.md','PROGRESS_LEDGER.md','OPEN_DECISIONS.md','TOME_II_B_checkpoint_27_out.md']
checkname='records/CH04_SURFACE_FINAL_MECHANICAL_CHECK_V1_20261207/ACTUAL_CHECKER_RECEIPT.json'
assert ident(checkname)['sha256']=='4a0d13c37233edaff69cacc5ab8911ff55fbe97b1783c48f63f98374d73fa37b'
checker=json.loads((R/checkname).read_bytes())
current={n:ident(n) for n in masters+pdfs}
assert set(current)==set(checker['protected_files_before_and_after'])
for n,row in current.items():
    assert all(row[k]==checker['protected_files_before_and_after'][n][k] for k in ('bytes','sha256'))
assert (R/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
review='records/CHECKPOINT27_ROOT_SOURCE_REVIEW_V31_20261207.json'
assert json.loads((R/review).read_bytes())['approved_for_execution'] is True
state={
 'checkpoint':27,'authorized_by':'root','created_utc':now(),
 'root_work_complete_for_checkpoint':True,
 'current_master_identities':[current[n] for n in masters],
 'current_pdfs':[current[n] for n in pdfs],
 'final_metadata_identities':[ident(n) for n in metadata],
 'actual_pause_acknowledgements':[
   {'worker':'ch04_s1_plan_reconstruction_v4','packet_frozen_and_writes_paused_utc':'2026-12-07T01:08:56.555108+00:00'},
   {'worker':'ch04_quaternionic_clean_second','packet_frozen_and_writes_paused_utc':'2026-12-07T01:09:15.045374+00:00'},
   {'worker':'ch04_pointed_fibration_fresh_reproof','packet_frozen_and_writes_paused_utc':'2026-12-07T01:09:07.134769+00:00'}],
 'root_attestation':'All current mathematical work, public candidate, unapplied metadata proposal, software proposals and separate reviews are retained. The final eleven protected identities were reread here and match the actual completed unchanged checker. After this state and the root-invoked freeze, root pauses all canonical and owned staging writes through the archive gates except the explicitly declared preparer index and external runtime outputs.',
 'retention_receipts':[
    ident('records/CHECKPOINT27_V31_REVIEWED_SOURCE_INSTALLATION_V1_20261207.json'),
    ident('records/CH04_POINTED_FIBRATION_PUBLIC_CANDIDATE_V1_20261207/ROOT_RETENTION_AND_PUBLIC_TEXT_REVIEW.json')],
 'source_review':ident(review),'last_mechanical_check':ident(checkname),
 'scope':'Checkpoint state only; no mathematical completion, Chapter4 admission, successful packaging, fit or cold replay is inferred.',
 'pointed_public_candidate_status':'Root proof-content review accepted; candidate and exact unapplied metadata proposal retained; canonical public installation and its publication gates remain pending.',
 'latest_actual_progress_review':35,'consecutive_no_movement_at_review35':0,
 'next_nominal_review_utc':'2026-12-07T01:15:00Z',
 'mathematical_status':'INCOMPLETE; Chapter4 remains the sole active forward chapter and is unadmitted.'
}
p=R/'records/CHECKPOINT27_FINAL_ROOT_STATE_V31_20261207.json'
with p.open('x') as f:
    json.dump(state,f,indent=2); f.write('\n'); f.flush(); os.fsync(f.fileno())
print(json.dumps({'actual_completed_utc':now(),'state':ident(p.relative_to(R).as_posix()),'protected_files':len(current)},indent=2))
