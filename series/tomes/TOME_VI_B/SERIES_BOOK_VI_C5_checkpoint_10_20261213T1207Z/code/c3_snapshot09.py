#!/usr/bin/env python3
"""Freeze checkpoint 09 at its scheduled time, recording the actual live state."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,shutil
import fitz
B=Path(__file__).resolve().parents[1];ROOT=B.parent
DEST=ROOT.parent/'checkpoint_staging_c3_09'/ROOT.name
DUE=datetime(2026,12,12,12,3,51,tzinfo=timezone.utc)
now=lambda:datetime.now(timezone.utc).isoformat()
assert datetime.now(timezone.utc)>=DUE,'Not due; do not make a milestone checkpoint.'
assert not DEST.exists(),'Preserve the previous snapshot.'
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return list(csv.DictReader(p.open(),delimiter='\t'))
rows=read(B/'INVENTORY.tsv');source=[x for x in rows if x['source']=='index']
opened=lambda x:any(s in x['status'].lower() for s in ('open','partial'))
counts=dict(original=len(source),determinate=sum(bool(x['status'].strip()) and not opened(x) for x in source),open_or_partial=sum(opened(x) for x in source),pending=sum(not x['status'].strip() for x in source),numbered=sum(x['source'] not in ('index','idea') and x['printed_label']!='not printed' and bool(x['status']) for x in rows),ideas_placed=sum(x['source']=='idea' and bool(x['status'].strip()) for x in rows),ideas_total=sum(x['source']=='idea' for x in rows),findings=len(read(B/'SOURCE_FINDINGS.tsv')))
assert counts['original']==4623 and sum(counts[k] for k in ('determinate','open_or_partial','pending'))==4623
editions={}
for stem in ('TOME','TOME_WITH_HIS_TEXT'):
    p=B/(stem+'.pdf')
    with fitz.open(p) as d:pages=len(d)
    editions[stem]=dict(pages=pages,bytes=p.stat().st_size,sha256=sha(p))
accepted=[]
for prod in sorted((B/'records').glob('C3_PRODUCTION*')):
    if not (prod/'PROMOTION.json').exists() or not (prod/'RECORD_SHA256SUMS').exists():continue
    promotion=json.loads((prod/'PROMOTION.json').read_text())
    files={x['path']:x['sha256'] for x in promotion['files']}
    if all(files.get(stem+'.pdf')==v['sha256'] for stem,v in editions.items()):accepted.append((prod,promotion))
assert accepted,'Root editions must match a promoted and sealed production.'
prod,promotion=accepted[-1];build=promotion['build']
manifest=json.loads((B/'records/C3_RUNTIME/builds'/build/'SOURCE_MANIFEST.json').read_text())
changed=[x['path'] for x in manifest if not (B/x['path']).exists() or sha(B/x['path'])!=x['sha256']]
current_core={p.relative_to(B).as_posix() for p in (B/'chapters').glob('*.tex')}
new_core=sorted(current_core-{x['path'] for x in manifest});matching=not changed and not new_core
telegram=B/'records/C3_TELEGRAMS/CHECKPOINT09.json';assert telegram.exists(),'Read current telegram folders before the checkpoint.'
reviews=sorted((B/'records').glob('C3_REVIEW_*/REVIEW.json'));latest=reviews[-1];review=json.loads(latest.read_text())
assert review['review']==4 and datetime.fromisoformat(review['at_utc'])<DUE,'Checkpoint09 follows Review04 and precedes Review05.'
sphere_row=next(r for r in rows if r['row_id']=='B-01210'); sphere_status=sphere_row['status'].strip() or 'pending'

out=[
 '# SERIES_BOOK_VI_C3 — checkpoint 09\n\nINCOMPLETE. Scheduled checkpoint: 2026-12-12 12:03:51 UTC. Tome B remains active; Tome A has not been opened.\n',
 '## Current mathematical state\n\nThe original inventory has '+str(counts['determinate'])+' determinate, '+str(counts['open_or_partial'])+' open or partial, and '+str(counts['pending'])+' pending entries out of 4623. There are '+str(counts['numbered'])+' numbered statements and three separately registered open discussions; '+str(counts['ideas_placed'])+' of '+str(counts['ideas_total'])+' ideas are placed. The central findings register has '+str(counts['findings'])+' field-matched entries. Exact statuses, checked proofs and missing conditions are in INVENTORY.tsv and CHECK_EVENTS.tsv.\n',
 'The complete four-class classification of seven-morphism categories with the homotopy type of the three-sphere is integrated in chapters/seven_morphism_spheres.tex. Both original aliases B-01157 and B-01210 were admitted after the immutable statement-only FIRST, source comparison, full independent computation audit and root review. The composite B-01157 retains its complete parallel-pair, four-object sphere, non-retraction, minimum-order and classification scope, with all component proof labels. The classification is supported by an integral minimal-ideal argument, the exact multiplication tables and an exhaustive directed-category computation with a separate full-coverage implementation. The two computations use different labeled enumeration regimes; their canonical category sets and all relevant ranks agree. No whole-volume human check or proof-assistant certificate is asserted.\n',
 'Previous checked additions remain: Chapter 50 results 50.1–50.9 and their exact seven determinate/five open original aliases; Proposition 4.243 on finite computations and undecidability; the four-object sphere and corrected two-dimensional nerve truncation; and all nine individually reconciled FINMON packet03 aliases. The stronger open gates remain explicit.\n',
 'Six new Sweeney source findings are admitted. The v2 findings concern the unitization identity, the degree-two Tor index and the inverse witnesses belonging to the monoid. The v1 findings concern two editorial repetitions/spellings and the scalar dimensions of the displayed resolution matrix. Each finding has an exact version and locator, primary evidence, bounded repair and actual check scope in SOURCE_FINDINGS.tsv and the identical appendix. The v2 conventions needed by the classification are printed beside its argument. The matrix-caption correction leaves the displayed source and target modules unchanged and does not claim a new proof of the whole cited resolution. Earlier findings, including the ChapterXII retained sphere/truncation error, are preserved.\n',
 'FINMON reconciliation04 contains seven further literal source assertions and their bounded source-proof checks. Its initial printed-coverage decisions are all HOLD, with explicit missing components. Two fresh statement-only derivations work separately on the three algebraic and four categorical assertions. Their immutable FIRSTs, exposure receipts, later comparisons and any admission are distinguished by their actual dated records. A source proof, draft, or partial component is not treated as an admitted full assertion.\n',
 '## Current production\n\nAccepted pair: '+prod.name+'/'+build+'. Live core matches its frozen source: '+str(matching)+'. '+('The main editions include the current core; the accepted production record gives the actual complete visual and source-binding checks.' if matching else 'The changed/new core paths are recorded in the snapshot receipt. These PDFs are the accepted historical pair; later build and review work remains separately recorded and is not represented as a fresh accepted edition.')+'\n',
 '| Edition | Pages | Bytes | SHA256 |\n|---|---:|---:|---|\n'+'\n'.join('| '+k+' | '+str(v['pages'])+' | '+str(v['bytes'])+' | `'+v['sha256']+'` |' for k,v in editions.items())+'\n',
 'All previous diagnostic failures, exact repairs, frozen source manifests, final logs, every-page line metrics and actual image-review scopes remain in their records. Separate clean presentations of the immutable sphere FIRST and integrated candidate preserve the original first draft; their mathematical bodies and code are bound to exact hashes. Production08 distinguishes accepted checks from any work still pending at the cut. Only actual guarded promotion changes the root editions. The original completion checker remains unchanged, and an exit status alone is not the word complete.\n',
 '## Progress and continuation\n\nLatest formal review: '+str(review['review'])+' at '+review['at_utc']+'. Consecutive reviews without mathematical movement: '+str(review['no_movement_streak_after'])+'. Next review: '+review['next_review_due_utc']+'. Next scheduled checkpoint: 2026-12-12 12:48:51 UTC. Checkpoint09 is not a progress review; Review05 remains scheduled for 12:18:51 UTC.\n\nContinue the exact pending Tome B source rows and remaining mathematical gates. Integrate finished checked pieces promptly; preserve source polarity, undefined data and stronger open goals. The completion and two-consecutive-no-movement rules remain those of the operative prompt. Production, provenance and transfers do not count as mathematical movement.\n',
 '## Telegrams and restoration\n\nThe current telegram check is records/C3_TELEGRAMS/CHECKPOINT09.json. C2 messages001–009 remain taken in; any later message is handled in its exact receipt. The authoritative restoration base remains SERIES_BOOK_VI_C2_checkpoint_10.zip, SHA256 b5e6f63f3eb6eabbb5c21a879c8267f38c314402895c8f71e8c152d9db23fbb1. The original whole C2 checkpoint11 remains nonauthoritative without its original whole manifest; individually recovered candidates were checked before use.\n',
 '## Contents and transport\n\nAll current own text, proofs, drafts, tables, scripts, logs, checks, receipts, pending work and review evidence are included. Unchanged inputs, full third-party PDFs/text, external runtime and older checkpoint ZIPs are excluded. Superseded main-edition review media point to their verified earlier checkpoints; distinct proof companions and current review media are retained. Bounded primary image evidence for admitted findings is preserved. Temporary staging copies01–08 were removed only after re-verifying their retained original transport parts and whole hashes, in the exact resource-cleanup receipts; the original checkpoint parts and saved receipts remain intact.\n\nParts are at most 95MiB. The REASSEMBLY ZIP carries the original whole-file/part manifest and streaming helper. Verification must use that original manifest. The complete member manifest and exact omission reasons accompany the checkpoint record. This is a continuation checkpoint, not a finished tome.\n',
 'Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B.\n']
(ROOT/'SERIES_BOOK_VI_C3_checkpoint_09_out.md').write_text('\n'.join(out))
started=now();DEST.parent.mkdir(exist_ok=True)
shutil.copytree(ROOT,DEST,symlinks=True,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
finished=now()
receipt=dict(scheduled_at_utc=DUE.isoformat(),copy_started_at_utc=started,copy_finished_at_utc=finished,timing_deviation_seconds=(datetime.fromisoformat(started)-DUE).total_seconds(),source=str(ROOT),snapshot=str(DEST),independent_copy=True,accepted_production=prod.name,build=build,live_core_matches=matching,changed_core=changed,new_core=new_core,counts=counts,editions=editions,latest_review=str(latest.relative_to(B)),review_sha256=sha(latest),telegram_receipt_sha256=sha(telegram))
for base in (ROOT,DEST):(base/'records/C3_SNAPSHOT_09.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
