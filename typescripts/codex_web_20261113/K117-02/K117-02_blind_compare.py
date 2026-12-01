"""Reproduce the collation from the blind ledger, local alignments and final page files."""
import csv
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
prefix = 'K117-02'
data = json.loads((root / f'{prefix}_collation.json').read_text(encoding='utf-8'))
with (root / f'{prefix}_blind.tsv').open(encoding='utf-8', newline='') as stream:
    blind = {(r['scan'], r['place']): r['what_the_crop_shows']
             for r in csv.DictReader(stream, delimiter='\t')}

def cell(value):
    return value.replace('|', r'\|').replace('\n', ' ')

seen = set()
differences = []
for scan, section in data.items():
    final = (root / 'pages' / f'{prefix}_117_scan{scan}.tex').read_text(encoding='utf-8')
    first = final
    for left, right, original in reversed(section['undo']):
        first = first[:left] + original + first[right:]
    assert hashlib.sha256(first.encode()).hexdigest() == section['first_sha256'], scan
    for row in section['rows']:
        key = scan, row['place']
        assert key not in seen
        seen.add(key)
        for stage, source in [('first', first), ('final', final)]:
            a, b, expected = row[stage]
            assert source[a:b] == expected, (key, stage)
        # The manuscript readings use words and visual descriptions as well as TeX.
        # The alignment identifies differences of reading, including a different
        # letter case, a missing cancellation or a differently shaped arrow tip.
        if 'first_reading' in row:
            assert row['first_reading'] != blind[key], key
            differences.append([scan, key[1], row['first_reading'], blind[key], row['decision']])
assert seen == set(blind)
report = ['# Blind collation', '',
          f'{len(blind)} locations aligned in 12 scans. {len(differences)} differ in reading, punctuation, graphic form or the treatment of a mark.',
          '', 'The first reading and the crop-only reading were recorded separately. The place alignments are editorial. The script checks the first and final TeX spans and the first-page hashes. Descriptions, mathematical shorthand and equivalent TeX spellings are compared by what they represent. Decisions in this table belong to the second reading. Any later witness decision at the same place is given in the Witness check table in the doubts file.',
          '', '| Scan | Place | First reading | Blind crop reading | Settlement on the crop |',
          '|---|---|---|---|---|']
report.extend('| ' + ' | '.join(map(cell, row)) + ' |' for row in differences)
report.extend(['', '## Later witness readings at these places', '',
               '- **018, lower arrow label.** The superscript on each arrow was resolved as M. The cancelled subscript on g now has A, M and a star as candidates, in that order.',
               '- **022, slanting note.** The last word now has valeurs as a third candidate after icelles and elles.',
               '- **023, two corners.** The cancelled A and the letter c at the open vertex in the second drawing were both resolved on the enlarged ink.'])
(root / f'{prefix}_blind_compare.md').write_text('\n'.join(report) + '\n', encoding='utf-8', newline='\n')
print(f'{len(blind)} alignments, {len(differences)} differences. Both stages checked.')
