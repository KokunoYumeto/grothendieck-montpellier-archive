"""Perform the eighteenth substantive review from actual current files."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json

R = Path(__file__).resolve().parents[1]
csv.field_size_limit(10**8)
def sha(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda: f.read(1024 * 1024), b''):
            h.update(b)
    return h.hexdigest()

now = datetime.now(timezone.utc)
assert now >= datetime(2026, 12, 6, 7, 15, tzinfo=timezone.utc)
out = R / 'records/PROGRESS_REVIEW_18.json'
assert not out.exists()
fields = ['row_id', 'source', 'source_id', 'kind', 'status', 'place', 'printed_label', 'reason']
with (R / 'records/PROGRESS_REVIEW_17_ALL_ROWS.tsv').open() as f:
    old = {r['row_id']: r for r in csv.DictReader(f, delimiter='\t')}
snapshot = R / 'records/PROGRESS_REVIEW_18_ALL_ROWS.tsv'
changed, mathematical, new = [], [], []
count = 0
with (R / 'INVENTORY.tsv').open() as f, snapshot.open('x', newline='') as g:
    writer = csv.DictWriter(g, fieldnames=fields, delimiter='\t')
    writer.writeheader()
    for row in csv.DictReader(f, delimiter='\t'):
        count += 1
        r = {k: row[k] for k in fields}
        writer.writerow(r)
        prev = old.get(r['row_id'])
        if prev is None:
            new.append(r['row_id'])
        else:
            if any(r[k] != prev[k] for k in fields):
                changed.append(r['row_id'])
            if any(r[k] != prev[k] for k in ['status', 'place', 'printed_label']):
                mathematical.append(r['row_id'])

evidence_paths = [
    'records/reproofs/ch04_root_surface_scope_and_auxiliary_review_20261206.md',
    'records/CH04_CHECKED_CORE_INTEGRATION_20261206.json',
    'records/CH04_GENERAL_SURFACE_SCOPE_INTEGRATION_20261206.json',
    'records/CH04_FULL_SCOPE_INTEGRATION_ROOT_REVIEW_20261206.json',
    'records/CH04_ORDER_CONTROL_WORDING_CORRECTION_20261206.json',
]
evidence = [{ 'path': p, 'sha256': sha(R / p) } for p in evidence_paths]
review = {
    'review': 18,
    'scheduled_for_utc': '2026-12-06T07:15:00Z',
    'at_utc': now.isoformat(),
    'all_rows': count,
    'existing_row_changes': len(changed),
    'mathematical_status_or_placement_changes': len(mathematical),
    'new_individually_scoped_rows': len(new),
    'changed_row_ids': changed,
    'new_row_ids': new,
    'movement': True,
    'consecutive_reviews_without_movement': 0,
    'movement_evidence': [
        {
            'required_item': 'S1 original general surface and Hilbert-square scope, including cyclic strictness',
            'prior_gate': 'Cyclic strictness, general abelian-fibration and prescribed-field section clauses, and four full Hilbert-square clauses still required complete proof/source comparison and production text.',
            'new_gate': 'Root and separate same-model derivations, subsequent primary/source comparisons, and complete production proofs now cover the required cyclic construction, finite full fundamental group, general prescribed-field sections, arbitrary-field Hilbert quotient, both graph compositions, arbitrary polarization and arbitrary fourfold numerical section. Source-exposed additions are explicitly distinguished from the frozen independent derivations. Exact occurrence placement, credit completion and final layout remain.',
        },
        {
            'required_item': 'C.4b, codimension-two original-field trace, integral Tate calculation and SL-09 ordinary-power order',
            'prior_gate': 'Fully reviewed proofs still awaited complete public integration, retention of distinct methods and relevant controls.',
            'new_gate': 'The complete accepted proofs are now in the production chapter, with the finite-level Tate snake-lemma method retained alongside the earlier method, the C.4b torsion and integral index scopes, original-field codimension-two trace, and the constructive small-rank order presentations. C.4b controls were fully read and rerun exactly. Final placement and remaining credit comparisons are open.',
        },
    ],
    'evidence_files': evidence,
    'not_counted_as_movement': [
        'Checkpoint compression, saving, runtime restoration and metadata repair.',
        'Compilation, page rendering, library-link repair and layout changes by themselves.',
        'Quaternionic bounded extensions or compression observations that do not close the unrestricted independent-reproof gate.',
        'The new SL-04 initial derivations and controls have not yet passed root full comparison and are not counted as a closed gate.',
    ],
    'remaining_gates': [
        'Chapter 4 remains the sole active chapter and is not admitted.',
        'The unrestricted quaternionic theorem still lacks an accepted complete separate statement-only reproof.',
        'S1 and S3/S4/S5 exact occurrence placement and the broader Chapter 4 clauses remain to be reconciled.',
        'SL-04 requires full root/worker/source comparison and production placement.',
        'C.4b and codimension-two statement-level credit comparisons remain; no new priority claim is made.',
        'Both current 477/482-page editions compile, but each still has twelve boxes exceeding 2pt. Final visual review and the unchanged checker remain.',
        'All later chapters and whole-book reviews remain required.',
    ],
    'all_rows_snapshot': str(snapshot.relative_to(R)),
    'snapshot_sha256': sha(snapshot),
    'inventory_sha256': sha(R / 'INVENTORY.tsv'),
    'check_events_sha256': sha(R / 'CHECK_EVENTS.tsv'),
    'accepted_telegram': '003',
    'next_review_utc': '2026-12-06T08:15:00Z',
    'decision': 'Continue. Required proof and integration gates became strictly smaller; two consecutive reviews without substantive movement have not occurred.',
}
out.write_text(json.dumps(review, indent=2) + '\n')
with (R / 'PROGRESS_LEDGER.md').open('a') as f:
    f.write(f'\n## Review 18 — scheduled 07:15 UTC; performed {now.isoformat()}\n\nMovement: yes. All {count} current inventory rows were read into the status snapshot, with {len(mathematical)} mathematical status/placement changes and {len(new)} new rows since review 17. The required cyclic, general-fibration, prescribed-field and full Hilbert-square proof clauses have passed the recorded derivation/source comparisons and are integrated. The complete C.4b, codimension-two trace, integral Tate and ordinary-power order proofs are also integrated, with distinct methods retained. These remove required mathematical proof and production work; optional extensions, controls alone, layout and packaging do not count. Exact evidence and residual gates are in records/PROGRESS_REVIEW_18.json. Chapter 4 remains unadmitted, the unrestricted quaternionic independent gate remains open, and every later chapter remains required. Consecutive reviews without movement: 0. Next review: 08:15 UTC.\n')
print(json.dumps({k: review[k] for k in ['at_utc', 'all_rows', 'mathematical_status_or_placement_changes', 'new_individually_scoped_rows', 'movement', 'next_review_utc']}, indent=2))
