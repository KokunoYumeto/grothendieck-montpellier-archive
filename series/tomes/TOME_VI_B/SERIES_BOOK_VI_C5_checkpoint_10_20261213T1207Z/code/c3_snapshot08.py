#!/usr/bin/env python3
"""Freeze checkpoint 08 at its scheduled time, recording the actual live state."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,shutil
import fitz
B=Path(__file__).resolve().parents[1];ROOT=B.parent
DEST=ROOT.parent/'checkpoint_staging_c3_08'/ROOT.name
DUE=datetime(2026,12,12,11,18,51,tzinfo=timezone.utc)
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
telegram=B/'records/C3_TELEGRAMS/CHECKPOINT08.json';assert telegram.exists(),'Read current telegram folders before the checkpoint.'
reviews=sorted((B/'records').glob('C3_REVIEW_*/REVIEW.json'));latest=reviews[-1];review=json.loads(latest.read_text())
assert review['review']==4 and datetime.fromisoformat(review['at_utc'])>=DUE,'Execute scheduled Review04 before checkpoint08.'
sphere_row=next(r for r in rows if r['row_id']=='B-01210'); sphere_status=sphere_row['status'].strip() or 'pending'

out=[
 '# SERIES_BOOK_VI_C3 — checkpoint 08\n\nINCOMPLETE. Scheduled checkpoint: 2026-12-12 11:18:51 UTC. Tome B remains active; Tome A has not been opened.\n',
 '## Current mathematical state\n\nThe original inventory has '+str(counts['determinate'])+' determinate, '+str(counts['open_or_partial'])+' open or partial, and '+str(counts['pending'])+' pending entries out of 4623. There are '+str(counts['numbered'])+' numbered statements and three separately registered open discussions; '+str(counts['ideas_placed'])+' of '+str(counts['ideas_total'])+' ideas are placed. The central findings register has '+str(counts['findings'])+' field-matched entries. Exact current statuses, checked proofs and missing conditions are in INVENTORY.tsv and CHECK_EVENTS.tsv.\n',
 'Chapter 50 now has nine formal results, 50.1–50.9. The added terminal-cone support cover, represented-element/common-predecessor test, simultaneous-square criterion and parallel-pair finality have complete printed proofs, two immutable statement-only derivations, subsequent comparisons and full root checks. Twelve original aliases received seven determinate and five open decisions at their exact source polarity and missing hypotheses. The five-object fourteen-arrow control separates quotient congruence from simultaneous strict equality. Earlier Chapter 49 results and the initial five Chapter 50 results remain at their recorded scopes.\n',
 'Proposition 4.243 gives effective fixed-degree integral homology, finite fundamental-group presentations, and undecidability of triviality even on connected finite posets. A fresh immutable first derivation and full comparison supply an explicit finite triangulated mapping-cylinder construction and the face-poset reduction. Adian’s exact imported theorem and Hatcher’s standard inputs retain precise human citations and bounded primary-reading receipts. The computation file was placed at the actual end of Chapter 4; previous numbers were retained.\n',
 'The retained slips on cote158 scans79 and84 are centrally registered as C3-SF-158-TAIL-001 and C3-SF-158-FINAL-001. C3-SF-XII-001 records the retained page15 first-homotopy/truncation error in the ChapterXII appendix, separately from the author’s earlier sphere/retraction correction and the later deleted sentence. The four-object sphere and the printed truncation paragraph give the exact local repair; no whole surrounding cofibration proof is claimed repaired. The TSV and appendix have identical field contents.\n',
 'Further FINMON source aliases are reconciled individually to existing printed proofs. Complete packet03 preserves its original nine-row candidate map; admitted rows and remaining candidates are distinguished by the live inventory and dated admission receipts. The exact four-class seven-arrow sphere row has current status: '+sphere_status+'. Checked examples and a retained-list filter alone do not establish exhaustive coverage. The complete bounded source-exposed reconciliation, central partial checks, fresh derivation work, and any subsequent sealed admission are distinguished in their dated records. No unsupported classification, new priority or human-review claim is made.\n',
 '## Current production\n\nAccepted pair: '+prod.name+'/'+build+'. Live core matches the frozen source: '+str(matching)+'. '+('' if matching else 'The changed/new core paths are recorded in the snapshot receipt. These PDFs are the accepted historical pair, not a claimed fresh build of later text.')+'\n',
 '| Edition | Pages | Bytes | SHA256 |\n|---|---:|---:|---|\n'+'\n'.join('| '+k+' | '+str(v['pages'])+' | '+str(v['bytes'])+' | `'+v['sha256']+'` |' for k,v in editions.items())+'\n',
 'Build13 and build14 failure evidence is preserved. The first stopped at whitespace-only lines inside a display; the second at an unescaped worker-identifier underscore in a LaTeX-valued finding field. The exact presentation repairs retain all mathematical content and all first seals. A focused syntax compile passed before build15. Current production records distinguish completed checks, pending images and any promotion. The diagnostic smoke PDF is not a reviewed standalone publication. The accepted production record gives the final pass sequence, logs, source and PDF hashes, every-page line metrics, actual image-review scope and historical standalone bindings. No whole-volume human proofread or proof-assistant certificate is asserted.\n',
 '## Progress and continuation\n\nLatest formal review: '+str(review['review'])+' at '+review['at_utc']+'. Consecutive reviews without mathematical movement: '+str(review['no_movement_streak_after'])+'. Next review: '+review['next_review_due_utc']+'. Next scheduled checkpoint: 2026-12-12 12:03:51 UTC. The review inventories every open and pending row and preserves the strongest actually proved gates. Review04 was executed immediately before this snapshot; its own record gives the next hourly review time.\n\nContinue the exact pending Tome B source rows and remaining mathematical gates. Integrate finished checked pieces promptly; preserve source polarity, undefined data and stronger open goals. The original completion checker remains unchanged. Production, provenance and transfers are not mathematical movement. Tome A remains governed by the unchanged completion/progress rules in the operative prompt.\n',
 '## Telegrams and restoration\n\nThe current telegram check is records/C3_TELEGRAMS/CHECKPOINT08.json. C2 messages001–009 remain taken in; any later message is handled in its exact receipt. The authoritative restoration base remains SERIES_BOOK_VI_C2_checkpoint_10.zip, SHA256 b5e6f63f3eb6eabbb5c21a879c8267f38c314402895c8f71e8c152d9db23fbb1. The original whole C2checkpoint11 remains nonauthoritative without its original whole manifest; individually recovered candidates were checked before use.\n',
 '## Contents and transport\n\nAll current own text, proofs, drafts, tables, scripts, logs, checks, receipts, pending work and review evidence are included. Unchanged inputs, full third-party PDFs/text, external runtime and older checkpoint ZIPs are excluded. Superseded main-edition review media point to their verified earlier checkpoints; distinct proof companions and current review media are retained. The bounded primary image evidence for the new ChapterXII finding is preserved. Temporary staging copies01–06 were removed only after re-verifying their retained original transport parts and whole hashes, in the two exact resource-cleanup receipts; the original checkpoint parts and saved receipts remain intact.\n\nParts are at most 95MiB. The REASSEMBLY ZIP carries the original whole-file/part manifest and streaming helper. Verification must use that original manifest. The complete member manifest and exact omission reasons accompany the checkpoint record. This is a continuation checkpoint, not a finished tome.\n',
 'Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B.\n']
(ROOT/'SERIES_BOOK_VI_C3_checkpoint_08_out.md').write_text('\n'.join(out))
started=now();DEST.parent.mkdir(exist_ok=True)
shutil.copytree(ROOT,DEST,symlinks=True,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
finished=now()
receipt=dict(scheduled_at_utc=DUE.isoformat(),copy_started_at_utc=started,copy_finished_at_utc=finished,timing_deviation_seconds=(datetime.fromisoformat(started)-DUE).total_seconds(),source=str(ROOT),snapshot=str(DEST),independent_copy=True,accepted_production=prod.name,build=build,live_core_matches=matching,changed_core=changed,new_core=new_core,counts=counts,editions=editions,latest_review=str(latest.relative_to(B)),review_sha256=sha(latest),telegram_receipt_sha256=sha(telegram))
for base in (ROOT,DEST):(base/'records/C3_SNAPSHOT_08.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
