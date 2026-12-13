"""Attach compiled names and numbers to existing provenance labels.

This changes presentation metadata only. It preserves all provenance contents,
check events, inventories, and immutable chapter-admission receipts.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re

root = Path(__file__).resolve().parents[1]
path = root / 'PROVENANCE.tsv'
before_bytes = path.read_bytes()
with path.open(newline='') as stream:
    reader = csv.DictReader(stream, delimiter='\t')
    fields = reader.fieldnames
    rows = list(reader)
aux = (root / 'TOME.aux').read_text()
numbers = dict(re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}', aux))
names = {}
pattern = re.compile(r'\\begin\{(theorem|lemma|proposition|corollary|definition|example|question|remark)\}(?:\[([^]]*)\])?\s*\\label\{([^}]+)\}')
for chapter in sorted((root / 'chapters').glob('*.tex')):
    for match in pattern.finditer(chapter.read_text()):
        kind, title, label = match.groups()
        if label in numbers:
            names[label] = f'{kind.title()} {numbers[label]}' + (f' ({title})' if title else '') + f' [{label}]'
changes = []
for index, row in enumerate(rows):
    label = row['statement']
    if label in names:
        row['statement'] = names[label]
        changes.append({'row': index + 2, 'before': label, 'after': row['statement']})
if changes:
    with path.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t')
        writer.writeheader()
        writer.writerows(rows)
    receipt = {'changed_at': datetime.now(timezone.utc).isoformat(),
               'who': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root',
               'before_sha256': hashlib.sha256(before_bytes).hexdigest(),
               'after_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
               'scope': 'Printed statement names and compiled numbers only; no mathematical or check-status change.',
               'changes': changes}
    receipt_path = root / 'records' / ('PROVENANCE_PRINTED_NAMES_' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ') + '.json')
    receipt_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'changed_rows': len(changes), 'receipt': str(receipt_path)}))
else:
    print(json.dumps({'changed_rows': 0}))
