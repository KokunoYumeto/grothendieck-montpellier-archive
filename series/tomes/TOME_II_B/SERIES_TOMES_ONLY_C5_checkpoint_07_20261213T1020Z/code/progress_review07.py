"""Seventh scheduled substantive review; immutable all-row snapshot."""
from pathlib import Path
import csv
import datetime
import hashlib
import json

R = Path(__file__).resolve().parents[1]
now = datetime.datetime.now(datetime.timezone.utc)
assert now >= datetime.datetime(2026, 12, 5, 20, 15, tzinfo=datetime.timezone.utc)
dest = R / 'records/PROGRESS_REVIEW_07.json'
assert not dest.exists(), 'Do not overwrite a completed substantive review.'
rows = list(csv.DictReader((R / 'INVENTORY.tsv').open(), delimiter='\t'))
old = {r['row_id']: r for r in csv.DictReader((R / 'records/PROGRESS_REVIEW_06_ALL_ROWS.tsv').open(), delimiter='\t')}
fields = ['row_id', 'source', 'source_id', 'kind', 'status', 'place', 'printed_label', 'reason']
changes = [r['row_id'] for r in rows if r['row_id'] in old and any(r[k] != old[r['row_id']][k] for k in fields)]
mathchanges = [r['row_id'] for r in rows if r['row_id'] in old and any(r[k] != old[r['row_id']][k] for k in ['status', 'place', 'printed_label'])]
new = [r['row_id'] for r in rows if r['row_id'] not in old]
out = R / 'records/PROGRESS_REVIEW_07_ALL_ROWS.tsv'
assert not out.exists()
with out.open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=fields, delimiter='\t')
    w.writeheader()
    w.writerows({k: r[k] for k in fields} for r in rows)
events = list(csv.DictReader((R / 'CHECK_EVENTS.tsv').open(), delimiter='\t'))
evidence_paths = [
    'records/derivations/ch03_blind_ks_final_first_attempt.md',
    'records/CH03_BLIND_KS_PRIMARY_IMPORTS.json',
    'records/derivations/ch03_blind_surface_local_universality_first_attempt.md',
    'records/CH03_MARKED_UNIVERSALITY_ROOT_COMPARISON.json',
    'records/CH03_MARKED_GRAPH_ROOT_CONTROLS.json',
    'records/derivations/ch03_blind_surface_final_first_attempt.md',
    'records/CH03_CONSOLIDATED_RECEIPT.json',
]
value = {
    'review': 7, 'kind': 'scheduled hourly substantive review', 'at_utc': now.isoformat(),
    'all_rows': len(rows), 'new_individually_scoped_rows': len(new),
    'existing_row_changes': len(changes), 'mathematical_status_or_placement_changes': len(mathchanges),
    'recorded_master_events': len(events), 'movement': True, 'consecutive_reviews_without_movement': 0,
    'movement_evidence': [
        'The conditional Kuga--Satake theorem now has a separately frozen statement-only same-model reconstruction. Its substantive imports (Zarhin groups, the algebraic full even-Clifford family, and inverse Lefschetz on abelian varieties) have since been checked against exact primary locators. This removes the prior absence of a full unexposed reconstruction; root comparison and retention of its distinct methods are still required.',
        'The two-output Chow universality gate now has an independent statement-only local derivation, saved before any candidate proof exposure and fully read by root. The derivation retains both output factors, uses the derived graph dual and projective-bundle Segre push, and controls graph excess. Root comparison sharpened the actual scope and rejected the false disconnectedness and positive-length vanishing variants. This closes a specific mathematical gate of the requested global proof, not an extension beyond it.',
        'Root independently checked 760 exact multigraph identities on products of the projective plane and six positive/seven negative controls supporting the marked-graph reduction. These tests supplement the local proof and do not replace the missing general surface reproof.',
    ],
    'failed_attempt_preserved': 'The separate statement-only attempts at the general degree-zero and Albanese assertions remain unsuccessful. Their three attempted routes and precise unresolved torsion/nilpotence gates are preserved; later local hints and reconstructions are not relabelled as successful main-theorem reproofs.',
    'not_counted_as_movement': ['Checkpoint10 packaging or saving', 'Mechanical layout and metadata changes', 'The unapplied consolidation packet by itself', 'Telegram003 recovery information', 'Known foundations rechecked only as background'],
    'main_question': 'The complete tome with every original and incoming obligation.',
    'current_gate': 'Complete and compare the actual surface obstruction morphisms, settle the independent main-theorem verification gate, retain and compare the distinct conditional Kuga--Satake methods, and finish every Chapter3 source/idea/notation/library/New-findings placement and both layouts before chapter admission. All subsequent chapters remain obligations.',
    'chapter3_admitted': False, 'exact_open_rows': str(out.relative_to(R)),
    'accepted_telegram': '003', 'next_review_utc': '2026-12-05T21:15:00Z',
    'decision': 'Continue: the requested conditional theorem reconstruction and the marked Chow-induction gate advanced substantively. No unapplied proposal is treated as an admitted row.',
    'evidence': {p: hashlib.sha256((R / p).read_bytes()).hexdigest() for p in evidence_paths},
    'inventory_sha256': hashlib.sha256((R / 'INVENTORY.tsv').read_bytes()).hexdigest(),
}
dest.write_text(json.dumps(value, indent=2) + '\n')
with (R / 'PROGRESS_LEDGER.md').open('a') as f:
    f.write('\n## ' + now.isoformat() + ' — Seventh scheduled substantive review\n\nMovement: yes. The conditional Kuga--Satake theorem has a separately frozen statement-only reconstruction, followed by exact verification of its three substantive primary imports. The two-output Chow-induction gate has a separately frozen local reproof, fully read and compared by root, with the correct graph dual, retained output factors and excess classes. These remove specific requested mathematical proof/checking gates. The failed strict reproofs of the general surface assertions remain failed and are recorded separately. Layout, packaging, bibliographic metadata and the consolidation packet alone are not movement.\n\nEvery master row is fixed in records/PROGRESS_REVIEW_07_ALL_ROWS.tsv. There are no new or changed mathematical master states; unapplied proposals are not admissions. The actual obstruction-morphism reconstruction and remaining Chapter3 reconciliation continue. Chapter3 remains unadmitted. Consecutive no-movement reviews:0. Continue. Next substantive review:21:15UTC (22:15Europe/Berlin). Last accepted telegram:003.\n')
print(json.dumps(value, indent=2))
