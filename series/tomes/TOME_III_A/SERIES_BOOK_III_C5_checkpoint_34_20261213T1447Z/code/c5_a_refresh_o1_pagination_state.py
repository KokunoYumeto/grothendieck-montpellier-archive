"""Remove four stale pending-pagination phrases after exact PDF promotion."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json

csv.field_size_limit(10**9)
A = Path(__file__).resolve().parents[1]
R = A / 'records/C5_root/attempt15_promotion'
P = A / 'records/C5_workers/a_fresh/pdf_attempt15/navigation_reconciliation'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert sha(R / 'PROMOTION.json') == '4973b53db17508f9427e3f898c6df82c0ac8968a46e411409ceecbc7841bc836'
assert sha(A / 'INVENTORY.tsv') == sha(R / 'candidate/INVENTORY.tsv') == 'e8645a1b72a44d90698059199bbe1f5bcc9e7c6b8cbac691c38426b698c50111'
assert sha(A / 'TOME.pdf') == '650782ff28914d0502cea632849e2f724a94eaa2ef322fbcd2a0f8906ec50804'
assert sha(A / 'TOME_WITH_HIS_TEXT.pdf') == 'c9ca18323e96f53e89e5925b87f31cfbd56b07eccdb555f4c89b451d3850594d'
proposal = P / 'INVENTORY_METADATA_REFRESH_PROPOSAL.tsv'
assert sha(proposal) == 'e99741ed9eb72282125a1b98c4a79c3bf998c8c1a371018a8edde04e89b679df'
with proposal.open(newline='') as f:
    proposed = [r for r in csv.DictReader(f, delimiter='\t') if r['field'] == 'processing_state']
assert len(proposed) == 4
assert {r['row_id'] for r in proposed} == {'A-35905689cc568fea9baa', 'A-8f5a49dc08141e30c770', 'A-89218e42cecb8b2993bb', 'A-f3de2b55b572331bcc29'}
with (A / 'INVENTORY.tsv').open(newline='') as f:
    reader = csv.DictReader(f, delimiter='\t'); cols = reader.fieldnames; rows = list(reader)
by_id = {r['row_id']: r for r in rows}
changes = []
for p in proposed:
    row = by_id[p['row_id']]; old = row.copy()
    assert row['processing_state'] == p['before']
    assert p['proposed_after'] == p['before'].replace('compiled binding pending', 'compiled binding refreshed from both attempt15 editions')
    assert row['status'] == 'proved' and row['printed_label'] == 'thm:aq-odd-arithmetic-target'
    row['processing_state'] = p['proposed_after']
    assert all(row[k] == old[k] for k in cols if k != 'processing_state')
    changes.append(p)
s = io.StringIO(newline=''); w = csv.DictWriter(s, fieldnames=cols, delimiter='\t', lineterminator='\n'); w.writeheader(); w.writerows(rows)
temp = R / 'INVENTORY_PAGINATION_STATE_AFTER.tsv'; assert not temp.exists()
temp.write_text(s.getvalue()); after = sha(temp)
before = sha(A / 'INVENTORY.tsv'); assert before == 'e8645a1b72a44d90698059199bbe1f5bcc9e7c6b8cbac691c38426b698c50111'
temp.replace(A / 'INVENTORY.tsv'); assert sha(A / 'INVENTORY.tsv') == after
receipt = {'at_utc': datetime.now(timezone.utc).isoformat(), 'identity': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root', 'driver_sha256': sha(__file__), 'promotion_sha256': sha(R / 'PROMOTION.json'), 'before_sha256': before, 'before_file_retained': str((R / 'candidate/INVENTORY.tsv').relative_to(A)), 'after_sha256': after, 'changes': changes, 'only_field_changed': 'processing_state', 'rows_changed': 4, 'new_mathematical_movement': False, 'independent_procedures_added': 0, 'all_statuses_and_received_fields_unchanged': True, 'chapter_or_tome_admission': False}
out = R / 'O1_PAGINATION_STATE_REFRESH.json'; assert not out.exists(); out.write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps({'receipt': str(out), 'sha256': sha(out), 'inventory_after_sha256': after, 'at_utc': receipt['at_utc']}, indent=2))
