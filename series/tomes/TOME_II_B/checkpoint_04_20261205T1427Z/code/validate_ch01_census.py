"""Structural receipt for the Chapter 1 census; this does not check proofs."""
from pathlib import Path
import ast
import collections
import csv
import hashlib
import json
import re

BASE = Path(__file__).resolve().parents[1]
REC = BASE / 'records'

def read(name):
    with (REC / name).open(newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

decisions = read('CH01_IDEA_AND_SUPPLEMENT_DECISIONS.tsv')
cote = read('CH01_COTE11_SCOPE_CENSUS.tsv')
known = read('CH01_KNOWN_RESULT_INVENTORY_CENSUS.tsv')
chapter = BASE / 'chapters/01_correspondences.tex'
labels = set(re.findall(r'\\label\{([^}]+)\}', chapter.read_text()))
label_pattern = r'\b(?:prop|lem|thm|cor|ex|known|eq|sec|def):[A-Za-z0-9_-]+'
missing = sorted({lab for row in decisions + known
                  for lab in re.findall(label_pattern, row['printed_labels'])
                  if lab not in labels})
ids = [r['decision_id'] for r in decisions]
known_ids = [r['proposed_source_id'] for r in known]
counts = json.loads((REC / 'CH01_CENSUS_COUNTS.json').read_text())
known_counts = json.loads((REC / 'CH01_KNOWN_CENSUS_COUNTS.json').read_text())
receipt = {
    'purpose': 'Structural source/placement consistency only; no mathematical proof or novelty certification',
    'decision_rows': len(decisions),
    'cote11_rows': len(cote),
    'known_result_decisions': len(known),
    'counts_match_manifests': len(decisions) == counts['decision_rows'] and len(cote) == counts['cote11_rows'] and len(known) == known_counts['known_result_decisions'],
    'duplicate_decision_ids': sorted(k for k, n in collections.Counter(ids).items() if n > 1),
    'duplicate_known_ids': sorted(k for k, n in collections.Counter(known_ids).items() if n > 1),
    'unresolved_selected_idea_joins': [r['decision_id'] for r in decisions if r['occurrence_type'] == 'IDEA occurrence' and not r['inventory_rows']],
    'reasons_repeated_more_than_three_times': [k for k, n in collections.Counter(r['reason'] for r in decisions).items() if n > 3],
    'missing_explicit_printed_labels': missing,
    'unclassified_cote11_rows': [r['row_id'] for r in cote if not r['scope_family'] or 'unclassified' in r['scope_family'].lower()],
    'census_chapter_snapshot_sha256': counts['snapshot_sha256'],
    'live_chapter_sha256_at_validation': sha(chapter),
    'snapshot_matches_live_at_validation': sha(chapter) == counts['snapshot_sha256'],
    'generator_syntax': {},
}
for name in ['build_ch01_supplement_census.py', 'build_ch01_known_census.py', 'admit_ch01_supplements.py']:
    ast.parse((BASE / 'code' / name).read_text())
    receipt['generator_syntax'][name] = 'parsed successfully; not a mathematical test'
(REC / 'CH01_CENSUS_VALIDATION.json').write_text(json.dumps(receipt, indent=2) + '\n')

paths = [
    'records/CH01_IDEA_AND_SUPPLEMENT_DECISIONS.tsv',
    'records/CH01_COTE11_SCOPE_CENSUS.tsv',
    'records/CH01_KNOWN_RESULT_INVENTORY_CENSUS.tsv',
    'records/CH01_IDEA_AND_SUPPLEMENT_AUDIT.md',
    'records/CH01_CENSUS_COUNTS.json',
    'records/CH01_KNOWN_CENSUS_COUNTS.json',
    'records/CH01_CENSUS_VALIDATION.json',
    'code/build_ch01_supplement_census.py',
    'code/build_ch01_known_census.py',
    'code/validate_ch01_census.py',
    'code/admit_ch01_supplements.py',
    'records/CH01_SUPPLEMENT_ADMISSION_PLAN.json',
    'records/CH01_SUPPLEMENT_ADMISSION_RECEIPT.json',
    'records/CH01_SUPPLEMENT_ADMISSION_PRIOR_ROWS.jsonl',
    'records/CH01_SUPPLEMENT_ROW_UPDATES.tsv',
    'records/CH01_SUPPLEMENT_NEW_ROWS.tsv',
    'records/CH01_SUPPLEMENT_NEW_EVENTS.tsv',
]
with (REC / 'CH01_CENSUS_PACKET_SHA256.tsv').open('w', newline='') as stream:
    writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
    writer.writerow(['file', 'bytes', 'sha256'])
    for relative in paths:
        path = BASE / relative
        writer.writerow([relative, path.stat().st_size, sha(path)])
print(json.dumps(receipt, indent=2))
