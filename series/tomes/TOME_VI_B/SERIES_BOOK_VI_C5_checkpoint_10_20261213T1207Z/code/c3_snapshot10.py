#!/usr/bin/env python3
"""Freeze checkpoint 10 after its scheduled cut and actual writer-pause receipt.

Prepared copy: install unchanged in TOME_VI_B/code only after root authorization.
The preparation location is deliberately not executable as the installed script.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, shutil
import fitz

B = Path(__file__).resolve().parents[1]
assert B.name == 'TOME_VI_B' and Path(__file__).resolve().parent == B/'code', 'Install the reviewed script in TOME_VI_B/code before running it.'
ROOT = B.parent
P = B/'records/C3_CHECKPOINT10_PREPARATION'
DEST = ROOT.parent/'checkpoint_staging_c3_10'/ROOT.name
DUE = datetime(2026, 12, 12, 12, 48, 51, tzinfo=timezone.utc)
PAUSE_DUE = datetime(2026, 12, 12, 12, 48, 30, tzinfo=timezone.utc)
NEXT_REVIEW = datetime(2026, 12, 12, 13, 18, 51, tzinfo=timezone.utc)
NEXT_CHECKPOINT = datetime(2026, 12, 12, 13, 33, 51, tzinfo=timezone.utc)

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
assert not DEST.exists(), 'Preserve the previous snapshot.'
pause = P/'WRITERS_PAUSED.json'
assert pause.exists(), 'The root must record the actual writer pause before the snapshot.'
pause_receipt = json.loads(pause.read_text())
assert pause_receipt['all_active_writers_paused'] is True
assert datetime.fromisoformat(pause_receipt['scheduled_cut_utc']) == DUE
assert datetime.fromisoformat(pause_receipt['requested_pause_utc']) == PAUSE_DUE
pause_at = datetime.fromisoformat(pause_receipt['at_utc'])
assert pause_at.tzinfo is not None and pause_at <= now(), 'The pause time must be an actual timezone-aware past timestamp.'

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
telegram = B/'records/C3_TELEGRAMS/CHECKPOINT10.json'
assert telegram.exists(), 'Read current telegram folders and preserve the actual CP10 receipt before the checkpoint.'
reviews = sorted((B/'records').glob('C3_REVIEW_*/REVIEW.json'))
assert reviews, 'A formal review receipt is required.'
latest = reviews[-1]
review = json.loads(latest.read_text())
assert review['review'] == 5 and datetime.fromisoformat(review['at_utc']) < DUE, 'Checkpoint10 follows Review05 and is not Review06.'
assert datetime.fromisoformat(review['next_review_due_utc']) == NEXT_REVIEW
assert review['current_tome'] == 'TOME_VI_B' and review['tome_a_opened'] is False

out = [
    '# SERIES_BOOK_VI_C3 — checkpoint 10\n\nINCOMPLETE. Scheduled checkpoint: 2026-12-12 12:48:51 UTC. Requested writer pause: 12:48:30 UTC. This cut is a continuation checkpoint, not a formal review or a completion decision.\n',
    '## Current mathematical state\n\nThe original inventory has '+str(counts['determinate'])+' determinate, '+str(counts['open_or_partial'])+' open or partial, and '+str(counts['pending'])+' pending entries out of '+str(counts['original'])+'. There are '+str(counts['numbered'])+' numbered statements and '+str(counts['separately_registered_nonnumbered'])+' separately registered nonnumbered discussions; '+str(counts['ideas_placed'])+' of '+str(counts['ideas_total'])+' ideas are placed. The central findings register has '+str(counts['findings'])+' field-matched entries. These counts are read from the current tables at the cut. Exact assertions, statuses, proof checks and missing conditions remain in INVENTORY.tsv, CHECK_EVENTS.tsv and the component records.\n',
    '### FINMON reconciliation04 at the cut\n\nThe following seven original rows and their exact component labels are read afresh from INVENTORY.tsv. Their immutable FIRSTs, exposure receipts, source comparisons, audits, root reviews and any admission remain separate dated records. A source proof or partial component is not itself an admission of the complete original assertion.\n\n| Original row | Current status | Processing state | Registered components |\n|---|---|---|---|\n'+'\n'.join('| '+cell(row['row_id'])+' | '+cell(row['status'] or 'pending')+' | '+cell(row['processing_state'])+' | '+cell(row['printed_components'] or row['printed_label'])+' |' for row in finmon)+'\n',
    'Earlier checked additions, source findings, exact open gates and previously sealed derivations remain in their original records. No human review of the entire volume or proof-assistant certificate is asserted. Human source credit and AI manuscript provenance retain their separate fields and actual reading scopes.\n',
    '## Current production\n\nAccepted pair: '+production.name+'/'+build+'. Live core matches its frozen source: '+str(matching)+'. '+('The main editions include the current core; the accepted production record gives the actual visual and source-binding checks.' if matching else 'The changed and new source paths are recorded in the snapshot receipt. These PDFs are the accepted historical pair; later build or review work remains separately recorded and is not represented as a fresh accepted edition.')+'\n',
    '| Edition | Pages | Bytes | SHA256 |\n|---|---:|---:|---|\n'+'\n'.join('| '+stem+' | '+str(values['pages'])+' | '+str(values['bytes'])+' | `'+values['sha256']+'` |' for stem, values in editions.items())+'\n',
    'The accepted pair is identified at execution by matching both current PDF hashes against a promoted production with its seal manifest. Current page counts and byte counts are measured from those files. Prior diagnostic failures, exact repairs, frozen source manifests, final logs and actual review scopes are retained. Only an actual guarded promotion changes the accepted root editions; this snapshot creates no new production acceptance. The original completion checker remains the completion gate.\n',
    '## Progress and continuation\n\nLatest formal review: '+str(review['review'])+' at '+review['at_utc']+'. Consecutive reviews without mathematical movement: '+str(review['no_movement_streak_after'])+'. Next formal review: Review06 at '+review['next_review_due_utc']+'. Next scheduled checkpoint: '+NEXT_CHECKPOINT.isoformat()+'. Checkpoint10 is not a progress review and does not change the review counter or movement streak. The latest review records Tome B as active and Tome A as unopened.\n\nContinue the exact pending Tome B source rows and remaining mathematical gates. Integrate finished checked pieces with their actual evidence; preserve source polarity, undefined data and stronger open goals. The completion and two-consecutive-no-movement rules remain those of the operative prompt. Production, provenance and transfers do not count as mathematical movement.\n',
    '## Timing, telegrams and restoration\n\nThe actual writer-pause receipt is records/C3_CHECKPOINT10_PREPARATION/WRITERS_PAUSED.json, timestamp '+pause_receipt['at_utc']+'. The snapshot receipt records the actual copy start and finish and any deviation from the scheduled cut; no earlier actual cut is inferred. The current telegram check is records/C3_TELEGRAMS/CHECKPOINT10.json. Any later message is handled in its exact receipt. The authoritative restoration base remains SERIES_BOOK_VI_C2_checkpoint_10.zip, SHA256 b5e6f63f3eb6eabbb5c21a879c8267f38c314402895c8f71e8c152d9db23fbb1. The original whole C2 checkpoint11 remains nonauthoritative without its original whole manifest; individually recovered candidates were checked before use.\n',
    '## Contents and transport\n\nThe transport is to preserve all current own text, proofs, drafts, tables, scripts, logs, checks, receipts, pending work and review evidence. Unchanged inputs, full third-party PDFs and text, external runtime and older checkpoint ZIPs are excluded by the transport manifest. Superseded main-edition review media retain references to their verified earlier checkpoints; distinct proof companions and current review media are retained. Bounded primary image evidence for admitted findings is preserved. Earlier cleanup and transport receipts remain authoritative for their exact operations.\n\nParts are at most 95MiB. The REASSEMBLY ZIP carries the original whole-file and part manifest and streaming helper. Verification must use that original manifest. Member manifests, exact omission reasons and transport verification are separate receipts; the snapshot is not itself a transport-verification receipt. This is a continuation checkpoint, not a finished tome.\n',
    'Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B.\n',
]
(ROOT/'SERIES_BOOK_VI_C3_checkpoint_10_out.md').write_text('\n'.join(out))
started = now().isoformat()
DEST.parent.mkdir(exist_ok=True)
shutil.copytree(ROOT, DEST, symlinks=True, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
finished = now().isoformat()
receipt = dict(
    checkpoint=10,
    scheduled_at_utc=DUE.isoformat(),
    requested_pause_utc=PAUSE_DUE.isoformat(),
    writers_paused_at_utc=pause_receipt['at_utc'],
    writer_pause_deviation_seconds=(pause_at-PAUSE_DUE).total_seconds(),
    copy_started_at_utc=started,
    copy_finished_at_utc=finished,
    timing_deviation_seconds=(datetime.fromisoformat(started)-DUE).total_seconds(),
    source=str(ROOT), snapshot=str(DEST), independent_copy=True,
    accepted_production=production.name, build=build,
    promotion_sha256=sha(production/'PROMOTION.json'),
    production_seal_sha256=sha(production/'RECORD_SHA256SUMS'),
    source_manifest_sha256=sha(manifest_path),
    live_core_matches=matching, changed_core=changed, new_core=new_core,
    counts=counts, editions=editions,
    inventory_sha256=sha(inventory), statement_status_sha256=sha(statement_status),
    finmon_original_rows=finmon,
    separately_registered_nonnumbered_labels=[row['printed_label'] for row in registered_nonnumbered],
    latest_review=str(latest.relative_to(B)), review_sha256=sha(latest),
    next_review_due_utc=NEXT_REVIEW.isoformat(), next_checkpoint_due_utc=NEXT_CHECKPOINT.isoformat(), checkpoint_is_formal_review=False,
    writer_pause_receipt_sha256=sha(pause), telegram_receipt_sha256=sha(telegram),
)
for base in (ROOT, DEST):
    (base/'records/C3_SNAPSHOT_10.json').write_text(json.dumps(receipt, indent=2)+'\n')
print(json.dumps(receipt, indent=2))
