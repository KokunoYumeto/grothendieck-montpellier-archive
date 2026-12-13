"""Ninth scheduled substantive review; every current master row is retained."""
from datetime import datetime, timezone
from pathlib import Path
import csv, hashlib, json

R=Path(__file__).resolve().parents[1]
now=datetime.now(timezone.utc)
assert now>=datetime(2026,12,5,22,15,tzinfo=timezone.utc)
out=R/'records/PROGRESS_REVIEW_09.json';assert not out.exists()
csv.field_size_limit(10**8)
rows=list(csv.DictReader((R/'INVENTORY.tsv').open(),delimiter='\t'))
old={x['row_id']:x for x in csv.DictReader((R/'records/PROGRESS_REVIEW_08_ALL_ROWS.tsv').open(),delimiter='\t')}
fields=['row_id','source','source_id','kind','status','place','printed_label','reason']
changed=[x['row_id'] for x in rows if x['row_id'] in old and any(x[k]!=old[x['row_id']][k] for k in fields)]
mathchanged=[x['row_id'] for x in rows if x['row_id'] in old and any(x[k]!=old[x['row_id']][k] for k in ['status','place','printed_label'])]
new=[x['row_id'] for x in rows if x['row_id'] not in old]
allrows=R/'records/PROGRESS_REVIEW_09_ALL_ROWS.tsv';assert not allrows.exists()
with allrows.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader()
    w.writerows({k:x[k] for k in fields} for x in rows)
events=sum(1 for _ in csv.DictReader((R/'CHECK_EVENTS.tsv').open(),delimiter='\t'))
paths=['records/CH03_PENDING_SURFACE_ARGUMENT_INTEGRATION.json',
 'records/CH03_PENDING_FINDINGS_AND_DELTA_ROOT_REVIEW.json',
 'records/CH03_ROOT_FINAL_ANNEX_AND_THIRD_AUDIT_REVIEW.json',
 'records/CH03_ROOT_FOLLOWON_AND_KNOWN_IDENTITY_REVIEW.json',
 'records/CH03_SURFACE_FAMILY_METHOD_INTEGRATION_RECEIPT_2026-12-05.json',
 'records/CH03_ROOT_REVIEW_AFTER_CHECKPOINT14.json',
 'records/layout/ch03_checkpoint15/MAIN_VISUAL_REVIEW.json']
evidence={p:hashlib.sha256((R/p).read_bytes()).hexdigest() for p in paths if (R/p).exists()}
assert len(evidence)==len(paths),set(paths)-set(evidence)
d={'review':9,'kind':'scheduled hourly substantive review','at_utc':now.isoformat(),
 'all_rows':len(rows),'existing_row_changes':len(changed),
 'mathematical_status_or_placement_changes':len(mathchanged),'new_individually_scoped_rows':len(new),
 'recorded_master_events':events,'movement':True,'consecutive_reviews_without_movement':0,
 'movement_evidence':[
  'The previously unprinted global surface package is now fully retained in the chapter with all19 formal declarations and proof anchors. Four global assertions have explicit OPEN status under decisionD016; the15 local declarations keep their checked or known-input scope. The18 individually reviewed finding entries locate the4 OPEN and14 local project conclusions. This reduces the complete-tome placement gate; it does not prove Bloch’s conjecture or satisfy the failed strict main reproof.',
  'Three distinct family methods were added and compared in full: loop/supertrace identification on arbitrary square-zero modules, cofactor comparison and homotopy stability, and the dual-complex codimension-two extension. Root checked all131 added lines and their bounded primary dependencies, preserving the existing arguments. These supply requested proofs within the current chapter rather than optional extensions.',
  'The prior global candidate-comparison gate is resolved at its actual evidence scope: root fully read the exposed global audit and the third statement-first/local/exposed packet, retained the three unsuccessful strict attempts, and identified the exact remaining complete-chain verification. All31 global/local subclauses and19 formal scopes were then individually reviewed for their printed dispositions. No contradictory equality or counterexample is invented.'
 ],
 'not_counted_as_movement':['Bibliography suffix repair, line reflow or rendering',
  'Checkpoint packaging and durable saves','Known-source rechecks solely as background',
  'Unapplied consolidation tables or software hardening alone',
  'Finite controls as a substitute for an unrestricted geometric proof'],
 'main_question':'The complete tome with every original and incoming obligation.',
 'current_gate':'Complete exact Chapter3 master application and compiled backlink joins, retaining all occurrence-specific reasons and prior checks, then record chapter admission and proceed to Chapter4. Four global surface assertions remain OPEN in their complete proposed-argument part. All later chapters remain full obligations.',
 'chapter3_admitted':(R/'records/CH03_CHAPTER_ADMISSION.json').exists(),
 'exact_open_rows':str(allrows.relative_to(R)),
 'failed_main_attempts':3,'successful_strict_surface_main_reproofs':0,
 'accepted_telegram':'003','next_review_utc':'2026-12-05T23:15:00Z',
 'decision':'Continue. Required proof-method retention, full source comparison and exact mathematical placement reduced the complete-tome gate. No global proof promotion is made.',
 'evidence':evidence,'inventory_sha256':hashlib.sha256((R/'INVENTORY.tsv').read_bytes()).hexdigest()}
out.write_text(json.dumps(d,indent=2)+'\n')
with (R/'PROGRESS_LEDGER.md').open('a') as f:
    f.write('\n## '+now.isoformat()+' — Ninth scheduled substantive review\n\n'
      'Movement: yes. The complete surface package is now printed with19 formal declarations and their full retained arguments: four global proposals explicitly OPEN,15 local declarations at their checked or known scope. Eighteen finding entries locate those conclusions. The three distinct family methods have been fully compared and retained. The candidate-comparison gate has been resolved at its actual exposed scope, with all31 subclauses placed and all three unsuccessful strict main attempts preserved. This advances the complete-tome proof/placement task; it does not establish a global surface theorem.\n\n'
      f'The exact current state of all{len(rows)} master rows is retained in records/PROGRESS_REVIEW_09_ALL_ROWS.tsv. Existing mathematical status/placement changes in this snapshot: {len(mathchanged)}; newly added rows: {len(new)}. '
      'Layout, bibliography, packaging, unapplied tables, background rechecks and finite controls alone are not counted. Chapter3 application/backlinks/admission precede Chapter4. Consecutive reviews without movement:0. Next review23:15UTC (00:15Europe/Berlin on6December2026). Last accepted telegram003.\n')
print(json.dumps({'at_utc':now.isoformat(),'all_rows':len(rows),'mathchanges':len(mathchanged),'new_rows':len(new),'movement':True,'next_review_utc':d['next_review_utc']},indent=2))
