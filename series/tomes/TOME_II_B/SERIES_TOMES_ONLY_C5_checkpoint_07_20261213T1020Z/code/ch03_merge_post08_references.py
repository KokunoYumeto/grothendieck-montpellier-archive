"""Merge bounded, reviewed Chapter 3 primary bibliography fragments once."""
from pathlib import Path
import hashlib, json, re
from datetime import datetime, timezone

root = Path(__file__).resolve().parents[1]
target = root / 'TOME_references.bib'
receipt = root / 'records/CH03_POST08_BIB_MERGE.json'
assert not receipt.exists(), 'This dated merge has already been recorded.'
fragments = [
    'records/CH03_NILPOTENCE_FAMILY_REFERENCES_PROPOSED.bib',
    'records/CH03_KUMMER_REFERENCES_PROPOSED.bib',
    'records/research/CH03_INCIDENCE_FF_HODGE_REFERENCES_PROPOSED.bib',
    'records/research/CH03_INCIDENCE_CLASSICAL_REFERENCES_PROPOSED.bib',
]
sha = lambda b: hashlib.sha256(b).hexdigest()
before = target.read_bytes()
old_keys = set(re.findall(r'@\w+\s*\{\s*([^,]+),', before.decode()))
added, entries = [], []
for name in fragments:
    p = root / name
    b = p.read_bytes()
    keys = re.findall(r'@\w+\s*\{\s*([^,]+),', b.decode())
    assert keys and not (set(keys) & (old_keys | set(added))), (name, keys)
    added.extend(keys)
    entries.append({'path': name, 'sha256': sha(b), 'keys': keys})
    before_new = b.decode().strip()
    assert before_new.count('Verified:') == len(keys)
history = root / 'records/HISTORY_CH03_BEFORE_POST08_BIB_MERGE'
history.mkdir(exist_ok=False)
(history / target.name).write_bytes(before)
after = before.rstrip() + b'\n\n' + b'\n\n'.join((root / p).read_bytes().strip() for p in fragments) + b'\n'
target.write_bytes(after)
receipt.write_text(json.dumps({
    'saved_utc': datetime.now(timezone.utc).isoformat(),
    'before_sha256': sha(before), 'after_sha256': sha(after),
    'keys_added': added, 'fragments': entries,
    'scope': 'Bibliography merge only; individual opening and proof-review scopes remain in the cited primary receipts. No inventory status is changed.'
}, indent=2) + '\n')
print(json.dumps({'keys_added': added, 'sha256': sha(after)}))
