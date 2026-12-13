#!/usr/bin/env python3
"""Freeze checkpoint 06 at its scheduled time, recording the actual live state."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,shutil
import fitz
B=Path(__file__).resolve().parents[1];ROOT=B.parent
DEST=ROOT.parent/'checkpoint_staging_c3_06'/ROOT.name
DUE=datetime(2026,12,12,9,48,51,tzinfo=timezone.utc)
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
telegram=B/'records/C3_TELEGRAMS/CHECKPOINT06.json';assert telegram.exists(),'Read current telegram folders before the checkpoint.'
reviews=sorted((B/'records').glob('C3_REVIEW_*/REVIEW.json'));latest=reviews[-1];review=json.loads(latest.read_text())
out=[
 '# SERIES_BOOK_VI_C3 — checkpoint 06\n\nINCOMPLETE. Scheduled checkpoint: 2026-12-12 09:48:51 UTC. Tome B remains active; Tome A has not been opened.\n',
 '## Current mathematical state\n\nThe original inventory has '+str(counts['determinate'])+' determinate, '+str(counts['open_or_partial'])+' open or partial, and '+str(counts['pending'])+' pending entries, out of 4623. There are '+str(counts['numbered'])+' numbered statements; '+str(counts['ideas_placed'])+' of '+str(counts['ideas_total'])+' ideas are placed. The central findings register has '+str(counts['findings'])+' field-matched entries. Exact current statuses, checked proofs and missing conditions are in INVENTORY.tsv and CHECK_EVENTS.tsv.\n',
 'Chapter 49 remains complete at its exact scope, with 24 formal statements and the component, subset, finite and minimal-orbit results. Chapter 50 is integrated with five proved formal statements: full principal downward supports, the canonical component action of a cone, the general two-copy formula, the two-source cohomology-equality theorem and its ordinary-initial dual. Its six original source rows retain three explicit open reconstructions. The second-source construction removes the old classifying-space summand, while finite controls preserve the difference between cohomology equality and a general sphere homotopy type. Two immutable statement-only first derivations, subsequent comparisons and the full root checks bind the exact scopes.\n',
 'The first four FINMON task-row reconciliations place the existing nonrealizability results for the specified Eilenberg–Mac Lane and loop spaces. Their original task polarity and historical exposed versus independent scopes are preserved. Further work since those admissions is included in the live inventory, dated admission receipts and pending packets; the current counts above are computed from that state. No new theorem is inferred merely from a source alias or a production receipt.\n',
 'Two further FINMON composite rows have also been reconciled to existing printed proofs: finite categorical types and the limitations of unpointed finite tests, with the connected finite-CW monoid clause restricted to its original full proposition. Their complete proof-reading and human-input scopes are in C3_FINMON_RECONCILIATION_02_ADMISSION.\n',
 'The next coherent Chapter 50 insertion is being checked: the terminal-cone support intersection, represented-element/common-predecessor test, simultaneous-square criterion and parallel-pair finality. Two new immutable statement-only first derivations have been read completely by root; five central proof-check events are recorded while these source rows still await printed admission. Exact candidate/source/first-proof records are under C3_158_FINAL_COORD, C3_158_FINAL_SOURCE, C3_COVER_INDEPENDENT and C3_COFILTERED_CRITERION_INDEPENDENT.\n',
 r'Two retained autograph slips were checked against enlarged primary images: scan 79 needs the arbitrary intersection object \(\widetilde x\) in place of the named vertex \(\widetilde\xi\), and the middle formula on scan 84 needs \(\mu\prime w\) in place of \(\mu w\). The four-object crown checks the first repair; the codomains and both surrounding occurrences check the second. They are separate from the author-acknowledged unfinished strictification step and carry no novelty claim. Their pending exact-field registration packets are included; the central register count above reports only actually admitted rows.'+'\n',
 '## Current production\n\nAccepted pair: '+prod.name+'/'+build+'. Live core matches the frozen source: '+str(matching)+'. '+('' if matching else 'The changed/new core paths are recorded in the snapshot receipt. These PDFs are the accepted historical pair, not a claimed fresh build of later text.')+'\n',
 '| Edition | Pages | Bytes | SHA256 |\n|---|---:|---:|---|\n'+'\n'.join('| '+k+' | '+str(v['pages'])+' | '+str(v['bytes'])+' | `'+v['sha256']+'` |' for k,v in editions.items())+'\n',
 'The exact final pass sequence, logs, source and PDF hashes, every-page line metrics, actual visual-review scope and standalone bindings are in the accepted production record. Historical diagnostics and first proofs retain their own qualifications. No whole-volume human proofread or proof-assistant certificate is asserted. The original completion checker remains unchanged.\n',
 '## Progress review and continuation\n\nLatest formal review: '+str(review['review'])+' at '+review['at_utc']+'. Consecutive reviews without mathematical movement: '+str(review['no_movement_streak_after'])+'. Next review: '+review['next_review_due_utc']+'. Next scheduled checkpoint: 2026-12-12 10:33:51 UTC. The review inventories every open and pending row and preserves the strongest actually proved gates.\n\nContinue the current Tome B inventory and the named remaining gates. Integrate finished checked pieces promptly, retain unresolved source definitions, and distinguish known human results from current constructions and source reconstructions. Production, provenance and packaging do not count as mathematical movement. Tome A remains governed by the unchanged completion/progress rules in the operative prompt.\n',
 '## Telegrams and restoration\n\nThe current telegram check is records/C3_TELEGRAMS/CHECKPOINT06.json. C2 messages 001–009 remain taken in; any later message is handled in the exact receipt. The authoritative restoration base remains SERIES_BOOK_VI_C2_checkpoint_10.zip, SHA256 b5e6f63f3eb6eabbb5c21a879c8267f38c314402895c8f71e8c152d9db23fbb1. The unmanifested original whole C2checkpoint11 is nonauthoritative; individually recovered candidates were checked before use.\n',
 '## Contents and transport\n\nAll current own text, proofs, drafts, tables, scripts, logs, checks, receipts, pending work and review evidence are included. Unchanged inputs, full third-party PDFs/text, external runtime and older checkpoint ZIPs are excluded. Superseded main-edition review media point to their verified earlier checkpoints; distinct proof companions and current review media are retained. The complete member manifest and exact omission reasons accompany the checkpoint record.\n\nParts are at most 95 MiB. The REASSEMBLY ZIP carries the original whole-file/part manifest and streaming helper. Verification must use that original manifest. This is a continuation checkpoint, not a finished tome.\n',
 'Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B.\n']
(ROOT/'SERIES_BOOK_VI_C3_checkpoint_06_out.md').write_text('\n'.join(out))
started=now();DEST.parent.mkdir(exist_ok=True)
shutil.copytree(ROOT,DEST,symlinks=True,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
finished=now()
receipt=dict(scheduled_at_utc=DUE.isoformat(),copy_started_at_utc=started,copy_finished_at_utc=finished,timing_deviation_seconds=(datetime.fromisoformat(started)-DUE).total_seconds(),source=str(ROOT),snapshot=str(DEST),independent_copy=True,accepted_production=prod.name,build=build,live_core_matches=matching,changed_core=changed,new_core=new_core,counts=counts,editions=editions,latest_review=str(latest.relative_to(B)),review_sha256=sha(latest),telegram_receipt_sha256=sha(telegram))
for base in (ROOT,DEST):(base/'records/C3_SNAPSHOT_06.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
