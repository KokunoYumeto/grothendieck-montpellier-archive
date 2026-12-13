"""Give generated passages public archive locators without altering their text.

Run only after the supplied fill_his.py. File and line provenance remains in
HIS_PASSAGES.tsv; this program changes the first generated heading line only.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import json
import re

R = Path(__file__).resolve().parents[1]

def main():
    groups = {}
    for row in csv.DictReader((R / 'HIS_PASSAGES.tsv').open(), delimiter='\t'):
        groups.setdefault(row['id'], []).append(row)
    changes = []
    for pid, rows in groups.items():
        places = []
        for row in rows:
            match = re.fullmatch(re.escape(row['cote']) + r'_scan(\d+)\.tex', row['page_file'])
            if not match:
                raise ValueError('Unrecognized archive page locator: ' + row['page_file'])
            places.append('cote~' + row['cote'] + ', p.~' + match.group(1))
        path = R / 'his' / (pid + '.tex')
        before = path.read_text()
        first, rest = before.split('\n', 1)
        if not first.startswith('\\begin{hisblock}{Grothendieck, '):
            raise ValueError('Unexpected generated passage heading: ' + str(path))
        heading = '\\begin{hisblock}{Grothendieck, Montpellier archive, ' + '; '.join(places) + '.}'
        after = heading + '\n' + rest
        assert after.split('\n', 1)[1] == before.split('\n', 1)[1]
        if after != before:
            path.write_text(after)
        changes.append({'id': pid, 'file': str(path.relative_to(R)),
                        'before_sha256': hashlib.sha256(before.encode()).hexdigest(),
                        'after_sha256': hashlib.sha256(after.encode()).hexdigest(),
                        'before_heading': first, 'after_heading': heading,
                        'passage_and_commentary_unchanged': True})
    receipt = {'at_utc': datetime.now(timezone.utc).isoformat(),
               'actor': '/root; TOME_II_B', 'kind': 'generated passage heading presentation',
               'source': 'Supplied fill_his.py output and HIS_PASSAGES.tsv locators',
               'changes': changes}
    with (R / 'records/PASSAGE_HEADER_HISTORY.jsonl').open('a') as f:
        f.write(json.dumps(receipt, ensure_ascii=False) + '\n')
    print(json.dumps({'passage_headings': len(changes), 'passage_text_changed': False}))

if __name__ == '__main__':
    main()
