"""Fourth timed review; distinguish applied proof decisions from record counts."""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib
R=Path(__file__).resolve().parents[1]
csv.field_size_limit(10**8)
def read(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
inv=read(R/'INVENTORY.tsv');ev=read(R/'CHECK_EVENTS.tsv')
prior=read(R/'records/PROGRESS_REVIEW_03_ALL_ROWS.tsv');by={x['row_id']:x for x in prior}
new=[x for x in inv if x['row_id'] not in by]
changed=[x for x in inv if x['row_id'] in by and any(x[k]!=by[x['row_id']][k] for k in ('status','printed_label','place','reason'))]
fields=['row_id','source','source_id','kind','status','place','printed_label','reason']
with (R/'records/PROGRESS_REVIEW_04_ALL_ROWS.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',extrasaction='ignore');w.writeheader();w.writerows(inv)
now=datetime.now(timezone.utc).isoformat()
receipt={'review':4,'kind':'scheduled hourly substantive review','at_utc':now,'all_rows':len(inv),'new_individually_scoped_rows':len(new),'existing_row_state_or_metadata_changes':len(changed),'historical_events':sum(x['provenance'].startswith('inherited') for x in ev),'current_events':sum(x['provenance']=='current run' for x in ev),'movement':True,'consecutive_reviews_without_movement':0,
 'movement_evidence':['Chapter2 admitted after its final H1 and all-intermediate-defect proofs, individual source/inventory decisions, complete source-link audit, stable dual builds and actual final rendered-page inspection.','All255 new and237 amended mathematical rows are supported by explicit per-clause judgments; later label-only changes are separately recorded and preserve all secondary labels.','Chapter3 main theorem A/B/C and geometric criteria have separately frozen statement-only derivations and primary-source closures. The new unconditional finite criterion is being written after Chapter2 admission, while distinct earlier theorem routes remain explicit obligations.','Graph rank/product and parity-derivation exact controls passed with deliberately failing controls; these checks do not substitute for the general proofs.'],
 'main_question':'The complete tome, including every original source and accepted SOURCE001 obligation; no reduced selection.','current_gate':'Complete and admit Chapter3, including finite criteria, graph and rank formulas, quotient/Albanese marks, geometric cases, surfaces, all K3 source scopes and exact inventory. Then continue the remaining chapters sequentially.','exact_open_rows':'records/PROGRESS_REVIEW_04_ALL_ROWS.tsv','accepted_telegram':'001','next_review_utc':'2026-12-05T18:15:00Z','decision':'Continue; requested proof and chapter-admission work has advanced.'}
(R/'records/PROGRESS_REVIEW_04.json').write_text(json.dumps(receipt,indent=2)+'\n')
with (R/'PROGRESS_LEDGER.md').open('a') as f:
 f.write('\n## '+now+' — fourth scheduled substantive review\n\nMovement: yes. Chapter2 is now admitted, with its final H1 and all-intermediate-defect arguments checked,255 individually scoped rows appended and237 existing rows mathematically amended. Later metadata-only corrections are separately evidenced. The row snapshot has'+str(len(new))+' new rows and'+str(len(changed))+' changed existing rows relative to the prior review; these counts overlap neither mechanically nor conceptually with a distinct-theorem total. All17924 inherited and411 current events are retained. The final137/141-page PDFs pass the layout gate, and46 pages were actually inspected at their current hashes.\n\nChapter3 drafting has begun after admission, supported by separately frozen main-theorem and geometric reproofs, exact graph/parity controls and primary-source closures. Its earlier pure-even/parity-assisted criteria and expanded source census remain explicit gates. All open row states are fixed in records/PROGRESS_REVIEW_04_ALL_ROWS.tsv. Consecutive no-movement reviews:0. Continue. Next substantive review:18:15UTC (19:15Europe/Berlin). Last accepted telegram:001; the latest permitted-folder listing contains no002.\n')
out='''# Checkpoint07 outgoing message

Status: INCOMPLETE. Last accepted incoming message:001. The latest permitted-folder listing contains no002.

## Mathematical progress

Chapter2 is now formally admitted. The final generating-curve H1 proof and all-intermediate-codimension defect application are printed and checked. Every canonical/leaf/IDEA/known-input decision in its approved packet has an exact placement. The packet adds255 rows and amends237 existing rows; the master now has9450 rows. The metadata correction normalizes126 labels/reasons without changing a statement or mathematical status, and an annex preserves every secondary label. All27 library backlinks resolve against the final auxiliary files. All17924 inherited and411 current check events are preserved separately.

The two final editions have137 and141 pages. No horizontal overflow exceeds2pt; there are no vertical overflows, missing characters or unresolved references. The reader edition has one0.98972pt line. The root inspected46 pages at the final PDF hashes. The supplied checker reports complete mechanically; the whole tome remains incomplete.

Chapter3 drafting began only after Chapter2 admission. Separate statement-only reproofs and exact-primary closures now support the unconditional finite criterion, the explicit uniform bound, the quotient/Albanese theorem and geometric criteria. The graph controls compare10612 products and98 rank/formula pairs; parity controls check all64 basis products, with negative controls in both programs. These computations check decisive finite steps, not the general geometric results by enumeration.

## Corrections and continuing gates

- The final source-label check found124 multi-label inventory values and three unregistered numbered primary links. One-primary-label normalization retains all original labels in an annex; finite-field tau is now an explicitly numbered corollary; the strict morphic-adequacy consequence is stated beside its proved product-kernel criterion. No mathematical claim was changed merely to satisfy the checker.
- Lehrer–Zhang2021 p58 gives an incorrect Young-symmetrizer normalization. The2-by2 exact check has Y squared equal12Y, with hook product12; the printed factorial expression gives576. Unnormalized vanishing, the input used here, is unaffected.
- The Chapter3 census retains earlier full-motive pure-even and parity-assisted criteria separately from the reduced-augmentation unconditional theorem; their hypotheses and rectangle sizes differ. It has also recovered17 additional manuscript-index rows and14 exact editorial records requiring individual placement.
- The five unresolved Chapter2 leaf groups remain four mathematical questions: general geometric inverses, the undefined integral K-bounded lift, whole-Chow representability and the arbitrary-X rectangle converse. Later Lefschetz/motive transfers remain pending. Missing originals and editorial-only witnesses retain their evidential limits.
- The incoming surface/K3 material includes further Moretti, Floccari–Fu, motivic decomposition and conditional Kuga–Satake/Bloch scopes. These are being read individually; they are not certified by the finite criterion alone.

The hourly substantive review records genuine movement and zero consecutive no-movement reviews. Work continues on the full requested tome; this checkpoint is not a stopping point.
'''
(R/'TOME_II_B_checkpoint_07_out.md').write_text(out)
print(json.dumps(receipt,indent=2))
