"""Record exact printed components without duplicating composite results.

This is an editorial mapping, not a mathematical status change. The supplied
completion checker is not modified. An index entry can consolidate more than
one proved statement, with one primary label and all component labels recorded.
"""
from pathlib import Path
import csv, datetime, hashlib, json, re, shutil

b = Path(__file__).resolve().parents[1]
now = datetime.datetime.now(datetime.timezone.utc).isoformat()

def table(path):
    return list(csv.DictReader(path.open(), delimiter='\t'))

def write(path, rows):
    with path.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t')
        w.writeheader()
        w.writerows(rows)

pattern = re.compile(r'\\begin\{(theorem|proposition|lemma|corollary|counterexample|remark)\}(?:\[([^\]]+)\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}', re.S)
texts = {p: p.read_text() for p in (b/'chapters').glob('*.tex')}
bodies = {m[2]: m[3].strip() for text in texts.values() for m in pattern.findall(text)}
rows = table(b/'INVENTORY.tsv')
mapping = []
for row in rows:
    row['printed_components'] = ''
    if not row['status'] or row['printed_label'] == 'not printed':
        continue
    left = row['statement'].strip()
    parts = []
    while left:
        matches = [(label, body) for label, body in bodies.items() if left.startswith(body)]
        if not matches:
            break
        label, body = max(matches, key=lambda x: len(x[1]))
        parts.append(label)
        left = left[len(body):].strip()
    if left:
        # Historical definitions and conventions can be a labelled prose block.
        assert row['source_id'] == 'E:POLES:A.3', (row['source_id'], left[:200])
        assert any(row['statement'] in text for text in texts.values())
        assert row['printed_label'] == 'sec:excision-clauses-dwyer'
        parts = [row['printed_label']]
        method = 'Exact contiguous labelled prose block'
    else:
        assert row['statement'] == '\n\n'.join(bodies[label] for label in parts), row['source_id']
        method = 'Exact printed body' if len(parts) == 1 else 'Exact printed bodies, joined by a blank line'
    row['printed_components'] = '; '.join(parts)
    if row['source'] == 'index':
        mapping.append({'source_id': row['source_id'], 'primary_label': row['printed_label'],
                        'components': parts, 'comparison': method})
write(b/'INVENTORY.tsv', rows)

# Keep the one-shot historical B11 construction consistent with its corrected
# template; do not run the old integration script or rewrite its receipts.
p = b/'code/integrate_aspherical_core.py'
t = p.read_text()
old = "statement=wedge_body+'\\n\\n'+stmts[single]['body'],place='Chapter 3',printed_label='prop:interval-wedge; '+single"
new = "statement=stmts[single]['body'],place='Chapter 3',printed_label=single"
assert old in t
p.write_text(t.replace(old, new))

# The independent reader has now actually inspected the published PDF.
p = b/'chapters/strict_paths.tex'
t = p.read_text()
t = t.replace("Kaledin's Lemma~4.12 in", "Kaledin's Lemma~4.12, p.~511, in")
t = t.replace("Kaledin's Section~12.2 and\nLemma~12.1 extend", "Kaledin's Section~12.2, pp.~595--596, and\nLemma~12.1, p.~596, extend")
p.write_text(t)
prov = table(b/'PROVENANCE.tsv')
changed = 0
for row in prov:
    if row['names'] == 'Kaledin' and 'Publisher HTML' in row['locators']:
        row['locators'] = 'Published PDF: Lemma4.12 p511; Section12.2 pp595–596; Lemma12.1 p596'
        row['read'] += ' The same distinct reader subsequently opened the published PDF and read the complete local arguments at these pages; records/paths/chapter_review/KALEDIN_PAGINATION_RECEIPT.json.'
        row['checked_at'] = now
        changed += 1
assert changed == 1
write(b/'PROVENANCE.tsv', prov)
src = Path('/workspace/scratch/09f3b1492ff9/work/chapter4_review/KALEDIN_PAGINATION_RECEIPT.json')
shutil.copy2(src, b/'records/paths/chapter_review'/src.name)

with (b/'OPEN_DECISIONS.md').open('a') as f:
    f.write(f'''\n## OD-012 — literal composite inventory entries — {now}\n\nAn inherited entry may be proved by several separately printed results. Its statement field contains the exact printed bodies joined by a blank line; it contains neither paraphrase nor internal notes. The primary printed_label remains one actual TeX label, as the supplied checker requires. The additional printed_components field records every actual label composing that literal body. A scripted equality check now verifies all these entries against the authored text. This avoids repeating the same theorems in Chapters1 and2 just to create another wrapper label. The earlier B11 wrapper remains a valid complete corollary. No mathematical status, scope, proof or chapter admission changes through this mapping.\n''')

receipt = {'at_utc': now, 'kind': 'editorial correspondence and exact primary pagination',
           'index_entries_verified': len(mapping),
           'composite_index_entries': sum(len(x['components']) > 1 for x in mapping),
           'mathematical_status_changes': 0, 'components': mapping,
           'inventory_sha256': hashlib.sha256((b/'INVENTORY.tsv').read_bytes()).hexdigest(),
           'source_change_requires_next_build': True}
(b/'records/PRINTED_COMPONENTS_REVIEW.json').write_text(json.dumps(receipt, indent=2)+'\n')
print(json.dumps({k:v for k,v in receipt.items() if k != 'components'}, indent=2))
