#!/usr/bin/env python3
"""Apply the root-approved SOURCE001 documentary append, without proof promotion.

Existing master bytes are preserved as prefixes. This is intentionally a one-shot
operation: a completed receipt makes a later invocation validation-only.
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter, defaultdict
import csv, hashlib, io, json, os

W = Path('/workspace/scratch/5bf771930fc0')
R = W / 'TOME_II_B'
D = R / 'records'
S = D / 'SOURCE_RECORDS'
RECEIPT = D / 'SOURCE001_DOCUMENTARY_INTEGRATION_RECEIPT.json'
APPROVAL = D / 'SOURCE001_ROOT_APPROVAL_20261205.json'
BACKUP = W / 'tmp_work_source001_approved'

def sha(b):
    return hashlib.sha256(b).hexdigest()

def canon(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':'))

def rh(x):
    return sha(canon(x).encode())

def tsv(p):
    return list(csv.DictReader(p.open(encoding='utf-8-sig', newline=''), delimiter='\t'))

def jsonl(p):
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]

def append_tsv_bytes(rows, columns):
    b = io.StringIO(newline='')
    w = csv.DictWriter(b, fieldnames=columns, delimiter='\t', lineterminator='\r\n')
    w.writerows(rows)
    return b.getvalue().encode()

def lines(rows):
    return ''.join(json.dumps(r, ensure_ascii=False, sort_keys=True) + '\n' for r in rows).encode()

def immutable(p, value):
    with p.open('xb') as f:
        f.write((json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode())

def atomic(p, b):
    q = p.with_name(p.name + '.source001.tmp')
    q.write_bytes(b)
    os.replace(q, p)

def main():
    if RECEIPT.exists():
        x = json.loads(RECEIPT.read_text())
        inv, ev = tsv(R/'INVENTORY.tsv'), tsv(R/'CHECK_EVENTS.tsv')
        assert {r['row_id'] for r in inv}.issuperset(x['appended_row_ids'])
        assert {r['event_id'] for r in ev}.issuperset(x['appended_event_ids'])
        print('Already integrated; approved rows/events still present. No writes.')
        return

    master_paths = [R/'INVENTORY.tsv', R/'CHECK_EVENTS.tsv', D/'INVENTORY_AMENDMENTS.jsonl']
    before_bytes = {str(p.relative_to(R)): p.read_bytes() for p in master_paths}
    inv, ev = tsv(master_paths[0]), tsv(master_paths[1])
    oldraw = jsonl(S/'inherited_checks.jsonl')
    newrows = tsv(D/'SOURCE001_MASTER_ROWS_ADDITIONS_PROPOSED.tsv')
    newevents = tsv(D/'SOURCE001_MASTER_EVENT_ADDITIONS_PROPOSED.tsv')
    newraw = jsonl(D/'SOURCE001_NEW_INHERITED_RECORDS_PROPOSED.jsonl')
    prior = jsonl(D/'SOURCE001_PRIOR_EVENT_OCCURRENCE_ADDITIONS_PROPOSED.jsonl')
    decisions = tsv(D/'SOURCE001_OBLIGATION_DECISIONS.tsv')
    joined = [x for x in decisions if x['proposed_action'] == 'source-occurrence addition; existing master obligation']
    joined_ids = {x['proposal_id'] for x in joined}
    occurrences = [x for x in tsv(D/'SOURCE001_OCCURRENCE_ADDITIONS_PROPOSED.tsv') if x['proposal_id'] in joined_ids]
    recon = json.loads((D/'SOURCE001_RECONCILIATION_RECEIPT.json').read_text())

    assert len(inv) == 9008 and len(ev) == 17188 and len(oldraw) == 16799
    assert len(newrows) == 187 and len(newevents) == len(newraw) == 1125
    assert len(prior) == 4036 and len(joined) == 132
    assert sum(r['event_id'].startswith('INHERITED-') for r in ev) == 16799
    assert sum(r['event_id'].startswith('TOME-') for r in ev) == 389
    assert {k:sha(v) for k,v in before_bytes.items()} == recon['masters_before']
    old_ids = {r['row_id'] for r in inv}
    eid = {r['event_id'] for r in ev}
    assert len(old_ids) == len(inv) and len(eid) == len(ev)
    assert len({r['row_id'] for r in newrows}) == 187
    assert len({r['event_id'] for r in newevents}) == 1125
    assert not old_ids.intersection(r['row_id'] for r in newrows)
    assert not eid.intersection(r['event_id'] for r in newevents)
    oldhash = {rh(x['raw_record']): x for x in oldraw}
    newhash = {rh(x['raw_record']): x for x in newraw}
    assert len(oldhash) == 16799 and len(newhash) == 1125
    assert not set(oldhash).intersection(newhash)
    oldbyid = {x['event_id']:x for x in oldraw}
    assert {x['event_id'] for x in newraw} == {x['event_id'] for x in newevents}
    for x in oldraw + newraw + prior:
        assert x['event_id'] == 'INHERITED-' + rh(x['raw_record'])[:20]
    for x in prior:
        assert x['event_id'] in oldbyid
        assert x['raw_record'] == oldbyid[x['event_id']]['raw_record']
    for x in newrows:
        assert 'pending' in x['status'] and 'review' in x['status']
        x['printed_label'] = 'not printed'
    # Preserve the full event fields and exact actors/settings. The wrapper only
    # records that documentary incorporation, rather than mathematical review, occurred.
    for x in newraw + prior:
        x['proposed_only'] = False
        x['integration_scope'] = 'documentary incorporation of inherited evidence; no current mathematical validation'
    for x in newevents:
        assert x['provenance'] == 'inherited; original wording retained; not a new check'
        y = next(z for z in newraw if z['event_id'] == x['event_id'])['raw_record']
        for field in ('statement_id','date','who','type','outcome'):
            if field in y:
                assert x[field] == y[field]

    now = datetime.now(timezone.utc).isoformat()
    approval = {
      'captured_utc':now,
      'approving_agent':'/root',
      'approval_basis':'Explicit parent review of reconcile_source001.py and the complete SOURCE001_MASTER_MUTATION_PROPOSAL.md in the current conversation.',
      'approved_operations':{
        'append_inherited_events':1125,
        'preserve_prior_inherited_events':16799,
        'preserve_prior_current_events':389,
        'separate_prior_event_occurrence_annex':4036,
        'append_pending_candidate_inventory_rows':187,
        'printed_label':'not printed',
        'existing_obligation_join_groups_in_annex_only':132,
        'mathematical_status_promotions':0
      },
      'limits':'No semantic proof or novelty promotion; no change to existing statements/statuses; source occurrence joins are documentary and may require scope review.',
      'reviewed_proposal_sha256':sha((D/'SOURCE001_MASTER_MUTATION_PROPOSAL.md').read_bytes()),
      'reviewed_reconciliation_receipt_sha256':sha((D/'SOURCE001_RECONCILIATION_RECEIPT.json').read_bytes()),
      'master_sha256_before':{k:sha(v) for k,v in before_bytes.items()}
    }
    # Prepare the occurrence annex and one empty-set provenance amendment per
    # affected existing row. Existing field values remain literally unchanged.
    rows_to_groups = defaultdict(list)
    for x in joined:
        for rid in x['existing_master_rows'].split(';'):
            assert rid in old_ids
            rows_to_groups[rid].append(x['proposal_id'])
    additions = [
      {'row_id':r['row_id'], 'set':{k:v for k,v in r.items() if k != 'row_id'},
       'documentary_only':True, 'approval_record':str(APPROVAL.relative_to(R)),
       'source_occurrence_annex':'records/SOURCE001_OCCURRENCE_ADDITIONS_PROPOSED.tsv',
       'reason':'Approved pending source-identity candidate; no mathematical admission.'}
      for r in newrows
    ]
    additions.extend(
      {'row_id':rid, 'set':{}, 'documentary_only':True,
       'approval_record':str(APPROVAL.relative_to(R)),
       'source_occurrence_annex':'records/SOURCE_RECORDS/source001_existing_obligation_occurrences.jsonl',
       'proposal_ids':sorted(gids),
       'reason':'Add documentary source occurrences only. Existing statement, status, placement, attribution and checks are unchanged; semantic clause equivalence is not asserted.'}
      for rid,gids in sorted(rows_to_groups.items())
    )
    annex = []
    for x in joined:
        annex.append({'decision':x,
          'new_source_occurrences':[z for z in occurrences if z['proposal_id'] == x['proposal_id']],
          'documentary_admission':'approved source occurrence only; no mathematical promotion',
          'approval_record':str(APPROVAL.relative_to(R))})

    backup_files = {}
    BACKUP.mkdir(exist_ok=True)
    for rel,b in before_bytes.items():
        q = BACKUP / rel
        q.parent.mkdir(parents=True,exist_ok=True)
        with q.open('xb') as f:f.write(b)
        backup_files[rel] = str(q)
    immutable(APPROVAL, approval)
    annex_paths = {
      'records/SOURCE_RECORDS/inherited_checks_source001.jsonl':lines(newraw),
      'records/SOURCE_RECORDS/inherited_check_occurrences_source001.jsonl':lines(prior),
      'records/SOURCE_RECORDS/source001_existing_obligation_occurrences.jsonl':lines(annex)
    }
    for rel,b in annex_paths.items():
        with (R/rel).open('xb') as f:f.write(b)

    invbytes = before_bytes['INVENTORY.tsv'] + append_tsv_bytes(newrows,list(inv[0]))
    evbytes = before_bytes['CHECK_EVENTS.tsv'] + append_tsv_bytes(newevents,list(ev[0]))
    amb = before_bytes['records/INVENTORY_AMENDMENTS.jsonl']
    assert amb.endswith(b'\n')
    amendbytes = amb + lines(additions)
    for rel in before_bytes:
        assert (R/rel).read_bytes() == before_bytes[rel], 'Concurrent change: ' + rel
    atomic(R/'INVENTORY.tsv',invbytes)
    atomic(R/'CHECK_EVENTS.tsv',evbytes)
    atomic(D/'INVENTORY_AMENDMENTS.jsonl',amendbytes)

    after_inv,after_ev = tsv(R/'INVENTORY.tsv'),tsv(R/'CHECK_EVENTS.tsv')
    assert after_inv[:len(inv)] == inv
    assert after_ev[:len(ev)] == ev
    assert len(after_inv) == 9195 and len(after_ev) == 18313
    assert len({x['row_id'] for x in after_inv}) == len(after_inv)
    assert len({x['event_id'] for x in after_ev}) == len(after_ev)
    assert [r for r in after_ev if r['event_id'].startswith('TOME-')] == [r for r in ev if r['event_id'].startswith('TOME-')]
    for rel,b in before_bytes.items():
        assert (R/rel).read_bytes().startswith(b)
    receipt = {
      'completed_utc':datetime.now(timezone.utc).isoformat(),
      'approval_record':str(APPROVAL.relative_to(R)),
      'approval_sha256':sha(APPROVAL.read_bytes()),
      'script_sha256':sha(Path(__file__).read_bytes()),
      'counts':{'inventory_before':9008,'pending_candidates_appended':187,'inventory_after':9195,
        'events_before':17188,'historical_events_before':16799,'inherited_events_appended':1125,
        'historical_events_after':17924,'current_events_before_and_after':389,'events_after':18313,
        'prior_event_records_with_new_occurrences':4036,'existing_obligation_join_groups':132,
        'existing_obligation_rows_linked_without_field_changes':len(rows_to_groups),
        'existing_join_new_source_occurrences':len(occurrences),'amendment_records_appended':len(additions),
        'mathematical_promotions':0},
      'verification':{'prior_master_bytes_preserved_as_exact_prefixes':True,
        'prior_inventory_rows_values_and_order_preserved':True,'prior_event_rows_values_and_order_preserved':True,
        'all_current_events_unchanged':True,'full_raw_sha256_disjointness':True,
        'new_event_hash_prefixes_match_ids':True,'event_and_row_ids_collision_free':True,
        'prior_occurrence_raw_objects_equal_old_raw_objects':True,
        'new_printed_labels_all_not_printed':True,'existing_join_amendments_have_empty_set':True},
      'master_sha256_before':{k:sha(v) for k,v in before_bytes.items()},
      'master_sha256_after':{str(p.relative_to(R)):sha(p.read_bytes()) for p in master_paths},
      'annex_sha256':{k:sha(v) for k,v in annex_paths.items()},
      'backup_locations_outside_deliverable':backup_files,
      'appended_row_ids':[x['row_id'] for x in newrows],
      'appended_event_ids':[x['event_id'] for x in newevents],
      'limitations':'These are documentary additions. All candidate identity reviews and incoming mathematical checks remain pending. Current proof events are neither created nor reclassified.'
    }
    immutable(RECEIPT,receipt)
    print(json.dumps({'receipt':str(RECEIPT),'receipt_sha256':sha(RECEIPT.read_bytes()),'counts':receipt['counts'],'master_sha256_after':receipt['master_sha256_after']},indent=2))

if __name__ == '__main__':main()
