#!/usr/bin/env python3
"""Run the unchanged supplied checker after both documented metadata fixes."""
import hashlib
import json
import os
import pathlib
import subprocess
import sys
from datetime import datetime, timezone

ROOT = pathlib.Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
REC = ROOT / 'records/CH04_SURFACE_FINAL_MECHANICAL_CHECK_V1_20261207'
CHECKER = ROOT.parent / 'source/tools/tome_done.py'
PATHS = ['INVENTORY.tsv', 'CHECK_EVENTS.tsv', 'LITERATURE.tsv', 'LIBRARY_LINKS.tsv',
         'records/INVENTORY_AMENDMENTS.jsonl', 'records/INVENTORY_NEW_FINDINGS_CANDIDATES.tsv',
         'NEW_FINDINGS.md', 'TOME.pdf', 'TOME.aux', 'TOME_WITH_HIS_TEXT.pdf', 'TOME_WITH_HIS_TEXT.aux']


def now():
    return datetime.now(timezone.utc).isoformat()


def fp(p):
    b = p.read_bytes()
    return {'bytes': len(b), 'sha256': hashlib.sha256(b).hexdigest()}


def main():
    assert not REC.exists()
    assert fp(CHECKER)['sha256'] == 'ffd9d0f3019e903f6a271b720ded0da9fc566502d72072d5eef5ba0be3940927'
    before = {name: fp(ROOT/name) for name in PATHS}
    assert (ROOT/'REPORT.md').read_text().splitlines()[0] == 'INCOMPLETE'
    REC.mkdir()
    quote = ROOT/'QUOTE_CANDIDATES.tsv'
    if quote.exists():
        with (REC/'QUOTE_CANDIDATES_BEFORE_CHECKER.tsv').open('xb') as f:
            f.write(quote.read_bytes())
    cmd = [sys.executable, str(CHECKER), str(ROOT.parent/'source')]
    started = now()
    with (REC/'STDOUT.txt').open('xb') as out, (REC/'STDERR.txt').open('xb') as err:
        result = subprocess.run(cmd, cwd=ROOT, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONMALLOC='malloc'), stdout=out, stderr=err)
    completed = now()
    after = {name: fp(ROOT/name) for name in PATHS}
    assert before == after
    assert fp(CHECKER)['sha256'] == 'ffd9d0f3019e903f6a271b720ded0da9fc566502d72072d5eef5ba0be3940927'
    text = (REC/'STDOUT.txt').read_text()
    final = text.strip().splitlines()[-1] if text.strip() else ''
    receipt = {'actual_started_utc': started, 'actual_completed_utc': completed, 'command': cmd, 'cwd': str(ROOT), 'exit_code': result.returncode, 'last_stdout_line': final, 'unmodified_checker': fp(CHECKER), 'protected_files_before_and_after': before, 'all_protected_files_unchanged': True, 'stdout': fp(REC/'STDOUT.txt'), 'stderr': fp(REC/'STDERR.txt'), 'scope': 'Mechanical validation only. The first one-problem outcome, exact seven-row reason correction and 98-event taxonomy alignment remain separately retained. No mathematical proof, chapter admission or whole-tome completion follows.', 'chapter4_admitted': False}
    with (REC/'ACTUAL_CHECKER_RECEIPT.json').open('x') as f:
        json.dump(receipt,f,indent=2)
        f.write('\n')
    print(json.dumps(receipt,indent=2))
    assert result.returncode == 0 and final == 'complete', 'retain actual outcome and resolve remaining concrete problem'


if __name__ == '__main__':
    main()
