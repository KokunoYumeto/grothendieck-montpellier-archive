"""Eighth scheduled review. Prepare now; execute only when actually due."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import collections, csv, hashlib, io, json

A = Path(__file__).resolve().parents[1]
S = A.parent
R = A / 'records/C5_progress_reviews/review_08'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
DUE = datetime.fromisoformat('2026-12-12T21:23:18.167396+00:00')
csv.field_size_limit(10**9)
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()


def table(p):
    with p.open(newline='') as f:
        r = csv.DictReader(f, delimiter='\t')
        return r.fieldnames, list(r)


def output(p, fields, rows):
    with p.open('x', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows({k: r[k] for k in fields} for r in rows)


def main():
    statepath = S / 'C5_SESSION_STATE.json'
    old = statepath.read_bytes(); state = json.loads(old)
    now = datetime.now(timezone.utc)
    assert now >= DUE, 'Review is not yet due'
    assert datetime.fromisoformat(state['next_progress_review_due']) == DUE
    assert state['active_tome'] == 'TOME_III_A' and state['active_chapter'] == 'arithmetic_quotient'
    assert state['last_progress_review'] == 7 and state['consecutive_no_movement_reviews'] == 0
    assert not R.exists()
    full_path = A / 'records/C5_root/h17_full_IV_integration_20261212/INTEGRATION.json'
    cusp_path = A / 'records/C5_root/h17_direct_cusp_integration_20261212/INTEGRATION.json'
    assert sha(full_path) == '27070c78cd936a3d977ab7a048b82c6cd5b15f8f18bb94995f06bddeafbbd469'
    assert sha(cusp_path) == 'af1ac1ae6948e9ebd90a14835b4fee7bc757aeef954188a1993c022c313d1295'
    full = json.loads(full_path.read_text()); cusp = json.loads(cusp_path.read_text())
    assert full['status'] == 'APPLIED_AND_BYTE_VERIFIED'
    assert full['native_target_only'] == 'A-9a06c2c51b1a43ec5655'
    assert cusp['all_targets_byte_verified'] and cusp['new_proof_environments'] == 1
    assert cusp['new_native_results'] == cusp['new_independent_main_procedures'] == 0
    start = DUE - timedelta(hours=1)
    for stamp in [full['completed_at_utc'], cusp['actual_completed_utc']]:
        assert start <= datetime.fromisoformat(stamp) <= now
    ih, inventory = table(A / 'INVENTORY.tsv'); eh, events = table(A / 'CHECK_EVENTS.tsv')
    assert len({r['row_id'] for r in inventory}) == len(inventory)
    assert len({r['check_id'] for r in events}) == len(events)
    native = next(r for r in inventory if r['row_id'] == 'A-9a06c2c51b1a43ec5655')
    assert native['status'] == 'proved' and native['printed_label'] == 'thm:iv-full'
    ids = {r['check_id'] for r in events}
    assert {'C5-A-H17-FULL-MAIN-P1', 'C5-A-H17-CUSP-ROOT-FINAL', 'C5-A-H17-CUSP-PEER-FINAL'} <= ids
    assert '\\proofanchor{thm:iv-full:proof-cusps}' in (A / 'chapters/02_relation_IV_outer_reduction.tex').read_text()
    previous_dir = A / 'records/C5_progress_reviews/review_07'
    previous = json.loads((previous_dir / 'REVIEW.json').read_text())
    _, previous_rows = table(previous_dir / 'PER_ROW_CURRENT_STATUS.tsv')
    previous_native = next(r for r in previous_rows if r['row_id'] == native['row_id'])
    assert previous_native['status'] == '', 'Do not count an already decided native row again'
    parsed = [(r, datetime.fromisoformat(r['date'])) for r in events]
    untimed = [r for r, t in parsed if t.tzinfo is None]
    period = [r for r, t in parsed if t.tzinfo is not None and start <= t <= now]
    protected = ['INVENTORY.tsv', 'CHECK_EVENTS.tsv', 'PROVENANCE.tsv', 'LITERATURE.tsv',
                 'HUMAN_ACCESS_TIERS.tsv', 'LIBRARY_LINKS.tsv', 'TOME_BODY.tex']
    before = {name: sha(A / name) for name in protected}
    movements = [
        {'kind': 'Exact previously undecided native assertion proved and integrated',
         'actual_integration_utc': full['completed_at_utc'], 'receipt': str(full_path.relative_to(A)),
         'receipt_sha256': sha(full_path), 'native_row': native['row_id'], 'printed_label': 'thm:iv-full',
         'scope': 'Only full relation IV; no III-prime, aggregate assertion, full relative vanishing, or chapter admission.'},
        {'kind': 'Complete distinct additional proof integrated',
         'actual_integration_utc': cusp['actual_completed_utc'], 'receipt': str(cusp_path.relative_to(A)),
         'receipt_sha256': sha(cusp_path), 'proof_label': 'thm:iv-full:proof-cusps',
         'scope': 'Source-aware direct cusp method for the existing IV theorem; zero new native results or independent main procedures.'},
    ]
    gates = previous['current_main_gates'].copy()
    gates['H17'] = 'The exact native full relation IV is proved and integrated, with its complete four-strand/V4 argument and a distinct complete source-aware cusp proof. III-prime and aggregate native assertions are not thereby admitted.'
    gates['arithmetic_section'] = 'The arithmetic quotient remains the sole active chapter. The strongest accepted full relative-quotient gate remains unresolved; homological cofinality in the isolated BCL attack is not a smaller gate or qualifying movement.'
    record = dict(review=8, identity=WHO, scheduled_utc=DUE.isoformat(), actual_utc=now.isoformat(),
        delay_seconds=(now-DUE).total_seconds(), scheduled_interval_start_utc=start.isoformat(),
        census=dict(rows=len(inventory), status_counts=dict(collections.Counter(r['status'] for r in inventory)), check_events=len(events)),
        qualifying_movement=True, accepted_movements=movements,
        consecutive_no_movement_reviews_before=0, consecutive_no_movement_reviews=0,
        exclusions=['BCL source-aware cofinality dossier without a strictly smaller residual gate',
                    'Unintegrated quadratic-restriction or coprime-extension proposals',
                    'Source searches, metadata preparation, PDF builds, actual page views and pagination',
                    'Checkpoint transport and this review'],
        dated_events_in_period=len(period), events_without_explicit_timezone=len(untimed),
        untimed_events_policy='Preserved as received; no invented midnight or timezone.',
        current_main_gates=gates, native_full_IV_status_at_snapshot=native['status'],
        decision='continue Tome III.A', next_review_due_utc=(DUE+timedelta(hours=1)).isoformat(),
        input_hashes=before, original_completion_checker_weakened=False,
        new_procedure_credit=0, chapter_admission=False, tome_complete=False, progress_stop=False)
    assert statepath.read_bytes() == old
    R.mkdir(parents=True); (R / 'SESSION_STATE_BEFORE.json').write_bytes(old)
    columns = ['row_id', 'source', 'source_id', 'status', 'processing_state', 'printed_label', 'place', 'reason']
    output(R / 'PER_ROW_CURRENT_STATUS.tsv', columns, inventory)
    output(R / 'UNASSESSED_CURRENT_ROWS.tsv', columns, [r for r in inventory if not r['status']])
    output(R / 'DECIDED_CURRENT_ROWS.tsv', ih, [r for r in inventory if r['status']])
    output(R / 'DATED_EVENTS_IN_PERIOD.tsv', eh, period)
    output(R / 'EVENTS_WITHOUT_EXPLICIT_TIMEZONE.tsv', eh, untimed)
    (R / 'REVIEW.json').write_text(json.dumps(record, indent=2) + '\n')
    changes = dict(last_progress_review=8, tome_a_progress_review_number=8,
                   last_progress_review_at=now.isoformat(), consecutive_no_movement_reviews=0,
                   next_progress_review_due=record['next_review_due_utc'])
    state.update(changes)
    assert all(state[k] == json.loads(old)[k] for k in state if k not in changes)
    assert statepath.read_bytes() == old and before == {name: sha(A / name) for name in protected}
    tmp = statepath.with_suffix('.review08.tmp'); assert not tmp.exists()
    tmp.write_text(json.dumps(state, indent=2) + '\n'); tmp.replace(statepath)
    message = '\n## ' + now.isoformat() + ' — Eighth scheduled Tome A progress review\n\n'
    message += 'Qualifying movement: exact native relation IV integrated at ' + full['completed_at_utc']
    message += '; complete distinct direct cusp proof integrated at ' + cusp['actual_completed_utc'] + '. '
    message += 'No new independent procedure is credited by this review. BCL cofinality, proposals, builds, views, pagination and saves are excluded. '
    message += 'Every current inventory row is frozen in records/C5_progress_reviews/review_08. Streak: 0. Continue Tome III.A; next review due ' + record['next_review_due_utc'] + '.\n'
    for path, value in [(A / 'PROGRESS_LEDGER.md', message),
                        (S / 'PROGRESS_LEDGER.md', message.replace('records/C5_progress_reviews/review_08', 'TOME_III_A/records/C5_progress_reviews/review_08'))]:
        with path.open('a') as f: f.write(value)
    receipt = dict(actual_utc=now.isoformat(), review_sha256=sha(R / 'REVIEW.json'),
        state_after_sha256=sha(statepath), movement=True, streak=0,
        next_review_due=record['next_review_due_utc'], progress_stop=False)
    (R / 'COMMITTED.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
