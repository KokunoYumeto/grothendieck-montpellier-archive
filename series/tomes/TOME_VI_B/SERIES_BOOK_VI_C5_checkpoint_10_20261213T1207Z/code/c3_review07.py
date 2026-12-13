#!/usr/bin/env python3
"""Scheduled seventh C3 progress review. Preparation is not a review.

Run only at/after 2026-12-12 14:18:51 UTC. No inventory or completion-gate
mutation. All decisions use the execution-time snapshot, not preparation counts.
GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B.
"""
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
import csv
import hashlib
import io
import json
import re

B = Path(__file__).resolve().parents[1]
assert B.name == 'TOME_VI_B' and Path(__file__).resolve().parent == B/'code', 'Install the reviewed script in code before execution.'
P = B / 'records/C3_REVIEW07_CP12_PREPARATION'
R = B / 'records/C3_REVIEW_07'
OLD = B / 'records/C3_REVIEW_06'
DUE = datetime(2026, 12, 12, 14, 18, 51, tzinfo=timezone.utc)
ATTR = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def parsedate(value):
    try:
        value = datetime.fromisoformat(value.replace('Z', '+00:00'))
        return value if value.tzinfo else None
    except (ValueError, TypeError, AttributeError):
        return None


def read_tsv(data):
    reader = csv.DictReader(io.StringIO(data.decode('utf-8-sig')), delimiter='\t')
    return reader.fieldnames, list(reader)


def is_open(row):
    return any(s in row['status'].lower() for s in ('open', 'partial'))


def is_pending(row):
    return not row['status'].strip()


def is_refuted(row):
    return any(s in row['status'].lower() for s in ('false', 'refuted', 'counterexample to'))


def is_new_decision(old, row):
    if is_pending(row):
        return False
    if old is None or is_pending(old):
        return True
    if is_open(old) and not is_open(row):
        return True
    return not is_open(row) and is_refuted(old) != is_refuted(row)


def is_proof_event(event):
    kind = event['type'].lower().replace('-', ' ')
    return (any(s in kind for s in ('proof check', 'proof and source status check', 'reproof', 're proof',
                                   'formal certificate', 'computation',
                                   'used and rechecked', 'refuted'))
            and bool(event['outcome'].strip())
            and 'background' not in kind)


def row_keys(row):
    keys = {row['row_id']}
    for field in ('printed_label', 'printed_components', 'source_id'):
        keys.update(x.strip() for x in re.split(r'[;,]', row.get(field, '')) if x.strip())
    return keys


def event_keys(event):
    return {x.strip() for field in ('statement_id', 'original_statement_id')
            for x in re.split(r'[;,]', event.get(field, '')) if x.strip()}


def canonical_event(event, fields):
    return tuple(event.get(k, '') for k in fields)


def new_multiset_rows(current, previous, fields):
    remaining = Counter(canonical_event(r, fields) for r in previous)
    added = []
    for row in current:
        key = canonical_event(row, fields)
        if remaining[key]:
            remaining[key] -= 1
        else:
            added.append(row)
    return added


def applied_admission_scope(path, data, capture):
    """Normalize a guarded APPLIED receipt; this does not establish movement.

    Its approved historical inventory snapshot supplies candidate identities.
    The unchanged live-label and central-proof requirements still apply below.
    """
    assert data.get('root_approval_sha256') and isinstance(data.get('written'), dict)
    approval_path = path.parent/'ROOT_APPROVAL.json'
    approval_bytes = capture(approval_path)
    assert sha_bytes(approval_bytes) == data['root_approval_sha256']
    approval = json.loads(approval_bytes)
    assert approval.get('root_approved') is True
    assert approval.get('root_candidate_review_complete') is True
    assert approval['packet_manifest_sha256'] == data['packet_manifest_sha256']
    applied_path = path.parent/'INVENTORY_AS_APPLIED.tsv'
    applied_bytes = capture(applied_path)
    assert sha_bytes(applied_bytes) == data['written']['INVENTORY.tsv']
    before_path = path.parent/'before/INVENTORY.tsv'
    before_bytes = capture(before_path)
    _, before = read_tsv(before_bytes)
    _, applied = read_tsv(applied_bytes)
    before_by_id = {r['row_id']:r for r in before}
    applied_by_id = {r['row_id']:r for r in applied}
    assert len(before_by_id) == len(before) and len(applied_by_id) == len(applied)
    assert {r['row_id'] for r in before if r['source']=='index'} == {
        r['row_id'] for r in applied if r['source']=='index'}
    added_printed = [r for r in applied if r['source']=='printed statement'
                     and r['row_id'] not in before_by_id]
    assert all(r['printed_label'].strip() for r in added_printed)
    sources = [r['row_id'] for r in applied if r['source']=='index'
               and is_new_decision(before_by_id.get(r['row_id']), r)]
    for name, digest in approval.get('reviewed_stage_hashes', {}).items():
        assert data['written'].get('chapters/'+name) == digest
    evidence = [{'path':p, 'sha256':sha_bytes(capture(p))}
                for p in (approval_path, before_path, applied_path)]
    return dict(data, source_rows=sources,
                printed_labels=[r['printed_label'] for r in added_printed],
                scope=approval.get('scope', ''),
                receipt_schema='guarded APPLIED.json with approved historical inventory',
                supporting_evidence=evidence,
                written_tex_hashes={p:h for p,h in data['written'].items() if p.endswith('.tex')})


def main():
    now = datetime.now(timezone.utc)
    if now < DUE:
        raise SystemExit('Not due: no review or file write before ' + DUE.isoformat())
    if R.exists():
        raise SystemExit('Review07 already exists; preserve it and do not overwrite.')
    snapshot = {}

    def capture(path):
        path = path.resolve()
        if path not in snapshot:
            snapshot[path] = path.read_bytes()
        return snapshot[path]

    def obj(path):
        return json.loads(capture(path))

    preparation = obj(P/'PREPARATION.json')
    for name, digest in preparation['review06_bindings'].items():
        assert sha_bytes(capture(OLD/name)) == digest, 'Review06 changed: ' + name
    previous_review = obj(OLD/'REVIEW.json')
    start = parsedate(previous_review['at_utc'])
    assert start and start < DUE <= now
    fields, rows = read_tsv(capture(B/'INVENTORY.tsv'))
    _, previous = read_tsv(capture(OLD/'ALL_ROW_STATES.tsv'))
    by_id = {r['row_id']: r for r in rows}
    old_by_id = {r['row_id']: r for r in previous}
    assert len(by_id) == len(rows) and len(old_by_id) == len(previous), 'Duplicate inventory row id'
    assert {r['row_id'] for r in rows if r['source']=='index'} == {
        r['row_id'] for r in previous if r['source']=='index'}, 'Original row identities changed'
    original = [r for r in rows if r['source']=='index']
    assert len(original) == sum(r['source']=='index' for r in previous)
    old_labels = {key for row in previous for key in row_keys(row) if ':' in key}
    cf, all_checks = read_tsv(capture(B/'CHECK_EVENTS.tsv'))
    _, previous_checks = read_tsv(capture(OLD/'C3_CHECK_EVENTS_AT_REVIEW.tsv'))
    current_checks = [r for r in all_checks if 'SERIES_BOOK_VI_C3' in r['who']]
    added_checks = new_multiset_rows(current_checks, previous_checks, cf)
    removed_checks = new_multiset_rows(previous_checks, current_checks, cf)
    dated_added = [e for e in added_checks if parsedate(e['date']) and start < parsedate(e['date']) <= now]
    proof_added = [e for e in dated_added if is_proof_event(e)]
    proof_all = [e for e in all_checks if is_proof_event(e)]
    proof_index = defaultdict(list)
    for index, event in enumerate(proof_all):
        for key in event_keys(event):
            proof_index[key].append(index)

    def matching_proofs(row):
        return [proof_all[i] for i in sorted({i for k in row_keys(row) for i in proof_index[k]})]

    # Read only TeX files reachable through literal input/include commands.
    tex_sources, label_paths = {}, defaultdict(list)
    def visit(path):
        path = path.resolve()
        if path in tex_sources or not path.is_relative_to(B):
            return
        if not path.exists():
            return
        text = capture(path).decode('utf-8')
        text = re.sub(r'(?<!\\)%[^\n]*', '', text)
        tex_sources[path] = text
        for label in re.findall(r'\\label\{([^{}]+)\}', text):
            label_paths[label].append(str(path.relative_to(B)))
        for name in re.findall(r'\\(?:input|include)\{([^{}]+)\}', text):
            if '#' in name:
                continue
            child = B/name
            if not child.suffix:
                child = child.with_suffix('.tex')
            visit(child)
    visit(B/'TOME.tex')

    # Admission receipts are evidence only when dated in this review interval.
    admissions, unrecognized_receipts = [], []
    admission_paths = set((B/'records').glob('C3*/**/ADMISSION.json'))
    admission_paths.update((B/'records').glob('C3*/**/APPLIED.json'))
    for path in sorted(admission_paths):
        if any(part in ('before', 'before_admission') for part in path.parts):
            continue
        data = obj(path)
        at = parsedate(data.get('at_utc'))
        if not (at and start < at <= now):
            continue
        if path.name == 'APPLIED.json':
            if not (data.get('root_approval_sha256') and isinstance(data.get('written'), dict)
                    and 'INVENTORY.tsv' in data['written']):
                unrecognized_receipts.append({'path':str(path.relative_to(B)),
                    'sha256':sha_bytes(capture(path)), 'at_utc':at.isoformat(),
                    'reason':'Unrecognized applied-receipt schema; not counted as admission.'})
                continue
            data = applied_admission_scope(path, data, capture)
        sources = list(data.get('source_rows', []))
        if data.get('source_row'):
            sources.append(data['source_row'])
        if data.get('idea'):
            sources.append('B-IDEA-' + data['idea'])
        labels = list(data.get('printed_labels', []))
        ranges = ' '.join(str(data.get(k, '')) for k in ('number_range', 'chapter_number_range'))
        chapters = set(re.findall(r'(\d+)\.\d+', ranges))
        range_numbers = re.findall(r'(\d+)\.(\d+)', ranges)
        amount = data.get('numbered_results_added', data.get('numbered_added'))
        admitted_numbers = set()
        if range_numbers and isinstance(amount, int) and amount > 0:
            chapter, end = map(int, range_numbers[-1])
            admitted_numbers = {f'{chapter}.{n}' for n in range(end-amount+1, end+1)}
        if str(data.get('chapter', '')).isdigit():
            chapters.add(str(data['chapter']))
        admitted_new_printed = []
        for row in rows:
            if row['source'] != 'printed statement' or row['row_id'] in old_by_id:
                continue
            chapter = re.search(r'Chapter\s*(\d+)', row['place'], re.I)
            numbers = set(re.findall(r'\b\d+\.\d+\b', row['place']))
            inferred = bool(numbers & admitted_numbers)
            if row['printed_label'] in labels or inferred:
                admitted_new_printed.append(row['row_id'])
        admissions.append({'path':str(path.relative_to(B)), 'sha256':sha_bytes(capture(path)),
                           'at_utc':at.isoformat(), 'source_rows':sources,
                           'printed_labels':labels, 'new_printed_row_candidates':admitted_new_printed,
                           'receipt_schema':data.get('receipt_schema', 'ADMISSION.json'),
                           'supporting_evidence':[dict(e, path=str(e['path'].relative_to(B)))
                                                  for e in data.get('supporting_evidence', [])],
                           'written_tex_hashes':data.get('written_tex_hashes', {}),
                           'declared_scope':data.get('scope', data.get('primary_scope', ''))})

    changes, decisions, unsupported_decisions = [], [], []
    for row in rows:
        old = old_by_id.get(row['row_id'])
        changed = fields if old is None else [f for f in fields if row.get(f,'') != old.get(f,'')]
        if not changed:
            continue
        changes.append({'row_id':row['row_id'], 'change':'added' if old is None else 'changed',
                        'changed_fields':';'.join(changed), 'before':json.dumps(old,ensure_ascii=False),
                        'after':json.dumps(row,ensure_ascii=False)})
        if not is_new_decision(old, row):
            continue
        proofs = matching_proofs(row)
        labels = sorted(k for k in row_keys(row) if k in label_paths)
        receipt_paths = [a['path'] for a in admissions if row['row_id'] in a['source_rows'] or
                         row['row_id'] in a['new_printed_row_candidates']]
        supported = bool(proofs) and (bool(labels) or (is_open(row) and bool(row['reason'].strip())))
        item = {'row_id':row['row_id'], 'source':row['source'], 'before':old['status'] if old else '',
                'after':row['status'], 'added_row':old is None, 'place':row['place'],
                'live_labels':';'.join(labels), 'admission_receipts':';'.join(receipt_paths),
                'proof_events':json.dumps(proofs,ensure_ascii=False), 'reason':row['reason']}
        (decisions if supported else unsupported_decisions).append(item)
    for key in sorted(old_by_id.keys() - by_id.keys()):
        changes.append({'row_id':key,'change':'removed','changed_fields':'all',
                        'before':json.dumps(old_by_id[key],ensure_ascii=False),'after':'null'})

    # Report the exact previously checked factor-row retirement, without adding
    # it to any movement criterion or changing the all-row comparison.
    editorial_consolidations = []
    for item in obj(P/'EDITORIAL_CONSOLIDATIONS.json'):
        evidence_path = B/item['receipt_path']
        evidence = obj(evidence_path)
        assert sha_bytes(capture(evidence_path)) == item['receipt_sha256']
        retired = [r for r in evidence['retired_rows']['INVENTORY.tsv']
                   if r['row_id'] == item['retired_row_id']]
        assert len(retired) == 1
        before = old_by_id[item['retired_row_id']]
        assert all(before.get(k) == val for k,val in retired[0].items())
        editorial_consolidations.append(dict(item, recorded_at_utc=evidence['at_utc'],
            present_in_baseline=True, removed_from_current=item['retired_row_id'] not in by_id,
            replacement_label_reachable=item['current_unnumbered_label'] in label_paths,
            counts_as_mathematical_movement=False,
            qualification='The full independent proof and intermediate admission remain historical. This removes one redundant numbered row; it does not reverse either original decision or add movement.'))

    integrated = []
    for a in admissions:
        eligible = []
        for key in a['new_printed_row_candidates']:
            row = by_id[key]
            if not is_pending(row) and row['printed_label'] in label_paths and matching_proofs(row):
                eligible.append(key)
        explicit = [label for label in a['printed_labels'] if label not in old_labels and label in label_paths and any(
            label in row_keys(r) and not is_pending(r) and matching_proofs(r) for r in rows)]
        if eligible or explicit:
            integrated.append(dict(a, checked_new_printed_rows=eligible,
                                   checked_explicit_live_labels=explicit))

    pending_keys = defaultdict(set)
    for row in rows:
        if is_pending(row):
            for key in row_keys(row):
                pending_keys[key].add(row['row_id'])
    pending_events = []
    for event in proof_added:
        linked = sorted({rid for key in event_keys(event) for rid in pending_keys[key]})
        if linked:
            pending_events.append(dict(event, undecided_row_ids=';'.join(linked)))

    # Changed gate wording never proves strict reduction. Optional explicit records
    # must name the old/new gates, a printed proof label, and exact new central events.
    gate_path = P/'GATE_REDUCTIONS_AT_DUE.json'
    reductions = obj(gate_path if gate_path.exists() else P/'GATE_REDUCTIONS.json')
    gate_reductions = []
    for item in reductions:
        row = by_id[item['row_id']]
        assert item['strictly_smaller_proved'] is True
        assert item['old_gate'] and item['new_gate'] and item['old_gate'] != item['new_gate']
        assert item['proof_label'] in label_paths
        evidence = B/item['evidence_path']
        assert sha_bytes(capture(evidence)) == item['evidence_sha256']
        qualifying = [e for e in proof_added if e['statement_id']==item['proof_label']]
        assert qualifying and row['row_id'] in old_by_id
        gate_reductions.append(dict(item, central_events=qualifying))
    reduction_ids = {x['row_id'] for x in gate_reductions}
    gates = []
    for row in rows:
        if is_open(row):
            old = old_by_id.get(row['row_id'], {})
            gates.append({'row_id':row['row_id'],'source':row['source'],'status':row['status'],
                          'place':row['place'],'printed_label':row['printed_label'],
                          'strongest_recorded_gate':row['reason'],'components':row['printed_components'],
                          'gate_record_changed':old.get('reason') != row['reason'],
                          'strict_reduction_counted':row['row_id'] in reduction_ids})

    sf, statements = read_tsv(capture(B/'STATEMENT_STATUS.tsv'))
    movement = {'a':bool(decisions), 'b':bool(integrated), 'c':bool(pending_events), 'd':bool(gate_reductions)}
    streak_before = previous_review['no_movement_streak_after']
    streak_after = 0 if any(movement.values()) else streak_before + 1
    decision = ('Continue Tome B; its original completion checker remains the completion gate. Tome A stays unopened.'
                if streak_after < 2 else
                'Two consecutive reviews without qualifying movement: stop research on Tome B, finish its folder with every state and both editions, then proceed to Tome A under the prompt rule.')
    source_changes = [r for r in rows if r['source']=='index' and old_by_id[r['row_id']]['status'] != r['status']]
    report = {'attribution':ATTR, 'at_utc':now.isoformat(),'scheduled_at_utc':DUE.isoformat(),
              'active_start_utc':previous_review['active_start_utc'],'review':7,'current_tome':'TOME_VI_B',
              'comparison_start_utc':start.isoformat(),'baseline':{'path':'records/C3_REVIEW_06/ALL_ROW_STATES.tsv',
              'sha256':sha_bytes(capture(OLD/'ALL_ROW_STATES.tsv'))},'tome_a_opened':False,
              'inventory_sha256':sha_bytes(capture(B/'INVENTORY.tsv')), 'movement':movement,
              'counts':{'all_inventory_rows':len(rows),'original':len(original),
              'determinate':sum(not is_pending(r) and not is_open(r) for r in original),
              'open_or_partial':sum(is_open(r) for r in original),'pending':sum(is_pending(r) for r in original),
              'all_undecided_rows':sum(is_pending(r) for r in rows),'all_open_or_partial_rows':len(gates),
              'source_status_changes_since_review06':len(source_changes), 'checked_decisions_all_sources':len(decisions),
              'checked_original_decisions':sum(r['source']=='index' for r in decisions),
              'checked_idea_decisions':sum(r['source']=='idea' for r in decisions),
              'new_checked_printed_rows':len({k for a in integrated for k in a['checked_new_printed_rows']}),
              'integrated_admission_receipts':len(integrated),'statement_status_rows':len(statements),
              'new_central_events':len(added_checks),'new_dated_proof_events':len(proof_added),
              'proof_events_for_still_undecided_entries':len(pending_events),
              'still_undecided_entries_with_new_checks':len({k for e in pending_events for k in e['undecided_row_ids'].split(';')}),
              'strict_gate_reductions':len(gate_reductions), 'unsupported_status_decisions_not_counted':len(unsupported_decisions)},
              'no_movement_streak_before':streak_before,'no_movement_streak_after':streak_after,
              'decision':decision,'next_review_due_utc':(DUE+timedelta(hours=1)).isoformat(),
              'editorial_consolidations':editorial_consolidations,
              'excluded_from_movement':['editorial consolidation and retirement of duplicate formal rows','restoration/unpacking','source preparation and inventories','provenance and gate answers',
              'unchanged or merely rewritten gates','side results outside inventory','builds/layout reviews','checkpoints/transfers'],
              'qualifications':['The four movement categories overlap and their counts must not be added as distinct theorems.',
              'The explicit proof-and-source-status-check event type introduced in Review04 remains recognized; earlier reviews stay sealed and no past decisions are recounted as new.',
              'Guarded APPLIED receipts supply admission candidates only after approval and historical inventory hashes agree; current reachable labels and central proof checks are still required.',
              'An open decision is not a solution of its unrestricted problem.',
              'Only newly added proof events dated in this interval support criterion(c); first-proof exposure scopes remain exactly as recorded.',
              'Criterion(d) requires an explicit proved strict reduction; a changed reason string does not count.',
              'Rewording an already determinate status or an already recorded open status does not count as a new decision.',
              'The review does not run or modify the original completion checker and does not declare this tome complete.']}

    # Fail before any output if central state changed during this bounded read.
    assert all(path.read_bytes()==data for path,data in snapshot.items()), 'Live state changed; rerun at a stable boundary'
    R.mkdir(exist_ok=False)
    def write_tsv(name, columns, data):
        with (R/name).open('w',newline='') as stream:
            writer=csv.DictWriter(stream,fieldnames=columns,delimiter='\t',lineterminator='\n')
            writer.writeheader(); writer.writerows(data)
    allstates=[dict(r,review_state='pending individual adjudication' if is_pending(r) else r['status']) for r in rows]
    write_tsv('ALL_ROW_STATES.tsv',fields+['review_state'],allstates)
    write_tsv('ALL_OPEN_ROWS.tsv',fields+['review_state'],[r for r in allstates if is_pending(r) or is_open(r)])
    write_tsv('UNDECIDED_ROWS.tsv',fields,[r for r in rows if is_pending(r)])
    write_tsv('OPEN_OR_PARTIAL_ROWS.tsv',fields,[r for r in rows if is_open(r)])
    write_tsv('PENDING_ORIGINAL_ROWS.tsv',fields,[r for r in original if is_pending(r)])
    write_tsv('ALL_ROW_CHANGES.tsv',['row_id','change','changed_fields','before','after'],changes)
    write_tsv('SOURCE_STATUS_CHANGES.tsv',['row_id','before','after','place','reason'],[
        dict(row_id=r['row_id'],before=old_by_id[r['row_id']]['status'],after=r['status'],place=r['place'],reason=r['reason']) for r in source_changes])
    write_tsv('C3_CHECK_EVENTS_AT_REVIEW.tsv',cf,current_checks)
    write_tsv('NEW_CENTRAL_CHECK_EVENTS.tsv',cf,added_checks)
    write_tsv('REMOVED_OR_CHANGED_CENTRAL_CHECK_EVENTS.tsv',cf,removed_checks)
    write_tsv('CHECKED_PENDING_ROWS.tsv',cf+['undecided_row_ids'],pending_events)
    decision_fields=['row_id','source','before','after','added_row','place','live_labels','admission_receipts','proof_events','reason']
    write_tsv('DECISION_EVIDENCE.tsv',decision_fields,decisions)
    write_tsv('UNSUPPORTED_DECISIONS_NOT_COUNTED.tsv',decision_fields,unsupported_decisions)
    write_tsv('GATES.tsv',['row_id','source','status','place','printed_label','strongest_recorded_gate','components','gate_record_changed','strict_reduction_counted'],gates)
    for name,data in [('ADMISSIONS_AT_REVIEW.json',admissions),('INTEGRATED_MOVEMENT.json',integrated),
                      ('UNRECOGNIZED_ADMISSION_RECEIPTS.json',unrecognized_receipts),
                      ('EDITORIAL_CONSOLIDATIONS.json',editorial_consolidations),
                      ('STRICT_GATE_REDUCTIONS.json',gate_reductions),('REVIEW.json',report)]:
        (R/name).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
    counts=report['counts']
    prose=f'''# Seventh formal C3 progress review

Scheduled: {DUE.isoformat()}. Recorded: {now.isoformat()}.
Comparison: Review06 at {start.isoformat()} through this execution snapshot.
Attribution: {ATTR}.

Decision: {decision}
Consecutive reviews without movement: {streak_before} before, {streak_after} after.
Next scheduled review: {report['next_review_due_utc']}.

All {len(rows)} live inventory rows were compared by row id and every field with
Review06. The {len(original)} original entries comprise {counts['determinate']} determinate,
{counts['open_or_partial']} open or partial, and {counts['pending']} undecided rows.
Across all sources there are {counts['all_undecided_rows']} undecided rows and
{counts['all_open_or_partial_rows']} open or partial rows. ALL_OPEN_ROWS.tsv
enumerates both; GATES.tsv carries each recorded open gate without inventing a
stronger theorem from changed wording. The inventory was not modified.

## Editorial change excluded from movement

The factor-resolution consolidation is recorded separately in
EDITORIAL_CONSOLIDATIONS.json. It retired one intermediate numbered factor lemma
in favor of the already proved general resolution and an unnumbered specialization.
The all-row comparison preserves that removal and every current change. Its
receipt, current row presence and live replacement label are checked at execution;
this editorial operation contributes to none of criteria (a)–(d).

## Qualifying movement since Review06

- (a) {len(decisions)} checked status decisions: {counts['checked_original_decisions']}
  original rows and {counts['checked_idea_decisions']} ideas, with newly printed
  rows separately identifiable in DECISION_EVIDENCE.tsv. Exact statuses, live
  proof labels and central check events are recorded there.
- (b) {len(integrated)} dated admission receipts bind current integrated material;
  {counts['new_checked_printed_rows']} distinct new formal rows are present in
  reachable main TeX and the inventory, with central proof checks. Details are
  in INTEGRATED_MOVEMENT.json. A standalone draft is not counted as admission.
- (c) {len(pending_events)} new central proof-check events concern
  {counts['still_undecided_entries_with_new_checks']} entries still undecided at
  execution. CHECKED_PENDING_ROWS.tsv preserves their exact scope and exposure.
  If a packet was admitted before execution, its entries are no longer in this
  pending-only count; the admission appears under (a)/(b).
- (d) {len(gate_reductions)} explicitly evidenced strictly smaller proved gates.
  Merely restating a reduction or editing a gate is not movement.

These categories overlap; their counts are not added as distinct theorems.
Production, source preparation, provenance, receipts and packaging are excluded.
No human-proof certificate, unrestricted solution of an open problem, or tome
completion is inferred from this review. The original completion gate is unchanged.
'''
    (R/'REVIEW.md').write_text(prose)
    (R/'LEDGER_APPEND.md').write_text('\n## C3 formal review 07 — '+now.isoformat()+'\n\n'+prose+'\n')
    for ledger in (B/'PROGRESS_LEDGER.md', B.parent/'PROGRESS_LEDGER.md'):
        with ledger.open('a') as stream:
            stream.write((R/'LEDGER_APPEND.md').read_text())
    assert (B/'INVENTORY.tsv').read_bytes()==snapshot[(B/'INVENTORY.tsv').resolve()], 'Inventory changed during review'
    inputs=[{'path':str(path.relative_to(B)), 'sha256':sha_bytes(data), 'bytes':len(data)} for path,data in sorted(snapshot.items())]
    (R/'INPUT_HASHES.json').write_text(json.dumps(inputs,indent=2)+'\n')
    (R/'SCRIPT.sha256').write_text(sha_bytes(Path(__file__).read_bytes())+'  code/c3_review07.py\n')
    seal=''.join(sha_bytes(path.read_bytes())+'  '+str(path.relative_to(R))+'\n' for path in sorted(R.rglob('*')) if path.is_file())
    (R/'RECORD_SHA256SUMS').write_text(seal)
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
