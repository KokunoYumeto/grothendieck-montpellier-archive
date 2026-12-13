"""Read every current inventory row and record the next actual mathematical review."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import json
import os
import resource

ROOT = Path('/workspace/scratch/5bf771930fc0/TOME_II_B')


def now():
    return datetime.now(timezone.utc).isoformat()


def identity(path):
    digest = hashlib.sha256()
    size = 0
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
            size += len(block)
    return {'bytes': size, 'sha256': digest.hexdigest()}


def main():
    assert datetime.now(timezone.utc) >= datetime(2026, 12, 7, 4, 15, tzinfo=timezone.utc)
    assert not (ROOT/'records/PROGRESS_REVIEW_39.json').exists()
    assert not (ROOT/'records/CHECKPOINT27_ROOT_STABLE_FREEZE_V32_20261207.json').exists()
    started = now()
    prior_limits = resource.getrlimit(resource.RLIMIT_AS)
    cap = min([128 * 1024 * 1024] + [n for n in prior_limits if n != resource.RLIM_INFINITY])
    resource.setrlimit(resource.RLIMIT_AS, (cap, cap))
    csv.field_size_limit(16 * 1024 * 1024)
    inventory_before = identity(ROOT/'INVENTORY.tsv')
    with (ROOT.parent/'source/index/ENTRIES_TOME.tsv').open(newline='') as stream:
        original = [row['eid'] for row in csv.DictReader(stream, delimiter='\t')]
    assert len(original) == 8436
    with (ROOT/'records/PROGRESS_STATE_38.tsv').open(newline='') as stream:
        previous = {row['row_id']: row for row in csv.DictReader(stream, delimiter='\t')}
    columns = ['row_id', 'source', 'source_id', 'printed_label', 'status']
    snapshot = ROOT/'records/PROGRESS_STATE_39.tsv'
    seen = set()
    changes = []
    added = []
    count = indexed = pending = unprinted = 0
    with snapshot.open('x', newline='') as output, (ROOT/'INVENTORY.tsv').open(newline='') as stream:
        writer = csv.DictWriter(output, fieldnames=columns, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        for row in csv.DictReader(stream, delimiter='\t'):
            row_id = row['row_id']
            assert row_id not in seen
            seen.add(row_id)
            count += 1
            if row_id.startswith('IDX-'):
                indexed += 1
                assert row_id == f'IDX-{indexed:05d}' and row['source_id'] == original[indexed - 1]
            pending += row['status'].lower().startswith('pending')
            unprinted += row['printed_label'] == 'not printed'
            writer.writerow({key: row[key] for key in columns})
            if row_id not in previous:
                added.append({key: row[key] for key in ('row_id', 'source_id', 'printed_label', 'status')})
            elif any(row[key] != previous[row_id][key] for key in ('status', 'printed_label')):
                changes.append({'row_id': row_id,
                                'before_status': previous[row_id]['status'], 'after_status': row['status'],
                                'before_label': previous[row_id]['printed_label'], 'after_label': row['printed_label']})
        output.flush()
        os.fsync(output.fileno())
    assert indexed == 8436 and set(previous) <= seen
    assert identity(ROOT/'INVENTORY.tsv') == inventory_before
    evidence = [
        'records/PROGRESS_REVIEW_38.json',
        'records/CH04_CENTRED_SURFACE_PARAMETER_COMPLETE_ROOT_REVIEW_V1_20261207/ROOT_MATHEMATICAL_ACCEPTANCE_V1.json',
        'records/CH04_CENTRED_SURFACE_PARAMETER_COMPLETE_ROOT_REVIEW_V1_20261207/literal_first_freeze_packet/derivation.md',
        'records/CH04_CENTRED_SURFACE_PARAMETER_COMPLETE_ROOT_REVIEW_V1_20261207/literal_first_freeze_packet/exposure_ledger.md',
        'records/CH04_COMMON_CURRENT_STATUS_AND_CENTRED_PUBLIC_REVIEW_V1_20261207/ROOT_CENTRED_PUBLIC_V2_REVIEW.json',
        'records/CH04_COMMON_CURRENT_STATUS_AND_CENTRED_PUBLIC_REVIEW_V1_20261207/exposed_scope_audit/AUDIT.md',
        'records/CH04_COMMON_CURRENT_STATUS_AND_CENTRED_PUBLIC_REVIEW_V1_20261207/public_v2/centred_surface_public_fragment.tex',
    ]
    proof_acceptance = json.loads((ROOT/evidence[1]).read_bytes())
    assert identity(ROOT/evidence[1]) == {'bytes': 9462, 'sha256': '36ca508eff770d0733eb333d947871e8f6c98c59adbdb6fe014b62b5f275713d'}
    result = {
        'number': 39, 'actual_started_utc': started, 'actual_full_inventory_read_utc': now(),
        'inventory': inventory_before, 'rows_read': count,
        'original_index_rows_checked_in_order': indexed,
        'pending_status_prefix_count': pending, 'not_pending_does_not_mean_admitted': True,
        'unprinted_label_count': unprinted,
        'deterministic_progress_snapshot': {'path': str(snapshot.relative_to(ROOT)), 'columns': columns, **identity(snapshot)},
        'exact_status_or_label_deltas_since_review38': changes, 'new_rows_since_review38': added,
        'decision': 'MOVEMENT: the complete separate statement-only centred-nef parameter proof, still explicitly pending at review38, was frozen before exposure and accepted after full root reading. It supplies the finite algebraic-root comparison and actual-cycle argument within its first freeze, closing the required independent-proof gate without extending the older partial proof credit or admitting Chapter4.',
        'distinct_progress': [{
            'target': 'IDX-07871',
            'before_gate': 'Review38 accepted the structural construction and an exposed parameter completion, but its first independent packet left the coefficient comparison implicit. A new complete statement-only parameter proof remained required.',
            'after_gate': 'A separate first freeze contains every residual cohomology sector, the actual rational determinant polynomial, its finite field of algebraic roots and marked square roots, the designated coefficient comparison, endpoint hard Lefschetz, and the continuous primitive projector. Full root review accepted the proof at the exact supplied prerequisites. The complete independent gate is now closed; public installation is still pending.'}],
        'no_additional_count_for': [
            'Common-model publication, metadata status changes, dual builds, visual acceptance or unchanged checker',
            'The later exposed public wording repairs, by themselves',
            'Finite controls, archive source review, compact representation recovery or repeated source openings',
            'The previously accepted arbitrary-later-boundary quaternionic theorem'],
        'remaining_main_gates': [
            'Chapter4 remains the sole active forward chapter and is unadmitted. Chapters1–3 retain their recorded admissions.',
            'The centred-nef V2 candidate is retained and mathematically bound; exact public installation, dual build, visual inspection and scoped master publication remain.',
            'The graph, ordinary canonical-lift, unrestricted surface-square and original CM-centre source methods retain their distinct obligations. Structural, Tate, family and kernel clauses are not inferred from the centred theorem or the common-model criterion.',
            'Intrinsic projectors, rational envelopes, odd duality, C4b Picard/Jacobian scope, universal-zero-cycle statements and associated bounds remain.',
            'All later chapters and final whole-tome readings remain required, with every original indexed/nonindexed result,337 ideas and116 inherited findings retained.'],
        'evidence_identities': [{'path': name, **identity(ROOT/name)} for name in evidence],
        'consecutive_no_movement': 0, 'next_nominal_review_utc': '2026-12-07T05:15:00Z',
        'no_chapter_admission': True,
        'review_process_max_rss_kib': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        'ledger_scope': 'Every current inventory row was streamed to EOF and snapshotted. All original source identities and their order were checked against the supplied index. The proof-gate decision rests on previously fully read retained derivations; this is not a new semantic reading of every long inventory statement.',
    }
    with (ROOT/'records/PROGRESS_REVIEW_39.json').open('x') as output:
        json.dump(result, output, ensure_ascii=False, indent=2)
        output.write('\n')
        output.flush()
        os.fsync(output.fileno())
    paragraph = (
        '\n\n## Review 39 — ' + result['actual_full_inventory_read_utc'] + '\n\n'
        'Movement: yes. We streamed all ' + str(count) + ' inventory rows and verified all8,436 original source identities in order. '
        + str(len(changes)) + ' existing status/label records changed and ' + str(len(added)) + ' rows were added; these changes are not themselves mathematical progress. '
        'Since review38, the separate complete statement-only centred-nef parameter derivation has closed the required independent-proof gate. Its first freeze already contains the finite algebraic-root argument on actual rational cycle spaces, all residual sectors, and the primitive-signature transport. '
        'The older first packet retains its recorded implicit-comparison limitation; later exposed public corrections receive no new independent credit. The public V2 candidate remains uninstalled, and Chapter4 remains unadmitted. '
        'Publication, finite controls, source review and archive work are not counted as additional movement. Consecutive reviews without movement:0. Next nominal review05:15UTC. '
        'The exact evidence is retained in records/PROGRESS_REVIEW_39.json and every row state in records/PROGRESS_STATE_39.tsv.\n')
    with (ROOT/'PROGRESS_LEDGER.md').open('a') as output:
        output.write(paragraph)
        output.flush()
        os.fsync(output.fileno())
    print(json.dumps({key: result[key] for key in (
        'number', 'actual_full_inventory_read_utc', 'rows_read', 'original_index_rows_checked_in_order',
        'pending_status_prefix_count', 'unprinted_label_count', 'consecutive_no_movement', 'next_nominal_review_utc')}, indent=2))


if __name__ == '__main__':
    main()
