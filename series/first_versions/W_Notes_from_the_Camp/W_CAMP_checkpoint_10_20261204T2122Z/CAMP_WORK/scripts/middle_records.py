"""Append manually authored editorial records; never infer semantic content."""
import csv
from pathlib import Path
BASE = Path(__file__).resolve().parents[1]
SCHEMAS = {
    'LITERATURE': ['work', 'statement_used', 'section', 'where_read'],
    'RESULTS': ['id', 'statement', 'status', 'paper', 'identifier', 'theorem', 'section', 'key_step'],
    'CHECK_EVENTS': ['statement_id', 'date', 'who', 'type', 'outcome'],
    'SOURCES': ['section', 'cotes_scans', 'works'],
    'HIS_PASSAGES': ['id', 'cote', 'page_file', 'first_line', 'last_line', 'why'],
    'COMPLETED': ['section', 'file', 'ideas', 'date', 'status'],
}
def add(kind, *rows):
    p = BASE / 'records' / (kind + '_MIDDLE.tsv')
    p.parent.mkdir(exist_ok=True)
    fresh = not p.exists()
    with p.open('a', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        if fresh: w.writerow(SCHEMAS[kind])
        for row in rows:
            assert len(row) == len(SCHEMAS[kind]), (kind, row)
            assert all(str(x).strip() for x in row), (kind, row)
            w.writerow(row)
def check(identifier, kind, outcome):
    add('CHECK_EVENTS', [identifier, '2026-12-04', 'GPT-6 Astra Pro; middle reader/writer; inherited effort', kind, outcome])
def done(label, filename, ideas, cotes, works):
    add('SOURCES', [label, cotes, works])
    add('COMPLETED', [label, filename, ideas, '2026-12-04', 'Complete draft; awaiting independent Part E audit'])
