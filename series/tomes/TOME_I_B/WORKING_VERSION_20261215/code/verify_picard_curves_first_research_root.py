#!/usr/bin/env python3
"""Verify sealed Picard research, actual draft diff, and provenance material."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import subprocess

B = Path(__file__).resolve().parents[1]
ROOT = B.parents[1]
R = B / 'records'
P = R / 'independent/PICARD_REDUCED_CLOSEDNESS_REVIEW'
checked = []

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def verify(p, size, expected):
    assert p.is_file(), p
    assert p.stat().st_size == size and digest(p) == expected, p
    checked.append({'path': str(p.relative_to(ROOT)), 'bytes': size, 'sha256': expected})

for phase in ('POST_RESEARCH', 'HUMAN_PLACEMENT'):
    manifest = json.loads((P/phase/'FREEZE_MANIFEST.json').read_text())
    for item in manifest['files']:
        p = ROOT / item['path']
        verify(p, item['bytes'], item['sha256'])
        if p.name.endswith('.seal.json'):
            seal = json.loads(p.read_text())
            named = Path(seal['file'])
            resolved = named if named.is_absolute() else (ROOT/named if named.parts[0] == 'SERIES_BOOK_I' else p.parent/named)
            verify(resolved, seal['bytes'], seal['sha256'])
for item in json.loads((P/'POST_RESEARCH/CHECKS.json').read_text())['frozen_independent_files']:
    verify(ROOT/item['file'], item['expected_bytes'], item['sha256'])
post_sha = json.loads((P/'POST_RESEARCH/FREEZE_MANIFEST.json').read_text())['POST_sha256']
verify(P/'POST.md', (P/'POST.md').stat().st_size, post_sha)

# Preserve the actual pre-research draft as a root verification input, without
# modifying either the source draft or any author seal. This is our own AI work,
# not a copy of a human source. It must survive the checkpoint with the diff.
draft = ROOT/'work/picard_reduced_closedness_review/RESEARCH_DRAFT_0138.md'
saved_draft = R/'PICARD_CURVES_ROOT_REVIEW_02/RESEARCH_DRAFT_0138.md'
saved_draft.parent.mkdir(exist_ok=True)
if draft.exists():
    if not saved_draft.exists():
        with saved_draft.open('xb') as f:
            f.write(draft.read_bytes())
        saved_draft.chmod(0o444)
    assert saved_draft.read_bytes() == draft.read_bytes()
old = saved_draft.read_text().splitlines(keepends=True)
new = (P/'POST_RESEARCH/RESEARCH.md').read_text().splitlines(keepends=True)
patch = (P/'POST_RESEARCH/DRAFT_RESEARCH.diff').read_text()
lines = patch.splitlines(keepends=True)
generated = subprocess.run(['diff', '-u', '--label', lines[0][4:].rstrip('\n'),
    '--label', lines[1][4:].rstrip('\n'), str(saved_draft), str(P/'POST_RESEARCH/RESEARCH.md')],
    capture_output=True, text=True, check=False)
assert generated.returncode == 1 and not generated.stderr
assert generated.stdout == patch
cursor = 0
out = []
hunks = added = removed = 0
i = 2
while i < len(lines):
    m = re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@\n', lines[i])
    assert m, lines[i]
    start = int(m[1])-1
    assert start >= cursor
    out.extend(old[cursor:start]); cursor=start; i+=1; hunks+=1
    while i < len(lines) and not lines[i].startswith('@@ '):
        line = lines[i]; i+=1
        if line.startswith(' '):
            assert old[cursor] == line[1:]
            out.append(old[cursor]); cursor+=1
        elif line.startswith('-'):
            assert old[cursor] == line[1:]
            cursor+=1; removed+=1
        elif line.startswith('+'):
            out.append(line[1:]); added+=1
        else:
            raise AssertionError(line)
out.extend(old[cursor:])
assert out == new
report = {
    'verified_at_utc': datetime.now(timezone.utc).isoformat(),
    'credit': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root',
    'reasoning_effort': 'not exposed; not inferred',
    'status': 'PASS',
    'material_bindings_verified': checked,
    'post_research_manifest_sha256': digest(P/'POST_RESEARCH/FREEZE_MANIFEST.json'),
    'human_placement_manifest_sha256': digest(P/'HUMAN_PLACEMENT/FREEZE_MANIFEST.json'),
    'actual_draft': {'path': str(saved_draft.relative_to(B)), 'bytes': saved_draft.stat().st_size, 'sha256': digest(saved_draft)},
    'diff_regenerated_exactly': True, 'diff_applied_exactly': True,
    'diff_hunks': hunks, 'diff_added_lines': added, 'diff_removed_lines': removed,
    'root_reading': 'Complete POST_RESEARCH/RESEARCH.md, APPROACH_LOG, EXPOSURE_LOG, actual diff and checks read; complete HUMAN_PLACEMENT/REPORT.md and EXPOSURE_LOG read. The complete URL indices are integrity-verified, not asserted fully read.',
    'mathematical_scope': 'Preparation for comparison with a statement-only second reconstruction; this integrity check is not a proof of the curve theorem.',
    'verifier_correction': 'First local invocation failed before any output or draft copy because author phases use different relative bases in seal.file. Second invocation reached exact diff regeneration: Python difflib chose a different valid blank-line hunk alignment from GNU diff. Explicit path resolution and exact GNU diff regeneration now used; a separate patch application checks every changed and context line. No mathematical or sealed author file changed.',
    'central_admission': False, 'strict_movement_added': 0,
    'source_copies': 'Human PDF and raw retrieval copies remain in scratch work only; exact primary reading is recorded separately.'
}
target = R/'PICARD_CURVES_FIRST_RESEARCH_ROOT_VERIFICATION_02.json'
with target.open('x') as f:
    json.dump(report, f, ensure_ascii=False, indent=2); f.write('\n')
target.chmod(0o444)
print(json.dumps({'status': 'PASS', 'path': str(target), 'sha256': digest(target),
                  'bindings': len(checked), 'hunks': hunks, 'added': added, 'removed': removed}))
