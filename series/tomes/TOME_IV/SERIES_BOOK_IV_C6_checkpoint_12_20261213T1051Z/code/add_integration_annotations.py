"""Print reviewed integration identifiers without changing mathematical text."""
from pathlib import Path
from collections import defaultdict
from datetime import datetime, timezone
import csv
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT.parent

def rows(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))

def digest(data):
    return hashlib.sha256(data).hexdigest()

def mathematical_text(text):
    return re.sub(r'^\\resultid\{.*\}\n', '', text, flags=re.M)

sources = [json.loads(line) for line in (ROOT/'records/SOURCE_RECORDS.jsonl').open()]
integrations = {r['source_uid']: r for r in sources if r['source_type'] == 'integration_row'}
inventory = {r['row_id']: r for r in rows(ROOT/'INVENTORY.tsv')}
maps = defaultdict(lambda: defaultdict(set))
links = []

def include(chapter, uid, labels, row_id, crosswalk):
    if uid not in integrations:
        return
    source = integrations[uid]
    assert source['inventory_row_id'] == row_id, (uid, row_id)
    identifier = source['source_record']['id']
    assert uid == 'integration:' + identifier
    for label in (x.strip() for x in labels.split(';')):
        if not label:
            continue
        maps[chapter][label].add(identifier)
        links.append({'chapter': chapter, 'label': label, 'integration_id': identifier,
                      'source_uid': uid, 'inventory_row_id': row_id, 'crosswalk': str(crosswalk.relative_to(WORK))})

crosswalk = ROOT/'records/flags_admission_candidates.tsv'
for row in rows(crosswalk):
    if row['coverage'] not in {'full', 'refuted and corrected'}:
        continue
    assert inventory[row['row_id']]['status'] != 'undecided'
    for occurrence in json.loads(row['source_occurrences']):
        include('01_flags.tex', occurrence['uid'], row['printed_labels'], row['row_id'], crosswalk)

crosswalk = ROOT/'records/tri_occurrence_to_printed.tsv'
for row in rows(crosswalk):
    if row['source_type'] == 'integration_row' and row['admission_scope'] == 'full literal occurrence covered':
        # A complete integration occurrence may share an eid with a broader
        # inventory statement; the occurrence review, not that eid, is the gate.
        include('02_triangulated.tex', row['source_uid'], row['printed_labels'], row['inventory_row_id'], crosswalk)

crosswalk = WORK/'work_analysis/regular_figures/CHAPTER_OCCURRENCE_TO_PRINTED.tsv'
for row in rows(crosswalk):
    if row['source_type'] == 'integration_row' and row['coverage'] == 'full':
        assert inventory[row['row_id']]['status'] != 'undecided'
        include('03_regular.tex', row['source_uid'], row['printed_labels'], row['row_id'], crosswalk)

crosswalk = WORK/'work_analysis/basis_triangles/CHAPTER_INTEGRATION_LINK_CANDIDATES.tsv'
for row in rows(crosswalk):
    include('04_basis_triangles.tex', row['source_uid'], row['printed_labels'], row['inventory_row_id'], crosswalk)

receipt_path = ROOT/'records/INTEGRATION_ANNOTATIONS_01_04.json'
assert not receipt_path.exists(), 'Immutable annotation receipt already exists.'
receipt = {'at': datetime.now(timezone.utc).isoformat(),
           'who': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root',
           'scope': 'Exact source integration id printed only for complete reviewed occurrences. Editorial annotations; mathematical text is byte-identical after deleting resultid lines.',
           'inventory_changes': 0, 'chapters': {}}
for chapter, mapping in maps.items():
    path = ROOT/'chapters'/chapter
    before = path.read_text()
    assert 'AI-integrated Stacks' not in before
    after = before
    for label, identifiers in sorted(mapping.items()):
        marker = r'\label{' + label + '}'
        assert after.count(marker) == 1, (chapter, label)
        pos = after.index('\n', after.index(marker)) + 1
        annotation = '; '.join('AI-integrated Stacks ' + r'\path{' + item + '}' for item in sorted(identifiers))
        after = after[:pos] + r'\resultid{' + annotation + '}\n' + after[pos:]
    assert mathematical_text(after) == mathematical_text(before)
    path.write_text(after)
    receipt['chapters'][chapter] = {'before_sha256': digest(before.encode()),
                                  'after_sha256': digest(after.encode()),
                                  'mathematical_text_sha256': digest(mathematical_text(after).encode()),
                                  'printed_labels': len(mapping),
                                  'integration_ids': len(set().union(*mapping.values())),
                                  'identifier_label_pairs': sum(map(len, mapping.values()))}
out = ROOT/'records/INTEGRATION_LINKS.tsv'
with out.open('w', newline='') as stream:
    writer = csv.DictWriter(stream, fieldnames=list(links[0]), delimiter='\t')
    writer.writeheader()
    writer.writerows(links)
receipt['link_file_sha256'] = digest(out.read_bytes())
receipt_path.write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(receipt, indent=2))
