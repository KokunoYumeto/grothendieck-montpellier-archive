#!/usr/bin/env python3
"""Freeze the scheduled fourth checkpoint after all writers reach a boundary."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, shutil
import fitz

B = Path(__file__).resolve().parents[1]
ROOT = B.parent
DEST = ROOT.parent/'checkpoint_staging_c3_04'/ROOT.name
now = lambda: datetime.now(timezone.utc).isoformat()
assert datetime.now(timezone.utc) >= datetime(2026,12,12,8,18,51,tzinfo=timezone.utc)
assert not DEST.exists()
review = json.loads((B/'records/C3_REVIEW_01/REVIEW.json').read_text())
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
editions = {}
for stem in ('TOME','TOME_WITH_HIS_TEXT'):
    p=B/(stem+'.pdf')
    with fitz.open(p) as d: pages=len(d)
    editions[stem] = dict(pages=pages,bytes=p.stat().st_size,sha256=sha(p))
prod = B/'records/C3_PRODUCTION04'
accepted = (prod/'PROMOTION.json').exists() and (prod/'RECORD_SHA256SUMS').exists()
production = 'C3_PRODUCTION04, c3_production_10' if accepted else 'C3_PRODUCTION03, c3_production_05; Production 04 remains in progress'
counts=review['counts']
paragraphs=[
'# SERIES_BOOK_VI_C3 — checkpoint 04\n\nINCOMPLETE. Scheduled checkpoint at 2026-12-12 08:18:51 UTC. Tome B remains active; Tome A has not been opened.\n',
'## Mathematical state\n\nThe current original inventory has '+str(counts['determinate'])+' determinate entries, '+str(counts['open_or_partial'])+' open or partial entries, and '+str(counts['pending'])+' pending entries, out of 4623. There are 1750 numbered statements and three separately registered open discussions; 54 of 106 ideas are placed. Chapter 48 contains its full 26-statement proof sequence, with 19 original source decisions. The central source-findings register contains 30 atomic entries.\n',
'The first formal C3 review is recorded in TOME_VI_B/records/C3_REVIEW_01. It snapshots every row and every open gate, compares the source decisions against the verified restoration baseline, and records the central checks of still-pending rows. Mathematical movement is present; the no-movement streak remains zero. The next hourly review is due at 09:18:51 UTC. Restoration, source preparation, production and packaging are excluded from movement.\n',
'## Current production\n\nAccepted production: '+production+'. The PDF pair below is identified by its exact bytes. Production 04 retains the failed/interrupted builds and the accurate actual-image scopes; no unreviewed build is called accepted.\n',
'| Edition | Pages | Bytes | SHA256 |\n|---|---:|---:|---|\n'+'\n'.join('| '+k+' | '+str(v['pages'])+' | '+str(v['bytes'])+' | `'+v['sha256']+'` |' for k,v in editions.items())+'\n',
'The original tools/tome_done.py is unchanged. Its exact invocation and output are retained with the accepted production. An exit code of zero is not treated as a complete verdict. The inventory still has unresolved fields.\n',
'## Work in progress and continuation\n\nThe component, subset/fibration, and finite-Ore packets have fresh separately sealed first derivations, followed by exposed source comparisons. Root has read the complete first proofs and recorded their checks centrally. The combined 16-statement chapter preview compiles without critical TeX flags, but its final visual review, source/table integration and guarded admission are still outstanding. It is not counted as an admitted chapter. Continue immediately with that integration, retaining its original seals and the worker-specific primary-read scopes.\n',
'The source reading corrected a draft misinterpretation on scan 8: the displayed superscript denotes fixed points of an endomorphism. The formula is valid by preservation of equalizers. A separate exponential counterexample remains a control, not a purported error in that source. The subset comparison retains the source author\'s withdrawal of full faithfulness, and the finite category theorem retains simple connectivity of the full weakly initial subcategory.\n',
'Next, finish the least-principal-orbit and local-order arguments and formulate the collage/cofinal-extension tail precisely before deciding those pending entries. Continue the inventory queue and the named open gates. Do not start Tome A before the unchanged completion gate prints complete.\n',
'## Messages, provenance and restoration\n\nThe checkpoint telegram check found no C3 folder and no C2 message beyond 009. C2 messages 001–009 remain taken in. See records/C3_TELEGRAMS/CHECKPOINT04.json.\n\nThe independently verified base remains SERIES_BOOK_VI_C2_checkpoint_10.zip, SHA256 b5e6f63f3eb6eabbb5c21a879c8267f38c314402895c8f71e8c152d9db23fbb1. C2 checkpoint 11 was not accepted as a whole because its original whole-file manifest was unavailable; individually recovered candidates were checked before admission.\n',
'## Contents and transport\n\nThis checkpoint includes all current own text, proofs, drafts, tables, code, logs, receipts, pending packets and review evidence. Unchanged attachments, full third-party PDFs/text, external runtime and older checkpoint archives are excluded. Superseded main review images are represented only by pointers to their already verified checkpoints; all Production 04 review media are included here. The exact member manifest and omission reasons are inside records/C3_CHECKPOINT_04.\n\nTransport parts are at most 95 MiB. The companion REASSEMBLY ZIP contains the original part and whole-file manifest and the streaming helper. Reassemble and verify against that original manifest. The archive is a continuation checkpoint, not a finished tome.\n',
'Attribution: GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B. No human expert review or proof-assistant certificate is claimed.\n'
]
out=ROOT/'SERIES_BOOK_VI_C3_checkpoint_04_out.md'
out.write_text('\n'.join(paragraphs))
started=now()
DEST.parent.mkdir(exist_ok=True)
shutil.copytree(ROOT,DEST,symlinks=True,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
finished=now()
receipt=dict(scheduled_at_utc='2026-12-12T08:18:51+00:00',copy_started_at_utc=started,copy_finished_at_utc=finished,source=str(ROOT),snapshot=str(DEST),independent_copy=True,production=production,editions=editions)
for base in (ROOT,DEST):
    (base/'records/C3_SNAPSHOT_04.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
