"""Fifth scheduled A review. Only actual canonical incorporation counts."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import collections, csv, hashlib, json

A = Path(__file__).resolve().parents[1]
S = A.parent
R = A/'records/C5_progress_reviews/review_05'
IDENTITY = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
csv.field_size_limit(10**9)

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def table(path):
    with path.open(newline='') as stream:
        reader = csv.DictReader(stream, delimiter='\t')
        return reader.fieldnames, list(reader)

def out(path, fields, rows):
    with path.open('x', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows({key: row[key] for key in fields} for row in rows)

statepath = S/'C5_SESSION_STATE.json'
old = statepath.read_bytes()
state = json.loads(old)
now = datetime.now(timezone.utc)
due = datetime.fromisoformat(state['next_progress_review_due'])
assert now >= due and state['active_tome'] == 'TOME_III_A'
assert state['last_progress_review'] == 4 and state['consecutive_no_movement_reviews'] == 1
assert not R.exists()
period_start = due-timedelta(hours=1)
names = ['INVENTORY.tsv', 'CHECK_EVENTS.tsv', 'TOME_BODY.tex']
before = {name: sha(A/name) for name in names}
ih, inventory = table(A/'INVENTORY.tsv')
eh, events = table(A/'CHECK_EVENTS.tsv')
assert len(inventory) == len({row['row_id'] for row in inventory})
assert len(events) == len({row['check_id'] for row in events})
parsed_events = [(row, datetime.fromisoformat(row['date'])) for row in events]
untimed_events = [row for row, at in parsed_events if at.tzinfo is None]
period = [row for row, at in parsed_events if at.tzinfo is not None and period_start <= at <= now]
integration = A/'records/C5_root/dihedral_recovery_integration/INTEGRATION.json'
movements = []
if integration.exists():
    item = json.loads(integration.read_text())
    at = datetime.fromisoformat(item['completed_at_utc'])
    assert item['status'] == 'APPLIED'
    assert period_start <= at <= now
    assert item['census_after']['rows']-item['census_before']['rows'] == 6
    source = 'chapters/01f_dihedral_joint_quotients.tex'
    assert sha(A/source) == item['after_hashes'][source]
    ids = {'A-b275d20314287fadf9e6','A-4ccb52e3e4097f6141bb','A-7761db0b0d92a401a32a',
           'A-ca757d1368fee2e68b3b','A-0c415c9fe1fe1beeab1b','A-be8b60b4a1bcec556cdb'}
    scoped = [row for row in inventory if row['row_id'] in ids]
    assert len(scoped) == 6 and all(row['status'] == 'proved' for row in scoped)
    for row in scoped:
        assert any(e['statement_id'] == row['printed_label'] for e in events)
    movements.append(dict(criteria=['a','b','d'], at_utc=at.isoformat(),
        description='Six checked auxiliary statements and seven full proofs incorporated; actual dihedral image, joint relative vanishing, and strict residual reduction.',
        receipt=str(integration.relative_to(A)), receipt_sha256=sha(integration),
        chapter_source_sha256=sha(A/source), new_inventory_ids=sorted(ids),
        scope=r'\(B_{\mathrm{rel}}\cong L_{\mathrm{joint}}/(L_{\mathrm{joint}}\cap C_{\mathrm{rel}})\), with \(L_{\mathrm{joint}}\subsetneq N_{\mathrm{ar}}\); no full relative vanishing.'))
movement = bool(movements)
streak = 0 if movement else state['consecutive_no_movement_reviews']+1
stop = streak >= 2
gates = dict(
    relative_abelian_quotient=(r'\(B_{\mathrm{rel}}\cong L_{\mathrm{joint}}/(L_{\mathrm{joint}}\cap C_{\mathrm{rel}})\), with \(N_{\mathrm{ar}}=L_{\mathrm{joint}}C_{\mathrm{rel}}\) and \(L_{\mathrm{joint}}\subsetneq N_{\mathrm{ar}}\). The remaining condition is \(L_{\mathrm{joint}}\subseteq C_{\mathrm{rel}}\).' if movement else r'No new canonical residual reduction has been integrated in this interval.'),
    arithmetic_section='Previously counted O1 and cubic results have been restored, with exact scoped evidence and no repeated mathematical movement credit.',
    H17='The separate original statement-only attempt and its first continuation remain incomplete at marked outer-action compatibility U1 and exact coefficient U2. Root source-aware algebra and human-interface checks are separately recorded, not a completed independent main-theorem re-proof.',
    later_chapters='Unassessed. Blank processing states are not declarations that all underlying mathematical questions are open.',
    whole_tome='Incomplete: chapter admission, full source/method census, separate referee, two complete readings and final two-edition review are not claimed.')
assert statepath.read_bytes() == old and before == {name: sha(A/name) for name in names}
R.mkdir(parents=True)
(R/'SESSION_STATE_BEFORE.json').write_bytes(old)
cols = ['row_id','source','source_id','status','processing_state','printed_label','place','reason']
out(R/'PER_ROW_CURRENT_STATUS.tsv', cols, inventory)
out(R/'UNASSESSED_CURRENT_ROWS.tsv', cols, [row for row in inventory if not row['status']])
out(R/'DECIDED_CURRENT_ROWS.tsv', ih, [row for row in inventory if row['status']])
out(R/'DATED_EVENTS_IN_PERIOD.tsv', eh, period)
out(R/'EVENTS_WITHOUT_EXPLICIT_TIMEZONE.tsv', eh, untimed_events)
record = dict(review=5, identity=IDENTITY, scheduled_utc=due.isoformat(), actual_utc=now.isoformat(),
    delay_seconds=(now-due).total_seconds(), scheduled_interval_start_utc=period_start.isoformat(),
    census=dict(rows=len(inventory), status_counts=dict(collections.Counter(row['status'] for row in inventory)), check_events=len(events)),
    qualifying_movement=movement, accepted_movements=movements,
    exclusions=['Reapplication of already counted O1/cubic work','Recovered historical records and repeated procedure labels',
        'Unintegrated H17 source-aware checks and incomplete independent attempts','Builds, page views, packaging, receipts and this review'],
    dated_events_in_period=len(period), events_without_explicit_timezone=len(untimed_events),
    untimed_events_policy='Preserved as received and excluded from timed interval selection; movement is dated by its exact canonical integration receipt.', current_main_gates=gates,
    consecutive_no_movement_reviews_before=1, consecutive_no_movement_reviews=streak,
    decision=('stop mathematical work on Tome III.A under the two-review rule; finish its truthful folder and both editions, then deliver the final run package' if stop else 'continue Tome III.A'),
    next_review_due_utc=(due+timedelta(hours=1)).isoformat() if not stop else None,
    input_hashes=before, original_completion_checker_weakened=False, new_procedure_credit=0,
    chapter_admission=False, tome_complete=False, progress_stop=stop)
(R/'REVIEW.json').write_text(json.dumps(record, indent=2)+'\n')
state.update(last_progress_review=5, tome_a_progress_review_number=5,
    last_progress_review_at=now.isoformat(), consecutive_no_movement_reviews=streak,
    next_progress_review_due=record['next_review_due_utc'])
if stop:
    state.update(tome_a_progress_stop_triggered_at_utc=now.isoformat(), tome_a_progress_stop_review=5,
        tome_a_stop_closure_pending=True, tome_a_complete_under_point_1=False)
assert all(state[k] == json.loads(old)[k] for k in state if k.startswith('tome_b_'))
assert statepath.read_bytes() == old
statepath.write_text(json.dumps(state, indent=2)+'\n')
message = '\n## '+now.isoformat()+' — Fifth scheduled Tome A progress review\n\n'
message += 'The complete current per-row inventory is frozen in records/C5_progress_reviews/review_05. Census: '+json.dumps(record['census'])+'. '
message += ('The six dihedral/joint/residual results and seven full proofs were actually incorporated in this interval. The strict residual reduction is new canonical movement; it does not prove full relative vanishing. ' if movement else 'No qualifying canonical movement occurred in this interval. ')
message += 'Recovery, previous cubic/O1 work, incomplete H17 attempts and packaging are excluded. Consecutive no-movement reviews: '+str(streak)+'. Decision: '+record['decision']+'.\n'
for path, content in [(A/'PROGRESS_LEDGER.md', message), (S/'PROGRESS_LEDGER.md', message.replace('records/C5_progress_reviews/review_05','TOME_III_A/records/C5_progress_reviews/review_05'))]:
    with path.open('a') as stream:
        stream.write(content)
receipt = dict(actual_utc=now.isoformat(), review_sha256=sha(R/'REVIEW.json'),
    state_after_sha256=sha(statepath), movement=movement, streak=streak,
    next_review_due=record['next_review_due_utc'], progress_stop=stop)
(R/'COMMITTED.json').write_text(json.dumps(receipt, indent=2)+'\n')
print(json.dumps(receipt, indent=2))
