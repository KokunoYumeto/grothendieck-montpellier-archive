#!/usr/bin/env python3
"""Freeze checkpoint 12 after its scheduled cut and actual writer-pause receipt.

Prepared copy: install unchanged in TOME_VI_B/code only after root authorization.
The preparation location is deliberately not executable as the installed script.
GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, shutil, os, subprocess, sys
import fitz

B = Path(__file__).resolve().parents[1]
assert B.name == 'TOME_VI_B' and Path(__file__).resolve().parent == B/'code', 'Install the reviewed script in TOME_VI_B/code before running it.'
ROOT = B.parent
P = B/'records/C3_REVIEW07_CP12_PREPARATION'
DUE = datetime(2026, 12, 12, 14, 18, 51, tzinfo=timezone.utc)
SOFT_PAUSE_DUE = datetime(2026, 12, 12, 14, 17, 45, tzinfo=timezone.utc)
PAUSE_DUE = datetime(2026, 12, 12, 14, 18, 30, tzinfo=timezone.utc)
NEXT_REVIEW = datetime(2026, 12, 12, 15, 18, 51, tzinfo=timezone.utc)
NEXT_CHECKPOINT = datetime(2026, 12, 12, 15, 3, 51, tzinfo=timezone.utc)

def now():
    return datetime.now(timezone.utc)

def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

def read(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))

def cell(value):
    return str(value).replace('|', '\\|').replace('\r', ' ').replace('\n', ' ')

assert now() >= DUE, 'Not due; do not make a milestone checkpoint.'
pause = P/'WRITERS_PAUSED.json'
assert pause.exists(), 'The root must record the actual writer pause before the snapshot.'
pause_receipt = json.loads(pause.read_text())
assert pause_receipt['all_active_writers_paused'] is True
assert datetime.fromisoformat(pause_receipt['scheduled_cut_utc']) == DUE
assert datetime.fromisoformat(pause_receipt['requested_pause_utc']) == PAUSE_DUE
assert datetime.fromisoformat(pause_receipt['soft_pause_utc']) == SOFT_PAUSE_DUE
pause_at = datetime.fromisoformat(pause_receipt['at_utc'])
assert pause_at.tzinfo is not None and pause_at <= now(), 'The pause time must be an actual timezone-aware past timestamp.'
expected_writers = set(pause_receipt['expected_active_writers'])
acknowledgments = pause_receipt['acknowledgments']
assert 'root' in expected_writers
assert len(acknowledgments) == len(expected_writers)
assert {item['worker'] for item in acknowledgments} == expected_writers
for item in acknowledgments:
    at = datetime.fromisoformat(item['actual_pause_utc'])
    assert at.tzinfo is not None and at <= pause_at
    assert item['evidence'].strip()
    assert item['owned_processes_running'] == []
    assert item['pending_file_writes'] is False

inventory = B/'INVENTORY.tsv'
rows = read(inventory)
source = [row for row in rows if row['source'] == 'index']
def opened(row):
    return any(term in row['status'].lower() for term in ('open', 'partial'))
numbered = [row for row in rows if row['source'] not in ('index', 'idea') and row['printed_label'] != 'not printed' and row['status'].strip()]
numbered_labels = {row['printed_label'] for row in numbered}
statement_status = B/'STATEMENT_STATUS.tsv'
registered_nonnumbered = [row for row in read(statement_status) if row['printed_label'] not in numbered_labels]
counts = dict(
    original=len(source),
    determinate=sum(bool(row['status'].strip()) and not opened(row) for row in source),
    open_or_partial=sum(opened(row) for row in source),
    pending=sum(not row['status'].strip() for row in source),
    numbered=len(numbered),
    separately_registered_nonnumbered=len(registered_nonnumbered),
    ideas_placed=sum(row['source'] == 'idea' and bool(row['status'].strip()) for row in rows),
    ideas_total=sum(row['source'] == 'idea' for row in rows),
    findings=len(read(B/'SOURCE_FINDINGS.tsv')),
)
assert sum(counts[key] for key in ('determinate', 'open_or_partial', 'pending')) == counts['original']
finmon_ids = ('B-01169', 'B-01172', 'B-01173', 'B-01174', 'B-01175', 'B-01176', 'B-01177')
by_id = {row['row_id']: row for row in rows}
finmon = [{key: by_id[row_id][key] for key in ('row_id', 'source_id', 'status', 'processing_state', 'place', 'printed_label', 'printed_components')} for row_id in finmon_ids]

editions = {}
for stem in ('TOME', 'TOME_WITH_HIS_TEXT'):
    path = B/(stem+'.pdf')
    with fitz.open(path) as document:
        pages = len(document)
    editions[stem] = dict(pages=pages, bytes=path.stat().st_size, sha256=sha(path))
accepted = []
for production in sorted((B/'records').glob('C3_PRODUCTION*')):
    if not (production/'PROMOTION.json').exists() or not (production/'RECORD_SHA256SUMS').exists():
        continue
    promotion = json.loads((production/'PROMOTION.json').read_text())
    files = {item['path']: item['sha256'] for item in promotion['files']}
    if all(files.get(stem+'.pdf') == values['sha256'] for stem, values in editions.items()):
        accepted.append((production, promotion))
assert accepted, 'Root editions must match a promoted and sealed production.'
production, promotion = accepted[-1]
build = promotion['build']
manifest_path = B/'records/C3_RUNTIME/builds'/build/'SOURCE_MANIFEST.json'
manifest = json.loads(manifest_path.read_text())
changed = [item['path'] for item in manifest if not (B/item['path']).exists() or sha(B/item['path']) != item['sha256']]
current_core = {path.relative_to(B).as_posix() for path in (B/'chapters').glob('*.tex')}
new_core = sorted(current_core-{item['path'] for item in manifest})
matching = not changed and not new_core
telegram = B/'records/C3_TELEGRAMS/CHECKPOINT12.json'
assert telegram.exists(), 'Read current telegram folders and preserve the actual CP12 receipt before the checkpoint.'
reviews = sorted((B/'records').glob('C3_REVIEW_*/REVIEW.json'))
assert reviews, 'A formal review receipt is required.'
latest = reviews[-1]
review = json.loads(latest.read_text())
assert review['review'] == 7 and DUE <= datetime.fromisoformat(review['at_utc']) <= now(), 'Review07 must run first at or after the joint due time.'
review_execution_path = P/'REVIEW_EXECUTION.json'
review_execution = json.loads(review_execution_path.read_text())
assert review_execution['exit_code'] == 0
assert review_execution['review_json_sha256'] == sha(latest)
assert review_execution['review_seal_sha256'] == sha(latest.parent/'RECORD_SHA256SUMS')
assert datetime.fromisoformat(review_execution['finished_at_utc']) <= now()
for item in json.loads((latest.parent/'INPUT_HASHES.json').read_text()):
    assert sha(B/item['path']) == item['sha256'], 'A reviewed input changed before CP12: '+item['path']
assert datetime.fromisoformat(review['next_review_due_utc']) == NEXT_REVIEW
assert review['current_tome'] == 'TOME_VI_B' and review['tome_a_opened'] is False

out = [
    '# SERIES_BOOK_VI_C3 — checkpoint 12\n\nINCOMPLETE. Scheduled checkpoint: 2026-12-12 14:18:51 UTC. Soft writer pause: 14:17:45 UTC; hard pause: 14:18:30 UTC. Review07 runs first on stable paused inputs. This subsequent cut is a continuation checkpoint and does not add another formal review or completion decision.\n',
    '## Current mathematical state\n\nThe original inventory has '+str(counts['determinate'])+' determinate, '+str(counts['open_or_partial'])+' open or partial, and '+str(counts['pending'])+' pending entries out of '+str(counts['original'])+'. There are '+str(counts['numbered'])+' numbered statements and '+str(counts['separately_registered_nonnumbered'])+' separately registered nonnumbered discussions; '+str(counts['ideas_placed'])+' of '+str(counts['ideas_total'])+' ideas are placed. The central findings register has '+str(counts['findings'])+' registered entries. These counts are read from the current tables at the cut. Exact assertions, statuses, proof checks and missing conditions remain in INVENTORY.tsv, CHECK_EVENTS.tsv and the component records.\n',
    '### Previously integrated FINMON B rows at the cut\n\nThe following seven original rows and their exact component labels are read afresh from INVENTORY.tsv. Their immutable FIRSTs, exposure receipts, source comparisons, audits, root reviews and any admission remain separate dated records. A source proof or partial component is not itself an admission of the complete original assertion.\n\n| Original row | Current status | Processing state | Registered components |\n|---|---|---|---|\n'+'\n'.join('| '+cell(row['row_id'])+' | '+cell(row['status'] or 'pending')+' | '+cell(row['processing_state'])+' | '+cell(row['printed_components'] or row['printed_label'])+' |' for row in finmon)+'\n',
    'Earlier checked additions, source findings, exact open gates and previously sealed derivations remain in their original records. No human review of the entire volume or proof-assistant certificate is asserted. Human source credit and AI manuscript provenance retain their separate fields and actual reading scopes.\n',
    '## Current production\n\nAccepted pair: '+production.name+'/'+build+'. Live core matches its frozen source: '+str(matching)+'. '+('The main editions include the current core; the accepted production record gives the actual visual and source-binding checks.' if matching else 'The changed and new source paths are recorded in the snapshot receipt. These PDFs are the accepted historical pair; later build or review work remains separately recorded and is not represented as a fresh accepted edition.')+'\n',
    '| Edition | Pages | Bytes | SHA256 |\n|---|---:|---:|---|\n'+'\n'.join('| '+stem+' | '+str(values['pages'])+' | '+str(values['bytes'])+' | `'+values['sha256']+'` |' for stem, values in editions.items())+'\n',
    'The accepted pair is identified at execution by matching both current PDF hashes against a promoted production with its seal manifest. Current page counts and byte counts are measured from those files. Prior diagnostic failures, exact repairs, frozen source manifests, final logs and actual review scopes are retained. Only an actual guarded promotion changes the accepted root editions; this snapshot creates no new production acceptance. The original completion checker remains the completion gate.\n',
    '## Progress and continuation\n\nLatest formal review: '+str(review['review'])+' at '+review['at_utc']+'. Consecutive reviews without mathematical movement: '+str(review['no_movement_streak_after'])+'. Next formal review: Review08 at '+review['next_review_due_utc']+'. Next scheduled checkpoint: '+NEXT_CHECKPOINT.isoformat()+'. Checkpoint12 includes the completed Review07; the checkpoint itself does not change its movement streak. Its recorded decision governs subsequent research, while Tome A remains unopened at this capture.\n\nFollow the actual Review07 decision: '+cell(review['decision'])+' Preserve source polarity, undefined data and stronger open goals. The completion and two-consecutive-no-movement rules remain those of the operative prompt. Production, provenance and transfers do not count as mathematical movement.\n',
    '## Timing, telegrams and restoration\n\nThe actual writer-pause receipt is records/C3_REVIEW07_CP12_PREPARATION/WRITERS_PAUSED.json, timestamp '+pause_receipt['at_utc']+'. The receipts record actual review start and finish, stream start and finish, and their separate deviations from the shared scheduled instant. The stream begins only after Review07 finishes; no earlier capture time is inferred. The current telegram check is records/C3_TELEGRAMS/CHECKPOINT12.json. Any later message is handled in its exact receipt. The authoritative restoration base remains SERIES_BOOK_VI_C2_checkpoint_10.zip, SHA256 b5e6f63f3eb6eabbb5c21a879c8267f38c314402895c8f71e8c152d9db23fbb1. The original whole C2 checkpoint11 remains nonauthoritative without its original whole manifest; individually recovered candidates were checked before use.\n',
    '## Contents and transport\n\nThe transport is to preserve all current own text, proofs, drafts, tables, scripts, logs, checks, receipts, pending work and review evidence. Unchanged inputs, full third-party PDFs and text, external runtime and older checkpoint ZIPs are excluded by the transport manifest. Superseded main-edition review media retain references to their verified earlier checkpoints; distinct proof companions and current review media are retained. Bounded primary image evidence for admitted findings is preserved. Earlier cleanup and transport receipts remain authoritative for their exact operations.\n\nParts are at most 95MiB. The REASSEMBLY ZIP carries the original whole-file and part manifest and streaming helper. Verification must use that original manifest. Member manifests, exact omission reasons and transport verification are separate receipts; the snapshot is not itself a transport-verification receipt. This is a continuation checkpoint, not a finished tome.\n',
    '## Resource-constrained capture\n\nThe current filesystem cannot safely hold another full duplicate tree. This checkpoint therefore streams the complete eligible live source into the original transport parts while every writer remains paused. There is no separate copied snapshot. The final transport is CRC-checked and every archived payload hash is checked against the still-paused source before any writer resumes. The post-stream receipt and wrapper completion are supplied with the reassembly helper. Earlier checkpoints and current mathematical content are unchanged by this capture method.\n',
    'Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B.\n',
]
(ROOT/'SERIES_BOOK_VI_C3_checkpoint_12_out.md').write_text('\n'.join(out))
started = now().isoformat()
# Hold all writers paused through the complete transport and payload comparison.
# This avoids the additional ~1.8 GB independent-tree copy; no deliverable is omitted for space.
usage = shutil.disk_usage(ROOT)
assert usage.free > 800*1024**2, 'Insufficient reserve for the streamed transport; keep writers paused and review storage.'
receipt = dict(
    checkpoint=12, scheduled_at_utc=DUE.isoformat(), soft_pause_utc=SOFT_PAUSE_DUE.isoformat(),
    requested_pause_utc=PAUSE_DUE.isoformat(), writers_paused_at_utc=pause_receipt['at_utc'],
    writer_pause_deviation_seconds=(pause_at-PAUSE_DUE).total_seconds(),
    acknowledged_active_writers=sorted(expected_writers), freeze_recorded_at_utc=started,
    timing_deviation_seconds=(datetime.fromisoformat(started)-DUE).total_seconds(),
    source=str(ROOT), snapshot=None, independent_copy=False,
    capture_method='Complete paused-live stream; all writers remain paused through ZIP CRC and payload/source hash checks.',
    accepted_production=production.name, build=build,
    promotion_sha256=sha(production/'PROMOTION.json'), production_seal_sha256=sha(production/'RECORD_SHA256SUMS'),
    source_manifest_sha256=sha(manifest_path), live_core_matches=matching, changed_core=changed, new_core=new_core,
    counts=counts, editions=editions, inventory_sha256=sha(inventory), statement_status_sha256=sha(statement_status),
    finmon_original_rows=finmon, separately_registered_nonnumbered_labels=[row['printed_label'] for row in registered_nonnumbered],
    latest_review=str(latest.relative_to(B)), review_sha256=sha(latest),
    preceding_review_execution_sha256=sha(review_execution_path), preceding_review_finished_at_utc=review_execution['finished_at_utc'],
    next_review_due_utc=NEXT_REVIEW.isoformat(), next_checkpoint_due_utc=NEXT_CHECKPOINT.isoformat(), checkpoint_is_formal_review=False,
    writer_pause_receipt_sha256=sha(pause), telegram_receipt_sha256=sha(telegram),
    disk_free_before_stream=usage.free,
    completion_receipt='TOME_VI_B/records/C3_REVIEW07_CP12_PREPARATION/STREAM_EXECUTION.json is written after transport and supplied with the reassembly helper.')
freeze_path=ROOT/'records/C3_SNAPSHOT_12.json'
assert not freeze_path.exists()
freeze_path.write_text(json.dumps(receipt,indent=2)+'\n')
archiver=B/'code/c3_checkpoint.py'
assert sha(archiver)=='e4b3b6fbbcb8aa02d73557aaeca59da64d390102ac07baea9978da0e51699f20'
env=dict(os.environ,C3_CHECKPOINT_SOURCE_ROOT=str(ROOT),C3_CHECKPOINT_DESTINATION=str(ROOT.parent/'deliveries_c3'))
run=subprocess.run([sys.executable,str(archiver),'12'],cwd=B,env=env,capture_output=True,text=True)
if run.returncode:
    failure=dict(at_utc=now().isoformat(),exit_code=run.returncode,stdout=run.stdout,stderr=run.stderr,
                 writers_must_remain_paused=True,partial_delivery_preserved=True)
    (P/'STREAM_FAILURE.json').write_text(json.dumps(failure,indent=2)+'\n')
    raise SystemExit('Stream failed; partial outputs preserved and writers remain paused.')
member_path=B/'records/C3_CHECKPOINT_12/MEMBERS.tsv'
member_rows=read(member_path)
for item in member_rows:
    path=ROOT/item['path']
    assert path.is_file() and path.stat().st_size==int(item['bytes']) and sha(path)==item['sha256'], 'Source changed during paused stream: '+item['path']
transport_path=ROOT.parent/'deliveries_c3/SERIES_BOOK_VI_C3_checkpoint_12_manifest.json'
transport=json.loads(transport_path.read_text())
assert transport['crc_verification']=='all members passed'
completion=dict(attribution='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B',
    checkpoint=12, started_at_utc=started, finished_at_utc=now().isoformat(), scheduled_at_utc=DUE.isoformat(),
    independent_copy=False, all_writers_held_paused=True, exit_code=run.returncode,
    payload_files_rehashed_against_paused_source=len(member_rows), payload_hashes_match=True,
    archive_sha256=transport['sha256'], archive_bytes=transport['bytes'], archive_entries=transport['entries'],
    original_transport_manifest_sha256=sha(transport_path), freeze_receipt_sha256=sha(freeze_path),
    stdout=run.stdout,stderr=run.stderr,disk_free_after=shutil.disk_usage(ROOT).free,
    note='This receipt and the wrapper completion are post-transport documents; root adds them to the reassembly helper before saving. No writer may resume before root collects this success.')
(P/'STREAM_EXECUTION.json').write_text(json.dumps(completion,indent=2)+'\n')
print(json.dumps({key:value for key,value in completion.items() if key not in ('stdout','stderr')},indent=2),flush=True)
