"""Refresh exact compiled coordinates; this records no mathematical check."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re

ROOT = Path(__file__).resolve().parents[1]
BUILD = json.loads((ROOT / 'records/build/BUILD_RESULT.json').read_text())
STAMP = datetime.now(timezone.utc).isoformat()
LABEL_RE = re.compile(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{([^}]+)\}')
AUX = {name: {m.group(1): (m.group(2), m.group(3))
              for m in LABEL_RE.finditer((ROOT / (name + '.aux')).read_text())}
       for name in ('TOME', 'TOME_WITH_HIS_TEXT')}
for name, data in BUILD['editions'].items():
    assert hashlib.sha256((ROOT / (name + '.pdf')).read_bytes()).hexdigest() == data['sha256']

def coords(labels):
    result = []
    for label in dict.fromkeys(labels):
        if label in AUX['TOME'] and label in AUX['TOME_WITH_HIS_TEXT']:
            number, page = AUX['TOME'][label]
            result.append(f'{label} [{number}]: TOME p.{page} / HIS p.{AUX["TOME_WITH_HIS_TEXT"][label][1]}')
    return result

def note(labels):
    return (f'Current completed {BUILD["completed_utc"]} AUX binding at {STAMP}: '
            + '; '.join(coords(labels)) + '. '
            + 'TOME SHA256 ' + BUILD['editions']['TOME']['sha256']
            + '; HIS SHA256 ' + BUILD['editions']['TOME_WITH_HIS_TEXT']['sha256']
            + '. AUX-derived metadata only; no new reading or mathematical check.')

def update(filename, edit):
    path = ROOT / filename
    with path.open(newline='') as f:
        reader = csv.DictReader(f, delimiter='\t')
        fields = reader.fieldnames
        rows = list(reader)
    changed = 0
    for row in rows:
        changed += bool(edit(row))
    with path.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        writer.writeheader(); writer.writerows(rows)
    return changed

def access(row):
    label = row['statement_id']
    assert label in AUX['TOME'] and label in AUX['TOME_WITH_HIS_TEXT'], label
    labels = [label] + [x for x in ('proof:' + label, label + ':proof') if x in AUX['TOME']]
    row['page'] = note(labels)
    return True

def link(row):
    label = row['label']
    assert label in AUX['TOME'] and label in AUX['TOME_WITH_HIS_TEXT'], label
    row['theorem_number'] = AUX['TOME'][label][0]
    # This required field contains the public printed page only.  The
    # corresponding full two-edition coordinates and build hashes remain
    # in PROVENANCE_ACCESS.tsv; a prose value fails the supplied checker.
    row['page'] = AUX['TOME'][label][1]
    return True

def finding(row):
    identifier = 'source-finding:' + str(int(row['finding_id'].split('-')[-1]))
    assert identifier in AUX['TOME'] and identifier in AUX['TOME_WITH_HIS_TEXT'], identifier
    existing = [x.strip() for x in row['printed_anchor'].split(';') if x.strip() in AUX['TOME']]
    row['printed_location_basis'] = note([identifier] + existing)
    row['registration_status'] = 'registered; printed; current matching AUX bound'
    source = ROOT / row['printed_source_path']
    if source.is_file():
        row['printed_source_sha256'] = hashlib.sha256(source.read_bytes()).hexdigest()
    return True

counts = {name: update(name, fn) for name, fn in (
    ('PROVENANCE_ACCESS.tsv', access), ('LIBRARY_LINKS.tsv', link), ('SOURCE_FINDINGS.tsv', finding))}
print(json.dumps({'at': STAMP, 'build_completed': BUILD['completed_utc'], 'updated': counts}, indent=2))
