"""Eighth scheduled substantive review; every master row retained."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json
R=Path(__file__).resolve().parents[1]
now=datetime.now(timezone.utc)
assert now>=datetime(2026,12,5,21,15,tzinfo=timezone.utc)
target=R/'records/PROGRESS_REVIEW_08.json'; assert not target.exists()
csv.field_size_limit(10**8)
rows=list(csv.DictReader((R/'INVENTORY.tsv').open(),delimiter='\t'))
old={r['row_id']:r for r in csv.DictReader((R/'records/PROGRESS_REVIEW_07_ALL_ROWS.tsv').open(),delimiter='\t')}
fields=['row_id','source','source_id','kind','status','place','printed_label','reason']
changes=[r['row_id'] for r in rows if r['row_id'] in old and any(r[k]!=old[r['row_id']][k] for k in fields)]
mathchanges=[r['row_id'] for r in rows if r['row_id'] in old and any(r[k]!=old[r['row_id']][k] for k in ['status','place','printed_label'])]
new=[r['row_id'] for r in rows if r['row_id'] not in old]
out=R/'records/PROGRESS_REVIEW_08_ALL_ROWS.tsv';assert not out.exists()
with out.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows({k:r[k] for k in fields} for r in rows)
paths=['records/CH03_BLIND_KS_SUPPLEMENT_ROOT_COMPARISON.json',
 'records/CH03_KS_SATURATION_ROOT_INTEGRATION.json',
 'records/CH03_KS_COVER_SPREAD_ROOT_REVIEW.json',
 'records/CH03_BLIND_KS_GEOMETRIC_INTEGRATION.json',
 'records/CH03_BLIND_SURFACE_PRIMARY_AUDIT_ROOT_READ.json',
 'records/CH03_EDITORIAL_INTEGRATION_RECEIPT.json',
 'records/CH03_SECOND_BLIND_BLOCH_ROOT_READ.json',
 'records/derivations/ch03_surface_global_reduction_precomparison_exposure_receipt_2026-12-05.json']
value={'review':8,'kind':'scheduled hourly substantive review','at_utc':now.isoformat(),
 'all_rows':len(rows),'new_individually_scoped_rows':len(new),'existing_row_changes':len(changes),
 'mathematical_status_or_placement_changes':len(mathchanges),'recorded_master_events':18335,
 'movement':True,'consecutive_reviews_without_movement':0,
 'movement_evidence':[
  'The prior KS gate required comparison and retention of the separately reconstructed methods. Root now read all879supplement lines and all914geometric-addendum lines, checked their exact scope, reran16positive/11negative controls, and integrated both full saturation proofs, the arbitrary-form Hodge-module isomorphism, inverse-Lefschetz cover construction, and algebraic-family proper-Hilbert/Baire proof. The distinct methods are in the current dual editions with exact primary dependencies. This closes a requested proof/checking gate, not an extension-only side result.',
  'The prior actual-obstruction applicability gate is smaller: its separately frozen local derivation now has a555-line exact primary audit, fully read by root, closing the stated arbitrary-base flatness, family trace, equivariant presentation, fixed-map and compatible relative-pullback requirements. The global main statement remains separate.',
  'The requested source/IDEA placement advanced in the printed chapter: all17distinct IDEA dispositions were individually read,16new mathematical explanations were integrated and the existing fourteenth retained;42proof anchors and the chapter opening/New-findings entries now locate complete proofs. The173prior formal/proof blocks were preserved by the editorial integration. These are placements in the complete-tome task, not new mathematical admissions in the master.'
 ],
 'failed_attempts_preserved':'Two strict statement-only surface-main attempts remain unsuccessful. The later306-line precomparison global derivation also stopped at total coefficient nonvanishing. The subsequent exposed candidate audit is newly received but not yet fully read by root; its claimed closure is not counted in this review.',
 'not_counted_as_movement':['Checkpoint11/12 packaging or saving','Layout and metadata repairs','Known mathematics rechecked only as background','Unapplied consolidation tables by themselves','The bounded Guletskii counterexample as an extension-only result','The newly received global candidate audit before root comparison'],
 'main_question':'The complete tome with every original and incoming obligation.',
 'current_gate':'Read and compare the newly received global candidate audit, preserve failed strict main attempts and resolve the exact independent-main requirement without inventing a mathematical gap; reconcile every Chapter3 source occurrence and new formal/known-input/IDEA/method/backlink delta, then admit the chapter before Chapter4. The later chapters remain full obligations.',
 'chapter3_admitted':False,'exact_open_rows':str(out.relative_to(R)),
 'accepted_telegram':'003','next_review_utc':'2026-12-05T22:15:00Z',
 'decision':'Continue. Required proof comparison, distinct-method integration, local applicability and source-idea placement have reduced the complete-tome gate. No master promotion is inferred from this review.',
 'evidence':{p:hashlib.sha256((R/p).read_bytes()).hexdigest() for p in paths},
 'inventory_sha256':hashlib.sha256((R/'INVENTORY.tsv').read_bytes()).hexdigest()}
target.write_text(json.dumps(value,indent=2)+'\n')
with (R/'PROGRESS_LEDGER.md').open('a') as f:
 f.write('\n## '+now.isoformat()+' — Eighth scheduled substantive review\n\nMovement: yes. The prior conditional-KS comparison and distinct-method retention gate is closed in the current text: root read both full supplements, compared them, and integrated the two saturation methods and two geometric methods. The actual-obstruction primary audit closes its stated local applicability gate. The chapter now places the17distinct manuscript ideas with16new mathematical explanations plus the existing fourteenth, and supplies42proof anchors. These advance the requested complete tome. No master mathematical state changed: every row is retained in records/PROGRESS_REVIEW_08_ALL_ROWS.tsv. Two strict surface-main attempts remain failed, and the later306-line precomparison also stopped at total nonvanishing. The newly received exposed global audit has not yet been read by root and is not counted as a closure. Packaging, metadata, optional extensions and background rechecks are not counted.\n\nChapter3 remains unadmitted. Consecutive no-movement reviews:0. Continue. Next review22:15UTC (23:15Europe/Berlin). Last accepted telegram003.\n')
print(json.dumps({'at_utc':now.isoformat(),'all_rows':len(rows),'master_changes':len(mathchanges),'movement':True,'next_review_utc':value['next_review_utc']}))
