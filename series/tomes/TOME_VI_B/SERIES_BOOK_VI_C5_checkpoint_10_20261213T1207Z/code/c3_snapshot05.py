#!/usr/bin/env python3
"""Freeze the fifth scheduled checkpoint; do not run before its due time."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,shutil
import fitz
B=Path(__file__).resolve().parents[1];ROOT=B.parent
DEST=ROOT.parent/'checkpoint_staging_c3_05'/ROOT.name
DUE=datetime(2026,12,12,9,3,51,tzinfo=timezone.utc)
now=lambda:datetime.now(timezone.utc).isoformat()
assert datetime.now(timezone.utc)>=DUE
assert not DEST.exists()
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return list(csv.DictReader(p.open(),delimiter='\t'))
rows=read(B/'INVENTORY.tsv');source=[x for x in rows if x['source']=='index']
def opened(x):return any(s in x['status'].lower() for s in ('open','partial'))
counts=dict(original=len(source),determinate=sum(bool(x['status'].strip()) and not opened(x) for x in source),open_or_partial=sum(opened(x) for x in source),pending=sum(not x['status'].strip() for x in source),numbered=len(read(B/'STATEMENT_STATUS.tsv'))-3,ideas_placed=sum(x['source']=='idea' and bool(x['status'].strip()) for x in rows),ideas_total=sum(x['source']=='idea' for x in rows),findings=len(read(B/'SOURCE_FINDINGS.tsv')))
assert counts['original']==4623 and sum(counts[k] for k in ('determinate','open_or_partial','pending'))==4623
editions={}
for stem in ('TOME','TOME_WITH_HIS_TEXT'):
 p=B/(stem+'.pdf')
 with fitz.open(p) as d:pages=len(d)
 editions[stem]=dict(pages=pages,bytes=p.stat().st_size,sha256=sha(p))
prod5=B/'records/C3_PRODUCTION05';accepted=(prod5/'PROMOTION.json').exists() and (prod5/'RECORD_SHA256SUMS').exists()
prod=prod5 if accepted else B/'records/C3_PRODUCTION04';promotion=json.loads((prod/'PROMOTION.json').read_text());build=promotion['build']
for stem,v in editions.items():assert v['sha256']==next(x['sha256'] for x in promotion['files'] if x['path']==stem+'.pdf')
manifest=json.loads((B/'records/C3_RUNTIME/builds'/build/'SOURCE_MANIFEST.json').read_text())
changed=[x['path'] for x in manifest if not (B/x['path']).exists() or sha(B/x['path'])!=x['sha256']]
current_core={p.relative_to(B).as_posix() for p in (B/'chapters').glob('*.tex')}
new_core=sorted(current_core-{x['path'] for x in manifest})
matching=not changed and not new_core
telegram=B/'records/C3_TELEGRAMS/CHECKPOINT05.json';assert telegram.exists(),'Read current telegram folders before the checkpoint.'
text=[
 '# SERIES_BOOK_VI_C3 — checkpoint 05\n\nINCOMPLETE. Scheduled checkpoint: 2026-12-12 09:03:51 UTC. Tome B remains active; Tome A has not been opened.\n',
 '## Mathematical state\n\nThe original inventory has '+str(counts['determinate'])+' determinate, '+str(counts['open_or_partial'])+' open or partial, and '+str(counts['pending'])+' pending entries, out of 4623. There are '+str(counts['numbered'])+' numbered statements and three separately registered open discussions; '+str(counts['ideas_placed'])+' of '+str(counts['ideas_total'])+' ideas are placed. The central source-findings register has '+str(counts['findings'])+' field-matched entries.\n',
 'Chapter49 is complete at its exact mathematical scope, with 24 numbered statements,20 original source decisions and the full placement of ideaT30. Its four separate statement-only first derivations, subsequent source comparisons, full root checks and single consolidated chapter gate are preserved. Component left exactness, the all-limit finite-value boundary, the ordered-injection counterexample, powerset and fibration limits, finite right zeros, minimal-orbit transport, the infinite DCC control and the componentwise finite-presheaf criterion are integrated. The source\'s author deletions and the scan8 fixed-point notation are retained accurately.\n',
 '## Current production\n\nAccepted pair: '+prod.name+'/'+build+'. Live core matches that frozen source: '+str(matching)+'. '+('' if matching else 'The changed/new core paths are recorded in the snapshot receipt; the accepted PDFs are not represented as a fresh build of later text.')+'\n',
 '| Edition | Pages | Bytes | SHA256 |\n|---|---:|---:|---|\n'+'\n'.join('| '+k+' | '+str(v['pages'])+' | '+str(v['bytes'])+' | `'+v['sha256']+'` |' for k,v in editions.items())+'\n',
 'Production records bind all final logs, every-page line metrics, exact actual-image scopes and standalone reviews. The historical minimal first PDF retains its measured overfull warnings; its separately reviewed final companion is clean. The original completion checker remains unchanged, and an exit code of zero is not treated as a complete verdict. Twelve bibliography annotations now point to their actual primary-read scopes; no missing year or publisher was invented.\n',
 '## Work in progress and continuation\n\nThe local-order, cancelled-diagram and collage tail has an exact six-row source audit. Its first source seal, author-acknowledged correction and transcription note are preserved separately; it introduces no new unacknowledged manuscript error. The source-exposed one-cone calculation retains a contribution from the original classifying space. The root then wrote a two-cone construction removing that contribution, with an ordinary-final extension having the second cohomology of a sphere. A new statement-only worker independently derived the same construction. Use the actual seals, comparisons and any admission receipt present in C3_158_TAIL_COORD and C3_TAIL_INDEPENDENT to determine its current integration status; an unadmitted draft is not a theorem of the current printed tome.\n',
 'Continue by integrating the finished tail at its exact source scope, retaining unresolved diagram definitions and distinguishing the cohomology-equality conclusion from a general sphere homotopy claim. Then continue the inventory queue and the named remaining gates. No work on Tome A precedes the unchanged completion gate printing complete.\n',
 'The first formal C3 review at08:18:51 recorded mathematical movement and a zero no-movement streak. The next hourly review is due09:18:51 UTC; the next scheduled checkpoint is09:48:51 UTC. New source decisions, integrated proofs and central check events count as movement; restoration, provenance, production and packaging do not.\n',
 '## Messages and restoration\n\nThe current checkpoint telegram check is records/C3_TELEGRAMS/CHECKPOINT05.json. C2 messages001--009 remain taken in; any new message is handled in that exact receipt. The verified restoration base is SERIES_BOOK_VI_C2_checkpoint_10.zip, SHA256 b5e6f63f3eb6eabbb5c21a879c8267f38c314402895c8f71e8c152d9db23fbb1. The incomplete original-manifest transport for C2checkpoint11 remains nonauthoritative; individually recovered candidates were checked before use.\n',
 '## Contents and transport\n\nAll current own text, proofs, drafts, tables, code, logs, receipts, pending packets and review evidence are included. Unchanged inputs, full third-party PDFs/text, external runtime and older checkpoint archives are excluded. Superseded main-edition media use pointers to their already verified checkpoints; distinct proof companions and current review media are retained. The complete member manifest and omission reasons are in records/C3_CHECKPOINT_05.\n\nParts are at most95MiB. The REASSEMBLY ZIP contains the original whole-file/part manifest and streaming helper. Reassemble and verify against that original manifest. This is a continuation checkpoint, not a finished tome.\n',
 'Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B. No human expert review or proof-assistant certificate is claimed.\n']
(ROOT/'SERIES_BOOK_VI_C3_checkpoint_05_out.md').write_text('\n'.join(text))
started=now();DEST.parent.mkdir(exist_ok=True)
shutil.copytree(ROOT,DEST,symlinks=True,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
finished=now()
receipt=dict(scheduled_at_utc=DUE.isoformat(),copy_started_at_utc=started,copy_finished_at_utc=finished,source=str(ROOT),snapshot=str(DEST),independent_copy=True,accepted_production=prod.name,build=build,live_core_matches=matching,changed_core=changed,new_core=new_core,counts=counts,editions=editions,telegram_receipt_sha256=sha(telegram))
for base in (ROOT,DEST):(base/'records/C3_SNAPSHOT_05.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
