"""Third scheduled review: separate documentary additions from proof movement."""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib
R=Path(__file__).resolve().parents[1]
csv.field_size_limit(10**8)
def read(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
inv=read(R/'INVENTORY.tsv');ev=read(R/'CHECK_EVENTS.tsv')
prior=read(R/'records/PROGRESS_REVIEW_02_ALL_ROWS.tsv');by={x['row_id']:x for x in prior}
newrows=[x for x in inv if x['row_id'] not in by]
changed=[x for x in inv if x['row_id'] in by and any(x[k]!=by[x['row_id']][k] for k in ('status','printed_label','place','reason'))]
checks=json.loads((R/'records/CH02_CLOSING_CURRENT_CHECKS.json').read_text())['new_events']
fields=['row_id','source','source_id','kind','status','place','printed_label','reason']
with (R/'records/PROGRESS_REVIEW_03_ALL_ROWS.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',extrasaction='ignore');w.writeheader();w.writerows(inv)
now=datetime.now(timezone.utc).isoformat()
receipt=dict(review=3,kind='scheduled hourly substantive review',at_utc=now,all_rows=len(inv),new_pending_documentary_rows=len(newrows),existing_row_state_changes=len(changed),new_current_events=len(checks),historical_events=sum(x['provenance'].startswith('inherited') for x in ev),current_events=sum(x['provenance']=='current run' for x in ev),movement=True,consecutive_reviews_without_movement=0,
movement_evidence=[
'All three canonical435.9 clauses now have complete printed checked arguments, as do the exact numerical/tau application and finite-family conditional implications.',
'Ground-field torsors, arbitrary-field two-quadrics credit and the precise Clemens/Griffiths scopes are placed with opened primary locators and exposed reviews.',
'The source inverse and rectangle questions now include complete conditional proofs, exact failed-route controls and bounded unresolved gates; the characteristic-zero rectangle premise is reduced to Qbar by a checked application.',
'The last lattice/projector and historical moving/programme clauses are explicit. Chapter2 remaining writing scope has shrunk to one H1-injectivity clause, source-row admission and final layout review. No documentary event append is counted as a proof.'
],main_question='Complete tome, including SOURCE001; no reduced selection',current_gate='Finish generating-curve H1 clause and exact Chapter2 source-row admission, validate both layouts, then sequential Chapter3 drafting. Source-only parallel Chapter3 reproofs have begun without drafting the next chapter.',exact_open_rows='records/PROGRESS_REVIEW_03_ALL_ROWS.tsv',accepted_telegram='001',next_review_utc='2026-12-05T17:15:00Z',decision='Continue; the requested proof/integration gate is strictly smaller.')
(R/'records/PROGRESS_REVIEW_03.json').write_text(json.dumps(receipt,indent=2)+'\n')
with (R/'PROGRESS_LEDGER.md').open('a') as f:
 f.write('\n## '+now+' — third scheduled substantive review\n\nMovement: yes. The20 individually scoped closing checks accompany the completed canonical rectangle, numerical/tau, torsor, finite-family, lattice/projector and conditional-inverse sections. This removes requested proof and exact-source-placement work from the Chapter2 gate. The source rectangle question also has a smaller characteristic-zero gate, Qbar, while its general converse remains unproved.\n\nThere are '+str(len(changed))+' changes to existing master-row states and '+str(len(newrows))+' newly retained candidate pending obligations. The187 documentary additions and1125 new inherited checks are not counted as mathematical progress. Every row and its open status is fixed in records/PROGRESS_REVIEW_03_ALL_ROWS.tsv. The main gate is the generating-curve H1 clause, individual Chapter2 admission and final layout, followed by all later chapters. Consecutive no-movement reviews:0. Continue. Next substantive review:17:15UTC (18:15Europe/Berlin). Last accepted telegram:001.\n')
lines=['# Checkpoint06 outgoing message','','Status: INCOMPLETE. Last accepted incoming message:001. All original source bytes are preserved; the current overlay remains operative. No later incoming message has yet been accepted.','','## Exact progress and limits','',f'Inventory has{len(inv)} rows, including187 newly retained candidate pending obligations. Historical check records now total17924, with{receipt["current_events"]} separate current-run events. The1125 incoming historical additions are not new proof passes. Existing statements and statuses were not overwritten by documentary receipt.','',
'Chapter2 now includes the ordinary rectangle theorem435.9, numerical-divisor and numerical/tau distinctions, finite-family consequences, ground-field family torsors and exact two-quadrics credit, Clemens/Griffiths scope, integral curve projectors/lattice test, and the complete printed conditional inverse and rectangle investigations. All13 canonical435 entries and401.5 have exact link placement. Chapter2 whole-source admission is still pending; one generating-curve H1 clause remains before it. No Chapter3 text has been drafted.','',
'## Corrections since checkpoint05','',
'- The incoming local whole-family summary omits a smooth projective curve parameter restriction present in its source. Its rational characteristic-p local K0 result does not settle the global integral bounded-lifting question on14/121–123.',
'- The initial SOURCE001 filename census missed local-inventory, reused-result and dated-audit tables. Header-based full-raw reconciliation now includes20 statement tables and8 event tables; source occurrences, candidate identities and actual theorem counts remain distinct.',
'- The finite-family theorem requires actual finite-type relative cycles, flat after a finite stratification. The old loose wording did not justify uniform positive/negative degree bounds. Connected strata now supply the exact finite-kernel argument.',
'- Pic^d is recovered from the canonical Albanese regular map; arbitrary regular maps produce pushout torsors. The zero map is the negative control.',
'- The K3 boundedness counterexample is explicitly for Chow classes, not an undefined coarser K-equivalence. Negating the filtered Chern representative changes the existential witness, not the original lift.',
'- The old known-input crosswalk called Friedlander’s gamma a one-cycle; it is a two-cycle on the fivefold. The printed theorem already used the correct dimension.',
'- Torsion-free Z_l quotients are lattices, not Q_l-spans. Curve outer-projector removal does not prove P-family vanishing from cohomology.',
'- The arbitrary inverse problem is still not settled. Nilpotence needs an existing numerical splitting; the sixfold is not proved bijective and the Ga/p-adic countermodels are formal.',
'- GGP2004Proposition1 reduces the potentially nonvacuous characteristic-zero universal rectangle premise to Qbar. It proves neither the Qbar conditional converse nor a literature-wide openness assertion.','',
'## Individually registered current checks','']
for e in checks:lines.append('- '+e['statement_id']+' — '+e['type']+': '+e['outcome'])
lines+=['','## Inputs that could move an unresolved item','','The missing original leaves14/018,023,119,125,130 and editorial-only bodies remain provenance gaps. A precise global integral definition of K-equivalence with a bounded-lifting theorem would address14/121–123. For14/037 an exact inverse theorem must apply to the actual arbitrary P-group map including torsion; for14/128 the remaining step must control K_X/(A*A)^dimX under the universal abelian premise. No request suspends the work.']
(R/'TOME_II_B_checkpoint_06_out.md').write_text('\n'.join(lines)+'\n')
print(json.dumps(receipt,indent=2))
