"""Sixth scheduled substantive review; one immutable all-row snapshot."""
from pathlib import Path
import csv
import datetime
import hashlib
import json

R = Path(__file__).resolve().parents[1]
now = datetime.datetime.now(datetime.timezone.utc)
assert now >= datetime.datetime(2026,12,5,19,15,tzinfo=datetime.timezone.utc)
dest = R/'records/PROGRESS_REVIEW_06.json'
assert not dest.exists(), 'Do not overwrite a completed substantive review.'
rows = list(csv.DictReader((R/'INVENTORY.tsv').open(),delimiter='\t'))
old = {r['row_id']:r for r in csv.DictReader((R/'records/PROGRESS_REVIEW_05_ALL_ROWS.tsv').open(),delimiter='\t')}
fields = ['row_id','source','source_id','kind','status','place','printed_label','reason']
changes = [r['row_id'] for r in rows if r['row_id'] in old and any(r[k]!=old[r['row_id']][k] for k in fields)]
mathchanges = [r['row_id'] for r in rows if r['row_id'] in old and any(r[k]!=old[r['row_id']][k] for k in ['status','place','printed_label'])]
new = [r['row_id'] for r in rows if r['row_id'] not in old]
out=R/'records/PROGRESS_REVIEW_06_ALL_ROWS.tsv'
with out.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows({k:r[k] for k in fields} for r in rows)
events=list(csv.DictReader((R/'CHECK_EVENTS.tsv').open(),delimiter='\t'))
value={
 'review':6,'kind':'scheduled hourly substantive review','at_utc':now.isoformat(),
 'all_rows':len(rows),'new_individually_scoped_rows':len(new),
 'existing_row_changes':len(changes),'mathematical_status_or_placement_changes':len(mathchanges),
 'recorded_master_events':len(events),'movement':True,'consecutive_reviews_without_movement':0,
 'movement_evidence':[
  'The complete integral Moretti incidence proof is now printed, including the factor2N, its field/degree hypotheses and the distinct I2/I3 arguments.',
  'The formerly open super-Kummer generic-to-special extension is now printed with fixed-projector specialization on the correct50-fold ambient product, Chow retraction only after finite-dimensionality, and the lattice/period transport argument.',
  'The local Quot coefficient is now printed as a full exact proof giving6 per order and12 in total, with its orthogonality and multiplicity restrictions.',
  'The conditional Kuga--Satake proof is complete and integrated: generic full-target generation, full-class Hilbert specialization and arbitrary special quadratic data. The fresh statement-only attempt\'s five gates are closed in separately exposed derivations; neither first freeze is rewritten. Both Poincare/mixed-divisor methods and the distinct spin-lift/trace-descent methods are retained.',
  'The global surface candidate has now received a separately frozen local reconstruction and an exposed global comparison of actual obstruction maps and the two-output Chow induction. Exact negative controls expose failure at equality of the virtual-dimension bound and wrong Picard subtraction. The full monograph body and final applicability checks remain, so no global admission is inferred.'
 ],
 'not_counted_as_movement':['Checkpoint09 packaging and saving','Telegram003 backup-source notice','Bibliographic metadata and mechanical typesetting alone'],
 'main_question':'The complete tome with every original and incoming obligation.',
 'current_gate':'Finish the global surface proof and exact classical dependencies; consolidate every Chapter3 source clause, known input, notation, library backlink, idea, check and New finding; complete both layouts and chapter admission. Then proceed sequentially to later chapters.',
 'chapter3_admitted':False,'exact_open_rows':str(out.relative_to(R)),
 'accepted_telegram':'003','next_review_utc':'2026-12-05T20:15:00Z',
 'decision':'Continue: requested proof bodies and their mathematical gates advanced substantively.',
 'inventory_sha256':hashlib.sha256((R/'INVENTORY.tsv').read_bytes()).hexdigest()
}
dest.write_text(json.dumps(value,indent=2)+'\n')
with (R/'PROGRESS_LEDGER.md').open('a') as f:
    f.write('\n## '+now.isoformat()+' — Sixth scheduled substantive review\n\nMovement: yes. Full Moretti, super-Kummer extension, exact Quot coefficient and conditional Kuga--Satake proof bodies have been completed and integrated since review05. Their detailed positive and negative checks and primary locators are saved. The global surface candidate has advanced through the separately frozen local reconstructions and exposed obstruction-map/Chow-recursion audit, but its full printed proof and final gates remain. These changes remove requested mathematical proof work from the gate; packaging, metadata and source003 are not counted.\n\nEvery master row is fixed in records/PROGRESS_REVIEW_06_ALL_ROWS.tsv. Master row/event counts are reported without treating unapplied proposals as admissions. Chapter3 remains unadmitted. Consecutive no-movement reviews:0. Continue. Next substantive review:20:15UTC (21:15Europe/Berlin). Last accepted telegram:003.\n')
print(json.dumps(value,indent=2))
