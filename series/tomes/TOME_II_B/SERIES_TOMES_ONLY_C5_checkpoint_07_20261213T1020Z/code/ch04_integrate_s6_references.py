"""Integrate reviewed S6 references and repair a literature-register omission.

Existing literature bytes remain a prefix. A copied verification note records
the earlier audit; it is not represented as a new primary-source inspection.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, re

R = Path(__file__).resolve().parents[1]
receipt = R / 'records/CH04_S6_REFERENCE_INTEGRATION.json'
assert not receipt.exists(), 'This integration is single-use.'

def sha(b):
    return hashlib.sha256(b).hexdigest()

def balanced(text, start, opening='{', closing='}'):
    assert text[start] == opening
    depth, i = 1, start + 1
    while depth:
        if text[i] == '\\':
            i += 2
            continue
        if text[i] == opening:
            depth += 1
        elif text[i] == closing:
            depth -= 1
        i += 1
    return i

def entries(text):
    result = {}
    for match in re.finditer(r'^@\w+\{([^,]+),', text, re.M):
        end = balanced(text, text.index('{', match.start()))
        raw = text[match.start():end]
        fields = {}
        pos = match.end() - match.start()
        while True:
            field = re.search(r'(\w+)\s*=\s*', raw[pos:])
            if not field:
                break
            begin = pos + field.end()
            if raw[begin] == '{':
                finish = balanced(raw, begin)
                value = raw[begin + 1:finish - 1]
            elif raw[begin] == '"':
                finish = raw.find('"', begin + 1) + 1
                value = raw[begin + 1:finish - 1]
            else:
                finish = raw.find(',', begin)
                if finish < 0:
                    finish = len(raw) - 1
                value = raw[begin:finish].strip()
            fields[field.group(1).lower()] = re.sub(r'\s+', ' ', value).strip()
            pos = finish
        assert match[1] not in result, match[1]
        result[match[1]] = (raw, fields)
    return result

bib = R / 'TOME_references.bib'
before_bib = bib.read_bytes()
text = before_bib.decode()
old_entries = entries(text)
fragment = R / 'records/CH04_S6_VERIFIED_REFERENCES.bib'
new_entries = entries(fragment.read_text())
assert not (old_entries.keys() & new_entries.keys())
for key, (raw, fields) in new_entries.items():
    assert fields['note'].startswith('verified:'), key
text += '\n' + fragment.read_text().strip() + '\n'
bib.write_text(text)
all_entries = entries(text)

# Only TeX that belongs to the production source is scanned. Archive copies
# and derivation notes do not count as uses in the book.
paths = sorted((R / 'chapters').glob('*.tex'))
paths += [p for p in (R / 'TOME.tex', R / 'TOME_WITH_HIS_TEXT.tex', R / 'HIS_FRONT.tex') if p.exists()]
uses = {}
for path in paths:
    content = path.read_text()
    for match in re.finditer(r'\\cite\w*\*?(?:\s*\[[^\]]*\])*\s*\{([^}]+)\}', content):
        for key in match[1].split(','):
            key = key.strip()
            uses.setdefault(key, set()).add(str(path.relative_to(R)))
missing_bibliography = sorted(set(uses) - all_entries.keys())
assert not missing_bibliography, missing_bibliography

lit = R / 'LITERATURE.tsv'
old_bytes = lit.read_bytes()
reader = csv.DictReader(io.StringIO(old_bytes.decode()), delimiter='\t')
columns, old_rows = reader.fieldnames, list(reader)
old_ids = {row['identifier'] for row in old_rows}
assert len(old_ids) == len(old_rows)
added, unresolved = [], []
for key, (raw, fields) in all_entries.items():
    note = fields.get('note', '')
    # This is deliberately not an automatic promotion to verified status.
    verified = bool(re.search(r'(?<!un)\bverified\b', note, re.I)) and not bool(re.search(r'\bunverified\b', note, re.I))
    if key in uses and not verified:
        unresolved.append({'key': key, 'uses': sorted(uses[key]), 'existing_note': note})
    if key in old_ids:
        continue
    added.append({
        'identifier': key,
        'authors': fields.get('author', fields.get('editor', '')),
        'title': fields.get('title', ''),
        'date': fields.get('year', ''),
        'where_used': '; '.join(sorted(uses.get(key, []))) or 'Registered bibliography entry; no citation detected in the production source',
        'how_used': note or 'No scope note present in the existing bibliography; needs an explicit audit before use.',
        'url': fields.get('url', '') or ('https://doi.org/' + fields['doi'] if 'doi' in fields else ''),
        'verification': ('Previously recorded verification; ' if verified else 'UNVERIFIED OR NOT EXPLICITLY MARKED; ') +
            'mechanically registered on 6 December 2026 from the existing bibliography note. This census adds no primary-source reading. ' + note,
    })
buffer = io.StringIO(newline='')
writer = csv.DictWriter(buffer, fieldnames=columns, delimiter='\t', lineterminator='\r\n')
writer.writerows(added)
with lit.open('ab') as stream:
    stream.write(buffer.getvalue().encode())
assert lit.read_bytes().startswith(old_bytes)
data = {
    'utc': datetime.now(timezone.utc).isoformat(),
    'new_verified_s6_keys': list(new_entries),
    'fragment_sha256': sha(fragment.read_bytes()),
    'bibliography_before_sha256': sha(before_bib),
    'bibliography_after_sha256': sha(bib.read_bytes()),
    'literature_previous_rows': len(old_rows),
    'literature_added_rows': len(added),
    'literature_previous_byte_prefix_sha256': sha(old_bytes),
    'literature_previous_byte_prefix_preserved': True,
    'literature_total_rows': len(old_rows) + len(added),
    'new_census_keys': [row['identifier'] for row in added],
    'cited_keys_without_explicit_verified_note': unresolved,
    'scope': 'Bookkeeping repair: earlier bibliography additions omitted the separate literature register. Existing source-audit claims are preserved without being expanded. The seven S6 entries were separately opened and matched by the root before integration.',
}
receipt.write_text(json.dumps(data, indent=2) + '\n')
print(json.dumps({k:v for k,v in data.items() if k != 'new_census_keys'}, indent=2))
