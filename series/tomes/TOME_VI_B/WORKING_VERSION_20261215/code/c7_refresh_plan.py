#!/usr/bin/env python3
"""Refresh plan counts from the inventory, retaining explicit subject allocations.

Optional arguments ROW_ID=CHAPTER move newly printed rows to their actual
chapter. No mathematical status is changed by this presentation update.
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    with (ROOT / 'INVENTORY.tsv').open() as stream:
        rows = {r['row_id']: r for r in csv.DictReader(stream, delimiter='\t')}
    path = ROOT / 'TOME_PLAN.md'
    text = path.read_text()
    pattern = re.compile(r'^### (\d+)\. (.+)\n\nSource: `([^`]+)`; label: `([^`]+)`\.\n\nInventory rows: (.*?)\.\s*$', re.M)
    sections = list(pattern.finditer(text))
    assert len(sections) == 67, len(sections)
    allocations = {int(m[1]): m[5].split(', ') for m in sections}
    ids = [rid for group in allocations.values() for rid in group]
    assert len(ids) == len(set(ids)) == len(rows)
    assert set(ids) == set(rows)
    for arg in sys.argv[1:]:
        rid, number = arg.split('=')
        number = int(number)
        assert rid in rows and number in allocations
        for group in allocations.values():
            if rid in group:
                group.remove(rid)
        allocations[number].append(rid)
    counts = {}
    for number, group in allocations.items():
        group.sort(key=lambda rid: list(rows).index(rid))
        counts[number] = (
            sum(not rows[rid]['status'] for rid in group),
            sum(rows[rid]['status'].lower().startswith('open') for rid in group),
        )
    for m in reversed(sections):
        replacement = m[0].replace(m[5], ', '.join(allocations[int(m[1])]))
        text = text[:m.start()] + replacement + text[m.end():]
    def table(match):
        fields = match[0].split('|')
        pending, opened = counts[int(fields[1])]
        fields[-3] = ' ' + str(pending) + ' '
        fields[-2] = ' ' + str(opened) + ' '
        return '|'.join(fields)
    text = re.sub(r'^\| \d+ \|[^\n]+$', table, text, flags=re.M)
    path.write_text(text)
    path = ROOT / 'TOME_PLAN.tex'
    text = path.read_text()
    for m in sections:
        number, label = int(m[1]), m[4]
        p = re.compile(r'(\\paragraph\{Chapter~\\ref\{' + re.escape(label) + r'\}[^\n]+\n)([^\n]+)')
        found = p.search(text)
        assert found, label
        body = re.sub(r' In progress: .*$', '', found[2])
        pending, opened = counts[number]
        clauses = []
        if pending:
            clauses.append(f'{pending} inventory rows await assessment' if pending != 1 else '1 inventory row awaits assessment')
        if opened:
            clauses.append(f'{opened} rows are explicitly open or partial' if opened != 1 else '1 row is explicitly open or partial')
        if clauses:
            body += ' In progress: ' + '; '.join(clauses) + '.'
        text = text[:found.start(2)] + body + text[found.end(2):]
    path.write_text(text)
    print({'allocated_rows': len(rows), 'pending': sum(c[0] for c in counts.values()),
           'open_or_partial': sum(c[1] for c in counts.values()), 'chapters': len(counts)})


if __name__ == '__main__':
    main()
