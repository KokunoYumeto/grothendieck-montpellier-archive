#!/usr/bin/env python3
"""Supplement four main-theorem credits after an already accepted reproof."""
from pathlib import Path
import csv, datetime, hashlib, json

R = Path(__file__).resolve().parents[1]
D = R / 'records'
receipt = json.loads((D / 'independent/HENSELIAN_B_CLEAN_ROOT_COMPARISON_RECEIPT.json').read_text())
ids = set(receipt['exact_rows'])
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        r = csv.DictReader(f, delimiter='\t')
        return r.fieldnames, list(r)
def write(p, fields, rows):
    with p.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t')
        w.writeheader(); w.writerows(rows)

out = D / 'APPROVED_HENSELIAN_B_CLEAN_HUMAN_SUPPLEMENT.json'
assert not out.exists()
fa, adj = read(D / 'ADJUDICATIONS.tsv')
fi, inv = read(R / 'INVENTORY.tsv')
ii = {r['row_id']: r for r in inv}
credit = (' Additional independent construction: Joseph Lipman, surface resolution as Theorem 54.14.5 (Stacks 0BGP); '
          'The Stacks Project Authors, embedded resolution 0BIC/0BI4, Stein factorization 03GX, '
          'normality and excellence 031T/025L/07QS, henselian criterion 04GG, strictly local sections 03QO, '
          'torsors 03AJ/0A6G, finite covers 0BQ8, principal-ideal theorem 00KV. '
          'Exact roles and read limits in HENSELIAN_B_CLEAN_HUMAN_SOURCE_ADDENDUM.md. '
          'New assembly: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/henselian_b_clean_reproof; '
          'post-freeze root check separately recorded.')
changes = []
for a in adj:
    if a['row_id'] not in ids:
        continue
    changes.append({'row_id': a['row_id'], 'previous_credit': a['credited_to'],
                    'previous_human_source_placement': a['human_source_placement']})
    a['credited_to'] += credit
    ii[a['row_id']]['credited_to'] = a['credited_to']
    a['human_source_placement'] += (' Supplementary human components for the clean alternative proof: '
        'APPROVED_HENSELIAN_B_CLEAN_HUMAN_SUPPLEMENT.json and HENSELIAN_B_CLEAN_HUMAN_SOURCE_ADDENDUM.md; '
        'whole-entry tier and earlier placements unchanged.')
assert len(changes) == 4
obj = {'recorded_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
       'who': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
       'kind': 'additional human-source components for an accepted independent main-statement proof',
       'exact_rows': sorted(ids), 'metadata_changes': changes,
       'supplement_sha256': sha(D / 'HENSELIAN_B_CLEAN_HUMAN_SOURCE_ADDENDUM.md'),
       'accepted_reproof_receipt': 'records/independent/HENSELIAN_B_CLEAN_ROOT_COMPARISON_RECEIPT.json',
       'accepted_reproof_receipt_sha256': sha(D / 'independent/HENSELIAN_B_CLEAN_ROOT_COMPARISON_RECEIPT.json'),
       'human_readings': receipt['human_readings'],
       'whole_entry_tiers_unchanged': True, 'historical_checks_unchanged': True,
       'proof_hashes_and_verdicts_unchanged': True, 'printed_admission': False,
       'strict_progress_review_movement': False}
out.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')
write(D / 'ADJUDICATIONS.tsv', fa, adj)
write(R / 'INVENTORY.tsv', fi, inv)
print(json.dumps({'supplemented_rows': len(changes), 'receipt_sha256': sha(out)}))
