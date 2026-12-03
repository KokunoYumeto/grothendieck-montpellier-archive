#!/usr/bin/env python3
"""Record the conservative canceled-only layout guard on current page sources."""
from pathlib import Path
import argparse
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from reading_layout import guard_empty_blocks
from mark_projection import annotate

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--pages', type=Path, required=True)
parser.add_argument('--output', type=Path, required=True)
args = parser.parse_args()
fixtures = [
    (r'\[\deleted{x}\]', 1),
    (r'\[\begin{aligned}{}&\deleted{x}\\{}&\deleted{y}\end{aligned}\]', 1),
    (r'\diagram{\begin{tikzcd}x\\[-2pt]y\end{tikzcd}}\[\deleted{x}\]', 1),
    (r'\[\left(\deleted{x}\right)\]', 0),
    (r'\[\deleted{x}\tag{1}\]', 0),
    (r'\[\deleted{x}+y\]', 0),
    (r'\diagram{\deleted{\begin{tikzpicture}\draw(0,0)--(1,1);\end{tikzpicture}}}', 1),
    (r'\diagram{\begin{tikzpicture}\draw(0,0)--(1,1);\end{tikzpicture}}', 0),
]
fixture_results = [{'source': source, 'expected': expected,
                    'actual': guard_empty_blocks(source).count(r'\ArchiveFullBlock{')}
                   for source, expected in fixtures]
assert all(row['actual'] == row['expected'] for row in fixture_results)
files = []
for path in sorted(args.pages.rglob('*.tex')):
    data = path.read_bytes()
    source = data.decode('utf-8')
    raw = guard_empty_blocks(source).count(r'\ArchiveFullBlock{')
    full, _ = annotate(source, path.stem, 'full')
    reading, _ = annotate(source, path.stem, 'reading')
    existing = source.count(r'\ArchiveFullBlock{')
    counts = {'source_guarded_blocks': raw,
              'existing_full_only_source_wrappers': existing,
              'generated_source_guards': raw - existing,
              'projected_full_blocks': full.count(r'\ArchiveFullBlock{'),
              'projected_reading_blocks': reading.count(r'\ArchiveFullBlock{')}
    if any(counts.values()):
        files.append({'file': 'pages/' + path.relative_to(args.pages).as_posix(),
                      'source_sha256': hashlib.sha256(data).hexdigest(), **counts})
result = {
    'rule': 'Preserve each complete original block in ArchiveFullBlock; omit reading display glue only after conservative cancellation-only ink erasure. TeX control sequences distinguish display openers from row breaks with optional spacing. Unknown surviving commands, visible delimiters, rules and tags prevent suppression.',
    'fixture_cases': len(fixtures), 'fixture_pass': True, 'fixtures': fixture_results,
    'affected_files': len(files),
    'blocks': sum(row['source_guarded_blocks'] for row in files),
    'existing_full_only_source_wrappers': sum(row['existing_full_only_source_wrappers'] for row in files),
    'generated_source_guards': sum(row['generated_source_guards'] for row in files),
    'files_with_generated_source_guards': sum(row['generated_source_guards'] > 0 for row in files),
    'projected_full_blocks': sum(row['projected_full_blocks'] for row in files),
    'projected_reading_blocks': sum(row['projected_reading_blocks'] for row in files),
    'scope': 'All current FR/EN working page files before book disposition selection; projection counts use the same annotate() entry point as build_edition.py.',
    'implementation_sha256': hashlib.sha256((ROOT / 'reading_layout.py').read_bytes()).hexdigest(),
    'files': files,
}
args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({key: result[key] for key in ('affected_files', 'blocks', 'projected_full_blocks', 'projected_reading_blocks', 'fixture_cases', 'fixture_pass')}))
