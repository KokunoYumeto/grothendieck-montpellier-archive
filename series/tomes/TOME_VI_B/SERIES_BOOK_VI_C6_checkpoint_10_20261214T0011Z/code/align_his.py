#!/usr/bin/env python3
"""Apply explicit checked French/English passage mappings after the supplied extractor.

The original fill_his.py remains unchanged. Its line-for-line alignment
assumption is false for the selected supplied pages. This script changes only
the generated English blocks, taking the exact mapped source lines unchanged.
"""
import argparse
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import re

p = argparse.ArgumentParser()
p.add_argument('--package', type=Path, required=True)
args = p.parse_args()
root = Path(__file__).resolve().parents[1]
rows = list(csv.DictReader((root/'HIS_ALIGNMENTS.tsv').open(), delimiter='\t'))
receipts = []
for row in rows:
    source = args.package/'his_english'/row['cote']/row['page_file']
    lines = source.read_text().splitlines()
    first, last = int(row['english_first_line']), int(row['english_last_line'])
    assert 1 <= first <= last <= len(lines)
    selected = '\n'.join(x for x in lines[first-1:last]
                         if not x.lstrip().startswith(('%', r'\scanpage')))
    assert selected.strip(), row['id']
    target = root/'his'/(row['id']+'.tex')
    text = target.read_text()
    pattern = r'\\begin\{hisenglish\}.*?\\end\{hisenglish\}'
    updated, count = re.subn(pattern,
        lambda _: '\\begin{hisenglish}\n'+selected+'\n\\end{hisenglish}',
        text, flags=re.S)
    assert count == 1, (row['id'], count)
    target.write_text(updated)
    receipts.append(dict(row, source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                         output_sha256=hashlib.sha256(target.read_bytes()).hexdigest()))
(root/'records/HIS_ALIGNMENT_RECEIPT.json').write_text(json.dumps({
    'created_at_utc':datetime.now(timezone.utc).isoformat(),
    'method':'Exact separate line ranges; no rewriting of source passages',
    'passages':receipts}, indent=2)+'\n')
print(len(receipts), 'English passage mappings applied')
