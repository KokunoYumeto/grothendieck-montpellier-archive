#!/usr/bin/env python3
"""Run the unchanged supplied checker after actual pointed publication."""
import hashlib
import json
import os
from pathlib import Path
import resource
import subprocess
import sys
from datetime import datetime, timezone

ROOT = Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
REC = ROOT / 'records/CH04_POINTED_FINAL_MECHANICAL_CHECK_V1_20261207'
CHECKER = ROOT.parent / 'source/tools/tome_done.py'
CHECKER_SHA = 'ffd9d0f3019e903f6a271b720ded0da9fc566502d72072d5eef5ba0be3940927'
PATHS = ['INVENTORY.tsv', 'CHECK_EVENTS.tsv', 'LITERATURE.tsv', 'LIBRARY_LINKS.tsv',
         'records/INVENTORY_AMENDMENTS.jsonl', 'records/INVENTORY_NEW_FINDINGS_CANDIDATES.tsv',
         'NEW_FINDINGS.md', 'TOME.pdf', 'TOME.aux', 'TOME_WITH_HIS_TEXT.pdf', 'TOME_WITH_HIS_TEXT.aux']


def now():
    return datetime.now(timezone.utc).isoformat()


def fp(path):
    h = hashlib.sha256()
    n = 0
    with path.open('rb') as f:
        while chunk := f.read(1024 * 1024):
            h.update(chunk)
            n += len(chunk)
    return {'bytes': n, 'sha256': h.hexdigest()}


def main():
    assert not REC.exists()
    assert fp(CHECKER)['sha256'] == CHECKER_SHA
    publication = ROOT / 'records/CH04_POINTED_FIBRATION_MASTER_APPLICATION_V1_20261207'
    applied = json.loads((publication / 'ACTUAL_APPLICATION_RECEIPT_V1.json').read_text())
    verified = json.loads((publication / 'actual_postapplication_readback/POSTAPPLICATION_EXACT_READBACK_V1.json').read_text())
    assert applied['status'] == 'APPLIED'
    assert verified['status'] == 'PASS_EXACT_POSTAPPLICATION_READBACK'
    before = {name: fp(ROOT / name) for name in PATHS}
    for row in applied['actual_replacements']:
        assert before[row['path']] == row['after']
    assert (ROOT / 'REPORT.md').read_text().splitlines()[0] == 'INCOMPLETE'
    REC.mkdir()
    quote = ROOT / 'QUOTE_CANDIDATES.tsv'
    if quote.exists():
        with (REC / 'QUOTE_CANDIDATES_BEFORE_CHECKER.tsv').open('xb') as f:
            f.write(quote.read_bytes())
    command = [sys.executable, str(CHECKER), str(ROOT.parent / 'source')]
    started = now()
    with (REC / 'STDOUT.txt').open('xb') as out, (REC / 'STDERR.txt').open('xb') as err:
        result = subprocess.run(command, cwd=ROOT, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONMALLOC='malloc'), stdout=out, stderr=err)
    completed = now()
    after = {name: fp(ROOT / name) for name in PATHS}
    text = (REC / 'STDOUT.txt').read_text()
    last = text.strip().splitlines()[-1] if text.strip() else ''
    receipt = {
        'actual_started_utc': started, 'actual_completed_utc': completed,
        'command': command, 'cwd': str(ROOT), 'exit_code': result.returncode,
        'last_stdout_line': last, 'actual_child_max_rss_kib': resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
        'unmodified_checker_before_sha256': CHECKER_SHA, 'unmodified_checker_after': fp(CHECKER),
        'protected_files_before': before, 'protected_files_after': after,
        'all_protected_files_unchanged': before == after,
        'actual_application_receipt': fp(publication / 'ACTUAL_APPLICATION_RECEIPT_V1.json'),
        'actual_exact_postapplication_readback': fp(publication / 'actual_postapplication_readback/POSTAPPLICATION_EXACT_READBACK_V1.json'),
        'stdout': fp(REC / 'STDOUT.txt'), 'stderr': fp(REC / 'STDERR.txt'),
        'scope': 'Mechanical validation of the actually published pointed metadata and currently built PDFs only. This does not constitute a new mathematical proof, chapter admission, or whole-tome completion.',
        'chapter4_admitted': False,
    }
    with (REC / 'ACTUAL_CHECKER_RECEIPT.json').open('x') as f:
        json.dump(receipt, f, indent=2)
        f.write('\n')
    print(json.dumps({key: receipt[key] for key in ['actual_started_utc', 'actual_completed_utc', 'exit_code', 'last_stdout_line', 'actual_child_max_rss_kib', 'all_protected_files_unchanged', 'chapter4_admitted']}, indent=2))
    assert before == after
    assert receipt['unmodified_checker_after']['sha256'] == CHECKER_SHA
    assert result.returncode == 0 and last == 'complete', 'The actual outcome is retained; resolve the concrete reported problem.'


if __name__ == '__main__':
    main()
