#!/usr/bin/env python3
"""Verify/promote the bounded French full-form locator spacing on 43/95."""
from pathlib import Path
import argparse, csv, hashlib, io, json, os, re

EDITION = Path(__file__).resolve().parents[1]
WORK = EDITION.parent / 'work/layout43_95'
REL = Path('fr/43/43_scan095.tex')
ADDITION = r'\ArchiveFullBlock{\par\vspace{40pt}}' + '\n'

def sha(data):
    return hashlib.sha256(data).hexdigest()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    old = (WORK / 'before' / REL).read_text()
    new = (WORK / 'candidates' / REL).read_text()
    assert new.count(ADDITION) == 1 and new.replace(ADDITION, '') == old
    proofs = []
    for lang in ('fr', 'en'):
        for form in ('reading', 'full'):
            proof = WORK / 'proof' / f'{lang}_43_scan095_{form}'
            result = json.loads((proof / 'result.json').read_text())
            log = (proof / 'test.log').read_text()
            overruns = [float(x) for x in re.findall(r'Overfull \\[hv]box \(([\d.]+)pt', log)]
            assert result['status'] == 'pass' and max(overruns, default=0) <= 2
            assert 'Missing character' not in log
            proofs.append({'language': lang, 'form': form,
                           'pdf_sha256': sha((proof / 'test.pdf').read_bytes()),
                           'max_overfull_pt': max(overruns, default=0), 'missing_characters': 0})
    book = json.loads((WORK / 'context40/result.json').read_text())
    margin = json.loads((EDITION / 'reports/MARGIN_LABEL_43_95_CONTEXT40.json').read_text())
    assert book['ok'] and book['references_settled'] and book['over_2pt'] == 0
    assert book['missing_characters'] == 0
    assert margin['counts']['distinct_label_pairs_intersecting'] == 0
    assert margin['counts']['label_rectangles_outside_page'] == 0
    assert margin['counts']['diagnostics'] == 0
    reason = ('Reserve 40pt only in the full form after the trailing manuscript-page mark. '
              'Actual PDF inspection showed p.94 overprinted by the following scan96 first-reading label. '
              'An 8pt full-book probe remained insufficient: the preceding scan label and authorial marginal '
              'drawing push the manuscript-page mark down. The 40pt reserve separates both labels in the '
              'exact four-source book-preamble context. Source words, mathematics, drawings and marks are '
              'unchanged; exact inverse removal restores all previous source bytes. Reading projection '
              'suppresses the existing ArchiveFullBlock wrapper. Four isolated proofs and the context '
              'proof were actually inspected; the final whole-book gate is reported separately.')
    if args.apply:
        current = EDITION.parent / 'work/pages' / REL
        assert current.read_text() == old
        buffer = io.StringIO()
        csv.writer(buffer, delimiter='\t', lineterminator='\n').writerow([
            'pages/' + str(REL), old.splitlines().index(r'\mspage{94}') + 1,
            '\\mspage{94}\n', '\\mspage{94}\n' + ADDITION, reason])
        descriptor = os.open(EDITION / 'FIXES.tsv', os.O_WRONLY | os.O_APPEND)
        try:
            os.write(descriptor, buffer.getvalue().encode())
        finally:
            os.close(descriptor)
        current.write_text(new)
        overlay = EDITION / 'pages_changed' / REL
        overlay.parent.mkdir(parents=True, exist_ok=True)
        overlay.write_text(new)
    report = {'applied': args.apply, 'file': 'pages/' + str(REL),
              'before_sha256': sha(old.encode()), 'after_sha256': sha(new.encode()),
              'exact_inverse_equal': True, 'only_added_layout': ADDITION,
              'four_projected_proofs': proofs, 'four_source_book_context': book,
              'margin_counts': margin['counts'],
              'visual_evidence': ['reports/margin_release_alerts/43_scan095_four_proofs40.png',
                                  'reports/margin_release_alerts/43_scan095_context40.png'],
              'scope': 'Layout only. No mathematical check or new scan reading.'}
    (EDITION / 'reports/LAYOUT_43_95.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'applied': args.apply, 'source': str(REL), 'after_sha256': report['after_sha256']}))

if __name__ == '__main__':
    main()
