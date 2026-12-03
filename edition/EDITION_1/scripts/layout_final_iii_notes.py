#!/usr/bin/env python3
"""Verify/promote source-local spacing repairs after final III review.

The exact inverse of one added layout command restores each prior source.
No drawing, word, mathematical token, uncertainty or mark is removed.
"""
from pathlib import Path
import argparse, csv, difflib, hashlib, io, json, os, re, sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from mark_projection import annotate


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--work', type=Path, default=ROOT.parent/'work')
    p.add_argument('--pages', type=Path, default=ROOT.parent/'work/pages')
    p.add_argument('--apply', action='store_true')
    p.add_argument('--scan', action='append', choices=('122', '031', '033', '047'))
    p.add_argument('--report', type=Path, default=ROOT/'reports/LAYOUT_FINAL_III_NOTES.json')
    a = p.parse_args()
    jobs = [('en/142/142_scan122.tex', 'layout142122', '\\vspace{8pt}\n',
             'Add 8pt vertical spacing before the final manuscript-page mark. '
             'The two label annotations otherwise overlap visibly in the English reading book. '
             'The four-form full-book probe has zero label intersections or outside-page labels; '
             'the repaired source122 block was inspected in all four forms. French source122 is unchanged.')]
    for lang in ('fr', 'en'):
        for scan in ('031', '033', '047'):
            jobs.append((f'{lang}/148/148_scan{scan}.tex', 'layout148notes33' if scan == '033' else 'layout148notes', '\\nopagebreak[4]',
                         'Keep the marginal-note label with its first drawing by preventing the page break '
                         'immediately before that drawing. The source words, mathematics, drawing paths, '
                         'sizes and marks are unchanged. Both matching projected forms compile without '
                         'overfull boxes above2pt or missing characters; the leading note blocks in all '
                         'four language/form combinations were actually inspected.'))
    if a.scan:
        jobs = [j for j in jobs if Path(j[0]).stem[-3:] in a.scan]
    rows, hunks, promotions = [], [], []
    for rel, workspace, addition, reason in jobs:
        before = a.work/workspace/'before'/rel
        candidate = a.work/workspace/'candidates'/rel
        old, new = before.read_text(), candidate.read_text()
        assert new.count(addition) == old.count(addition) + 1, rel
        assert new.replace(addition, '', 1) == old, rel
        row = {'file': 'pages/'+rel, 'before_sha256': digest(old.encode()),
               'after_sha256': digest(new.encode()), 'exact_inverse_equal': True,
               'only_added_layout': addition, 'proofs': []}
        for form in ('reading', 'full'):
            proof = a.work/workspace/'proof'/(Path(rel).parts[0]+'_'+Path(rel).stem+'_'+form)
            result = json.loads((proof/'result.json').read_text())
            projected, _ = annotate(new, Path(rel).stem, form)
            assert projected in (proof/'test.tex').read_text(), (rel, form)
            log = (proof/'test.log').read_text()
            over = [float(x) for x in re.findall(r'Overfull \\[hv]box \(([\d.]+)pt', log)]
            assert result['status'] == 'pass' and max(over, default=0) <= 2
            assert 'Missing character' not in log
            row['proofs'].append({'form': form, 'folder': str(proof),
                                  'pdf_sha256': digest((proof/'test.pdf').read_bytes()),
                                  'style_sha256': digest((proof/'archive.sty').read_bytes()),
                                  'max_overfull_pt': max(over, default=0), 'missing_characters': 0})
        old_lines, new_lines = old.splitlines(True), new.splitlines(True)
        for tag, i, j, k, l in difflib.SequenceMatcher(a=old_lines, b=new_lines, autojunk=False).get_opcodes():
            if tag != 'equal':
                hunks.append([row['file'], i+1, ''.join(old_lines[i:j]), ''.join(new_lines[k:l]),
                              reason+' Exact inverse deletion of the added layout command restores all prior source bytes.'])
        rows.append(row)
        promotions.append((a.pages/rel, ROOT/'pages_changed'/rel, old, new))
    if a.apply:
        for current, _, old, _ in promotions:
            assert current.read_text() == old, str(current)
        buf = io.StringIO()
        csv.writer(buf, delimiter='\t', lineterminator='\n').writerows(hunks)
        fd = os.open(ROOT/'FIXES.tsv', os.O_WRONLY|os.O_APPEND)
        try:
            os.write(fd, buf.getvalue().encode())
        finally:
            os.close(fd)
        for current, overlay, _, new in promotions:
            current.write_text(new)
            overlay.parent.mkdir(parents=True, exist_ok=True)
            overlay.write_text(new)
    report = {'scope': 'Local layout additions; no scan rereading, mathematical verification or drawing-geometry change.',
              'applied': a.apply, 'changed_files': len(rows), 'exact_fix_hunks': len(hunks), 'pages': rows,
              'full_book_142_probe': str(a.work/'layout142122/BOOK_MARGIN.json'),
              'final_book_note_review': 'Recorded separately against the final rebuilt III PDF hashes.'}
    a.report.write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({k: v for k, v in report.items() if k != 'pages'}))


if __name__ == '__main__':
    main()
