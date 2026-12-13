"""Record the first actual Tome A review, preserving every row's current state."""
from pathlib import Path
import argparse, collections, csv, datetime, hashlib, json

A = Path(__file__).resolve().parents[1]
S = A.parent
R = A / 'records/C5_progress_reviews/review_01'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
csv.field_size_limit(10**9)

def sha(p):
    h = hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda: f.read(1024*1024), b''): h.update(b)
    return h.hexdigest()

def read_table(p):
    with p.open(newline='') as f:
        r = csv.DictReader(f, delimiter='\t')
        return r.fieldnames, list(r)

def write_table(p, cols, rows):
    with p.open('x', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows({k:r[k] for k in cols} for r in rows)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--execute', action='store_true')
    p.add_argument('--root-reviewed', action='store_true')
    args = p.parse_args()
    assert args.execute and args.root_reviewed
    state_path = S/'C5_SESSION_STATE.json'
    state_bytes = state_path.read_bytes()
    state = json.loads(state_bytes)
    now = datetime.datetime.now(datetime.timezone.utc)
    date = datetime.datetime.fromisoformat
    due = date(state['next_progress_review_due'])
    start = date(state['tome_a_started_at_utc'])
    assert now >= due and state['active_tome'] == 'TOME_III_A'
    assert state['last_progress_review'] == state['tome_a_progress_review_number'] == 0
    assert state['consecutive_no_movement_reviews'] == 0
    assert state['tome_b_stop_closure_completed'] and not R.exists()
    cols, inventory = read_table(A/'INVENTORY.tsv')
    event_cols, events = read_table(A/'CHECK_EVENTS.tsv')
    assert len(inventory) == len({r['row_id'] for r in inventory}) == 10432
    counts = dict(collections.Counter(r['status'] for r in inventory))
    assert counts == {'':10422, 'proved':10}
    assert len(events) == 42
    assert all(start <= date(r['date']) <= now for r in events)
    assert sha(A/'INVENTORY.tsv') == '8bdf65a797a5e98b420fcde8b070c51d6b2ec3a6bf91593a45d075f7fe17fe6c'
    integrated = []
    for path, scope in [
        ('records/C5_root/f61/FIRST_ARITHMETIC_REGISTRY_BINDING.json',
         'Five checked printed results; one native F61 entry decided; four auxiliary identities. One section integration.'),
        ('records/C5_root/structural_integration_01/REGISTRY_BINDING.json',
         'Four checked printed results; three detailed native results and one overlapping introductory occurrence; one auxiliary parity identity. One section integration.')]:
        record = json.loads((A/path).read_text())
        assert start <= date(record['at_utc']) <= now
        integrated.append({'receipt':path,'receipt_sha256':sha(A/path),
                           'integrated_utc':record['at_utc'],'scope':scope,
                           'qualifying_clauses':['a','b'],'counting':'Alternative evidence of the same integrated work; not additive theorem counts.'})
    assert sha(A/'chapters/01_arithmetic_quotient.tex') == '5d0d641b83cad04150d83bec660ae8499a4357c4b853e59fa96d344caeb37fcc'
    assert sha(A/'chapters/01b_structural_quotients.tex') == 'c2b1399c9522cf02fd489211fbff3548ef8c9fb9790afdab8e6495525f715409'
    next_due = due + datetime.timedelta(hours=1)
    R.mkdir(parents=True)
    (R/'SESSION_STATE_BEFORE.json').write_bytes(state_bytes)
    (R/'PROGRESS_LEDGER_BEFORE.md').write_bytes((A/'PROGRESS_LEDGER.md').read_bytes())
    status_cols = ['row_id','source','source_id','status','processing_state','printed_label','place','reason']
    write_table(R/'PER_ROW_STATUS.tsv',status_cols,inventory)
    write_table(R/'UNASSESSED_ROWS.tsv',status_cols,[r for r in inventory if not r['status']])
    write_table(R/'DECIDED_ROWS.tsv',cols,[r for r in inventory if r['status']])
    write_table(R/'CHECK_EVENTS_PERIOD.tsv',event_cols,events)
    gates = {
      'whole_tome': 'Incomplete: all 10,422 unassessed source-processing states still require individual scope decisions; only the opening arithmetic sections are integrated. The complete chapter sequence, exact human-import census, two complete readings, independent referee review, whole-edition final page reviews and unchanged completion checker remain pending.',
      'relative_abelian_quotient': 'The canonical structural proof identifies G_ab with U times B_rel, where B_rel=N/closure(<[G,N],K>). It identifies relative characters with Hom(B_rel,F_p). It does not prove B_rel=0. The strongest integrated reduction is this marked quotient; new low-central, dihedral, odd-target and cubic arguments remain outside canonical acceptance at this review.',
      'F61': 'The native restricted inflation claim is accepted at its received scope, with its finite affine congruence and order-nine detector. No stronger whole-GT cohomology claim is inferred.',
      'later_chapters': 'The adopted plan gives explicit candidate row lists. Their mathematical statuses remain unassessed; placement metadata and inherited checks are not new decisions.',
      'unassessed_is_not_open': 'Blank status fields are unresolved processing work. They are not a claim that the corresponding mathematical statements are open problems.'}
    (R/'CURRENT_MAIN_GATES.json').write_text(json.dumps(gates,indent=2)+'\n')
    review = {
      'run':'SERIES_BOOK_III_C5','tome':'TOME_III_A','review':1,'identity':WHO,
      'scheduled_utc':due.isoformat(),'actual_utc':now.isoformat(),
      'interval_start_utc':start.isoformat(),'delay_seconds':(now-due).total_seconds(),
      'delay_reason':'Review began after the scheduled instant during continuation of the active source and edition checks; its actual execution time is recorded without backdating.',
      'census':{'initial_rows':10427,'current_rows':10432,'status_counts':counts,
                'native_decided_occurrences':5,'auxiliary_added_rows':5,
                'printed_numbered_results':9,'explicit_open_verdicts':0,
                'unassessed_by_source':dict(collections.Counter(r['source'] for r in inventory if not r['status']))},
      'qualifying_movement':True,'accepted_movements':integrated,
      'movement_exclusions':['Inventory initialization and routing','Freezes and unintegrated worker results','Source-convention clarification as an extra result','Builds and page viewing','Checkpoint preparation and saves','This progress review'],
      'anti_double_counting':'Ten processing rows are nine printed results. The introductory structural occurrence is an alias of detailed proofs. Forty-two event rows are not forty-two independent procedures or movements. The two integrations count once each; their inventory decisions do not create an additional count.',
      'period_event_rows':len(events),'event_types':dict(collections.Counter(r['type'] for r in events)),
      'current_main_gates':gates,'consecutive_no_movement_reviews_before':0,
      'consecutive_no_movement_reviews':0,'decision':'continue Tome III.A',
      'next_review_due_utc':next_due.isoformat(),'review_schedule':'Original three-hour instant followed by hourly scheduled instants.',
      'tome_complete_under_point_1':False,'chapter_admission_claimed':False,
      'new_independent_proof_credit_from_review':0,'human_expert_review':False,
      'input_hashes':{n:sha(A/n) for n in ['INVENTORY.tsv','CHECK_EVENTS.tsv','TOME_PLAN.md','OPEN_DECISIONS.md','chapters/01_arithmetic_quotient.tex','chapters/01b_structural_quotients.tex']},
      'files':[{'path':str(x.relative_to(A)),'bytes':x.stat().st_size,'sha256':sha(x)} for x in sorted(R.iterdir()) if x.is_file()]}
    (R/'REVIEW.json').write_text(json.dumps(review,indent=2)+'\n')
    ledger = '\n\n## '+now.isoformat()+' — First timed Tome A progress review\n\n'
    ledger += 'Due '+due.isoformat()+'. Actual execution is recorded above. Two completed section integrations qualify as movement: the five-result finite congruence section and the four-result structural quotient section. Their nine printed results decide five native occurrences (including one overlapping introductory occurrence) and add five auxiliary rows. The inventory has 10,432 rows: 10 proved and 10,422 unassessed. Every row\'s current state and all 42 in-period check events are frozen in `records/C5_progress_reviews/review_01/`. Check-event counts, aliases and alternative movement clauses are not additive result or procedure counts.\n\n'
    ledger += 'The canonical main gate remains the marked relative quotient B_rel=N/closure(<[G,N],K>); its vanishing is not proved. Pending low-central, dihedral, odd-cohomology and cubic work is not counted. The remaining tome-wide source decisions and completion gates are unchanged. Metadata, source-convention clarification, builds, page views and saves add no movement.\n\n'
    ledger += 'Decision: continue Tome III.A. Consecutive reviews without movement: 0. Next review due '+next_due.isoformat()+'. Review SHA-256: `'+sha(R/'REVIEW.json')+'`.\n'
    assert state_path.read_bytes() == state_bytes
    with (A/'PROGRESS_LEDGER.md').open('a') as f: f.write(ledger)
    with (S/'PROGRESS_LEDGER.md').open('a') as f: f.write(ledger.replace('`records/C5_progress_reviews/review_01/`','`TOME_III_A/records/C5_progress_reviews/review_01/`'))
    state.update(last_progress_review=1,last_progress_review_at=now.isoformat(),
                 tome_a_progress_review_number=1,consecutive_no_movement_reviews=0,
                 next_progress_review_due=next_due.isoformat())
    assert all(state[k] == json.loads(state_bytes)[k] for k in state if k.startswith('tome_b_'))
    state_path.write_text(json.dumps(state,indent=2)+'\n')
    committed={'actual_utc':now.isoformat(),'review_sha256':sha(R/'REVIEW.json'),
               'session_state_after_sha256':sha(state_path),'next_review_due':next_due.isoformat(),
               'movement':True,'consecutive_no_movement_reviews':0}
    (R/'COMMITTED.json').write_text(json.dumps(committed,indent=2)+'\n')
    print(json.dumps(committed,indent=2))

if __name__ == '__main__': main()
