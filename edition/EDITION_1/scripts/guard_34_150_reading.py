#!/usr/bin/env python3
"""Document an exact, supplied cancellation tail without changing its source.

The three canceled starred tags in this tail are intentionally outside the
generic inkless-display rule. The existing explicit full-only-block metadata
can preserve their complete full-form serialization while removing empty
reading-form display glue. This script verifies the paired page projections
and updates only that bounded metadata entry when --apply is supplied.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re
import sys

EDITION = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EDITION))
from mark_projection import annotate
from page_projection import project_page
from archive_walker import group_end

PAGE = '34_scan150'
COMMENT = '% The entire block from Corollaire 5.3 to the foot of the page is cancelled.'


def sha(value):
    return hashlib.sha256(value.encode() if isinstance(value, str) else value).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    data_path = EDITION / 'reports/page_projections.json'
    metadata = json.loads(data_path.read_text())
    before_metadata = {k: v for k, v in metadata.items() if k != PAGE}
    entry, evidence = {}, []
    for language in ('fr', 'en'):
        source_path = EDITION.parent / 'work/pages' / language / '34' / (PAGE + '.tex')
        source = source_path.read_text()
        assert source.count(COMMENT) == 1
        tail = source.split(COMMENT, 1)[1].strip()
        opening = r'\deleted{\uline{' + ('Corollaire' if language == 'fr' else 'Corollary') + '}'
        closing = tail.splitlines()[-1]
        assert tail.startswith(opening) and closing.startswith(r'\deleted{')
        assert source.count(closing) == 1
        assert tail.count(r'\tag*{') == 3
        # Prove that all non-layout tokens in the bounded tail are already
        # canceled. Remove only complete supplied cancellation arguments;
        # the exact residual must be whitespace, display delimiters and the
        # three now-empty starred-tag containers.
        residual = tail
        cancellation_count = 0
        while match := re.search(r'\\deleted\s*\{', residual):
            end = group_end(residual, match.end() - 1)
            assert end >= 0
            residual = residual[:match.start()] + residual[end + 1:]
            cancellation_count += 1
        residual = re.sub(r'\\tag\*\{\}', '', residual)
        residual = residual.replace(r'\[', '').replace(r'\]', '')
        assert not residual.strip(), repr(residual)
        entry[language] = {
            'method': 'identity',
            'presentation_only': True,
            'source_sha256': sha(source),
            'full_only_blocks': [{
                'source_comment': COMMENT,
                'opening': opening,
                'closing': closing,
                'identity_token': r'\tag*{',
                'expected_identity_token_count': 3,
                'payload_sha256': sha(tail),
                'decision': 'The supplied comment explicitly cancels this complete tail. Preserve every original word, formula, tag and cancellation in full; suppress only the resulting empty display glue in reading.'
            }],
            'reason': 'Presentation only: three entirely canceled starred tags prevent the conservative generic empty-display guard from removing their reading-form glue. No source mutation or edition-scope omission.'
        }
        patched = {**before_metadata, PAGE: {language: entry[language]}}
        before = project_page(PAGE, language, source, before_metadata)
        after = project_page(PAGE, language, source, patched)
        old_full, old_full_ids = annotate(before, PAGE, 'full')
        new_full, new_full_ids = annotate(after, PAGE, 'full')
        old_reading, old_reading_ids = annotate(before, PAGE, 'reading')
        new_reading, new_reading_ids = annotate(after, PAGE, 'reading')
        assert old_full == new_full
        assert old_full_ids == new_full_ids
        identity = lambda rows: [x['id'] for x in rows]
        visible = lambda rows: [x['id'] for x in rows if x['visible']]
        assert identity(old_reading_ids) == identity(new_reading_ids)
        assert visible(old_reading_ids) == visible(new_reading_ids)
        evidence.append({
            'language': language,
            'source': str(source_path.relative_to(EDITION.parent)),
            'source_sha256': sha(source),
            'source_comment_line': source[:source.index(COMMENT)].count('\n') + 1,
            'tail_sha256': sha(tail),
            'top_level_cancellation_groups': cancellation_count,
            'empty_starred_tags': 3,
            'all_nonlayout_tail_tokens_already_canceled': True,
            'full_page_byte_identical': True,
            'full_inventory_identical': True,
            'all_reading_child_ids_identical': True,
            'visible_reading_ids_identical': True,
            'full_page_sha256': sha(old_full),
            'old_reading_sha256': sha(old_reading),
            'new_reading_sha256': sha(new_reading),
            'visible_reading_ids': visible(new_reading_ids)
        })
    if PAGE in metadata:
        assert metadata[PAGE] == entry, 'Existing entry differs; do not overwrite it.'
    if args.apply:
        metadata[PAGE] = entry
        data_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + '\n')
    report = {
        'applied': args.apply,
        'page': PAGE,
        'scope': 'Generated presentation only; paired sources and source-overlay files remain byte-for-byte unchanged. Full payload is preserved; only reading-form empty display glue is suppressed.',
        'source_changes': 0,
        'new_scope_exclusions': 0,
        'new_mathematical_checks': 0,
        'evidence': evidence,
        'whole_full_master_identity': 'pending builder comparison',
        'new_reading_book_visual_review': 'pending final rendering'
    }
    (EDITION / 'reports/CANCELED_DISPLAY_34_150.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'applied': args.apply, 'page': PAGE, 'languages': len(evidence), 'full_page_byte_identity': True, 'child_id_identity': True}))


if __name__ == '__main__':
    main()
