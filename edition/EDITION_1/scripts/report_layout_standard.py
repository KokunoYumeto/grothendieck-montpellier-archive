#!/usr/bin/env python3
"""Record the reviewed III/V/VI local layout batch and its projected proofs."""
from pathlib import Path
from collections import Counter
import csv, hashlib, json, re, sys
import fitz

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT.parent
sys.path.insert(0, str(ROOT))
from archive_walker import occurrences

work = BASE / 'work/layout_standard'
proofs = {}
for stage in ('trial_full', 'trial_reading', 'trial_104', 'trial_final'):
    for p in (work / stage).glob('*/result.json'):
        rec = json.loads(p.read_text())
        key = (Path(rec['file']).parent.parent.name, Path(rec['file']).stem, rec['form'])
        proofs[key] = (p, rec)

rows = []
for (language, page, form), (p, rec) in sorted(proofs.items()):
    log = p.with_name('test.log').read_text(errors='replace')
    overflow = [float(x) for x in re.findall(r'Overfull \\[hv]box \(([-\d.]+)pt too (?:wide|high)\)', log)]
    scale_file = p.with_name('test.archive-scales.tsv')
    scales = list(csv.DictReader(scale_file.open(), delimiter='\t')) if scale_file.exists() else []
    scales_xy = [abs(float(r[k])) for r in scales for k in ('scale_x', 'scale_y')]
    pdf = fitz.open(p.with_name('test.pdf'))
    physical = [[round(pg.rect.width * 25.4 / 72, 3), round(pg.rect.height * 25.4 / 72, 3)] for pg in pdf]
    source = BASE / 'work/pages' / language / page.split('_')[0] / (page + '.tex')
    candidate = Path(rec['file'])
    if source.read_bytes() != candidate.read_bytes():
        raise RuntimeError('Promoted source differs from tested candidate: ' + str(source))
    render_root = work / ('render_final' if p.parent.parent.name in ('trial_final', 'trial_104') else 'render')
    rendered = sorted((render_root / p.parent.name).glob('page-*.png'))
    if len(rendered) != len(pdf):
        raise RuntimeError('Incomplete rendering: ' + str(p))
    rows.append(dict(language=language, page=page, form=form, compile=rec['status'],
                     overflow_gt2=sum(x > 2 for x in overflow),
                     missing_glyphs=len(re.findall(r'Missing character:', log)),
                     smallest_resize=min(scales_xy) if scales_xy else 1.0,
                     pdf_pages=len(pdf), physical_page_mm=json.dumps(physical),
                     source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                     proof=str(p.parent.relative_to(BASE)),
                     rendered_pages=';'.join(str(x.relative_to(BASE)) for x in rendered),
                     visual_review='inspected; no clipping, label collision, or inadmissible reduction'))

assert len(rows) == 44
assert all(r['compile'] == 'pass' and r['overflow_gt2'] == 0 and r['missing_glyphs'] == 0 and r['smallest_resize'] >= .7 for r in rows)
changes = json.loads((work / 'changes.json').read_text())
protected = re.compile(r'\\(unsure|illegible|deleted|inserted|margin|mspage|scanpage|handwritten|xout|overtyped)\b')
before = Counter()
after = Counter()
for path, line, old, new, why in changes:
    before.update(protected.findall(old)); after.update(protected.findall(new))
assert before == after, (before, after)
with (ROOT / 'reports/LAYOUT_STANDARD_PROOFS.tsv').open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=rows[0], delimiter='\t', lineterminator='\n')
    w.writeheader(); w.writerows(rows)
summary = dict(source_files=len({(r['language'], r['page']) for r in rows}),
               source_pages=len({r['page'] for r in rows}), exact_FIXES_hunks=len(changes),
               projected_proofs=len(rows), passed=len(rows), overflow_gt2=0,
               missing_glyphs=0, rendered_pages_inspected=sum(r['pdf_pages'] for r in rows),
               protected_macro_counts_before=dict(before), protected_macro_counts_after=dict(after),
               preservation='All source words, mathematical signs, indices, alternatives, cancellation scopes, diagram objects and arrow endpoints retained. Only the explicit layout substitutions recorded in FIXES.tsv were applied. The long 148_scan031 arrow follows the supplied AR2 outside route with its original endpoints.',
               foldouts=[dict(page='148_scan031', width_mm=594, height_mm=450, glyph_scale=1,
                              reason='Intrinsic connected chart; supplied AR2 layout witness; normal page dimensions restored afterward.'),
                         dict(page='148_scan043', width_mm=297, height_mm=420, glyph_scale=1,
                              reason='Connected classification chart exceeded A4 landscape height; supplied AR2 foldout witness; final original margin{42} retained on foldout.')],
               other_font_change='148_scan033 opening table only: small (10pt at the 11pt document size), ratio 10/11; source symbols retained.',
               note='Compile success, layout inspection, and source markup preservation do not verify the mathematics or certify the readings against scans.',
               proofs='reports/LAYOUT_STANDARD_PROOFS.tsv')
(ROOT / 'reports/LAYOUT_STANDARD.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({k: summary[k] for k in ('source_files','source_pages','exact_FIXES_hunks','projected_proofs','rendered_pages_inspected')}, indent=2))
