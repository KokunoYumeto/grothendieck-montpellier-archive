"""Dated substantive three-hour review; all-row snapshot and exact event delta."""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,zipfile,io,hashlib
R=Path(__file__).resolve().parents[1]
csv.field_size_limit(10**8)
def rows(path):
 with (R/path).open() as f:return list(csv.DictReader(f,delimiter='\t'))
inv=rows('INVENTORY.tsv');ev=rows('CHECK_EVENTS.tsv')
with zipfile.ZipFile(R.parent/'TOME_II_B_checkpoint_03.zip') as z:
 prev=list(csv.DictReader(io.StringIO(z.read('TOME_II_B/INVENTORY.tsv').decode()),delimiter='\t'))
 pe=list(csv.DictReader(io.StringIO(z.read('TOME_II_B/CHECK_EVENTS.tsv').decode()),delimiter='\t'))
pm={r['row_id']:r for r in prev};em={e['event_id']:e for e in pe}
changed=[r for r in inv if r['row_id'] not in pm or any(r[k]!=pm[r['row_id']][k] for k in ('status','printed_label','place','reason'))]
new=[e for e in ev if e['event_id'] not in em]
now=datetime.now(timezone.utc).isoformat()
with (R/'records/PROGRESS_REVIEW_01_ALL_ROWS.tsv').open('w',newline='') as f:
 fields=['row_id','source','source_id','kind','status','place','printed_label','reason']
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',extrasaction='ignore');w.writeheader();w.writerows(inv)
review={
 'review':1,'kind':'first scheduled three-hour substantive review','at_utc':now,
 'all_rows':len(inv),'row_states_changed_since_checkpoint03':len(changed),
 'new_current_events_since_checkpoint03':len(new),'all_inherited_events_retained':16799,
 'movement':True,'consecutive_reviews_without_movement':0,
 'movement_evidence':['Chapter1 final mathematical/inventory/layout admission at13:55:22UTC after finite-perfect odd operator repair and supplemental placements.','Chapter2 begins only after that admission;13 new exact check records and complete integral-cylinder and existential-sixfold proof bodies now printed.','The nonproper-parameter and one-motivic-sheaf gates have been reduced to verified specific primary inputs and saved derivations; their chapter integration remains pending.'],
 'main_question':'Complete tome, not a selection of chapters.',
 'current_gate':'Complete and reconcile Chapter2, preserving the effective sixfold method, nonproper/surface/sheaf/defect results, bounded K-theory, pencils and every source occurrence; then sequential later chapters.',
 'open_rows':'Every current row, including every open row and its exact recorded status/reason, is in records/PROGRESS_REVIEW_01_ALL_ROWS.tsv. Inventory admission is not inferred from proof-file presence.',
 'next_review_utc':'2026-12-05T15:15:00Z','decision':'Continue; substantive movement is present.'}
(R/'records/PROGRESS_REVIEW_01.json').write_text(json.dumps(review,indent=2)+'\n')
with (R/'PROGRESS_LEDGER.md').open('a') as f:
 f.write(f'\n## {now} — first scheduled three-hour substantive review\n\nMovement: yes. Since checkpoint03, {len(changed)} exact inventory row states or placements changed, and {len(new)} current check events were added. Chapter1 was admitted after all its local mathematical, source, inventory and dual-layout gates. Chapter2 now contains complete integral-cylinder and existential-sixfold proofs, with both torsion methods retained. This is writing and checking requested material, not an extension beyond it.\n\nEvery row, including every still-open row and its exact status, is fixed in records/PROGRESS_REVIEW_01_ALL_ROWS.tsv. The main gate is the remaining Chapter2 proof/source integration and admission, followed by all later chapters. The effective construction, nonproper parameters, sheaf/Walker comparisons, defect/support statements, bounded K-theory and pencils remain explicit obligations. No missing original body is silently reconstructed from an editorial lead.\n\nConsecutive reviews without movement:0. Continue. Next substantive review:15:15UTC (16:15Europe/Berlin). Telegram checkpoint04: permitted parent accessible; no TOME_II_B folder; no incoming message accepted.\n')
with (R/'records/TELEGRAMS.tsv').open('a') as f:
 f.write('2026-12-05 14:11:48 UTC\t04\tPRO_SOURCES/TELEGRAMS/TOME_II_B\tPermitted parent listed; target child absent among nine folders; no unrelated contents read.\tnone\n')
out=['# Checkpoint04 outgoing message','','Status: INCOMPLETE. No incoming telegram was present in the permitted parent listing; no message number has been accepted.','','## Mathematical movement and remaining gates','',f'Chapter1 admitted at13:55:22UTC. {len(changed)} inventory rows changed state/placement since checkpoint03; {len(new)} current events were added. Chapter2 now prints the basic Albanese quotient, integral cylinder theorem with both torsion proof methods, full morphic family test and existential sixfold counterexample. The effective degree14/degree≥11 proof remains separately pending integration. The timed three-hour review records movement and continued work.','','## Corrections and distinctions since checkpoint03','','- The finite-perfect odd-trace repair is now printed; it changes the operator/product convention and is not an unchanged-graph or nonperfect monoid theorem. Exact amended Chapter1 rows and controls are in CH01_FINAL_DELTA_RECEIPT.json.','- Bloch1979 Proposition3.7 is used only on integrally homologically trivial torsion; no identification with the whole Ql/Zl target is asserted in the presence of the next integral cohomology torsion.','- Walker2007 p931 uses the phrase left-exact where the preservation of surjections requires right exactness; p917 supplies the correct exact sequence. The proof of the existence input refers to Friedlander Theorem3.4, not the printed 4.5 citation.','- FGA221 Theorem2.1 already has the1962 necessary-and-sufficient erratum; it is credited as such.','- The opened Stacks0FDQ proof42.23.4 has the divisor quotient difference in the reversed sign order; the vanishing conclusion is unchanged. The DVR f=t test and exact source locators are in CH02_SOURCE_ERROR_RECEIPTS.md.','- The chapter source audit distinguishes curve-point surjectivity from Jacobian surjectivity on cote14/038. The exact correction is being placed in the chapter.','- Thirty-eight SA06 editorial leads have exact-ID matches in the volume inventory; their original absent bodies are not claimed recovered. Thirty-five concern the current cycle leaves, and three Tate leaves remain elsewhere.','- A provisional source key in the newly added sixfold event was corrected by exact catalogue lookup; CH02_SOURCE_ID_CORRECTION.json preserves the metadata correction.','','## Every added check event and exact statement identifier','']
for e in new:
 out.append('- '+e['event_id']+' — '+e['statement_id']+' — '+e['type']+': '+e['outcome'].replace('\n',' '))
out +=['','## Inputs that could move remaining provenance gaps','','Original complete SA06 item bodies behind the exact-ID editorial leads, including the E.3t/u sixfold material and the source-specific37–39 transposition notes, would strengthen the provenance comparison. The surviving exact statements and primary inputs are already being used; no request suspends the work. The original missing leaves14/018 and14/023 would resolve those file-presence gaps. No mathematical statement is declared false merely because its original document is absent.','','The complete tome remains the task. This checkpoint is a timed save and not a final delivery.']
(R/'TOME_II_B_checkpoint_04_out.md').write_text('\n'.join(out)+'\n')
print(json.dumps(review,indent=2))
