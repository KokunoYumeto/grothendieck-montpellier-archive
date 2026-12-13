"""Record actual visual reading, preserve it, and correct the Noether locator."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil
R=Path(__file__).resolve().parents[1]
layout=R/'records/layout/ch04_surface_integral_20261206'
render=json.loads((layout/'RENDER_RECEIPT.json').read_text())
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
now=datetime.now(timezone.utc).isoformat()
for stem,e in render['editions'].items():
    assert sha(R/(stem+'.pdf')) == e['pdf_sha256']
    assert sha(R/(stem+'.log')) == e['log_sha256']
    for c in e['contacts']:
        assert sha(R/c['path']) == c['sha256']
report_path=R/'records/BUILD_REPORT.json'
report=json.loads(report_path.read_text())
before=layout/'BUILD_REPORT_BEFORE_VISUAL_ACCEPTANCE.json'
assert not before.exists()
shutil.copy2(report_path,before)
inspection={
 'recorded_utc':now,
 'reviewer':'GPT-6 Astra (OpenAI), ChatGPT Pro; separate reasoning-effort setting not exposed; TOME_II_B root',
 'main_actual_inspection':'All eleven contact sheets, 65 selected pages, were actually viewed in the preceding active segment before the executor interruption. This receipt preserves that observation; it does not invent an exact earlier tool timestamp.',
 'reader_actual_inspection':'All eleven contact sheets, 64 selected pages, actually viewed after 06:01 UTC on 6 December 2026 in this segment.',
 'coverage':'All 33 newly integrated pages per edition, all previously failed overflow locations, title/front matter, contents, New findings, chapter boundaries, spread samples from earlier chapters and bibliography.',
 'decision':'PASS for layout: no clipping, collisions, missing glyphs, broken references or unreadable display alignment observed. The independently identified Noether primary-source locator is corrected separately below.',
 'editions':{s:{'pdf_sha256':e['pdf_sha256'],'log_sha256':e['log_sha256'],'pages':e['pages'],'selected_pages':e['selected_pages'],'contacts':e['contacts']} for s,e in render['editions'].items()}}
(layout/'ACTUAL_VISUAL_REVIEW.json').write_text(json.dumps(inspection,indent=2)+'\n')
for stem in report:
    report[stem]['visual_review']='PASS: actual root inspection; records/layout/ch04_surface_integral_20261206/ACTUAL_VISUAL_REVIEW.json'
report_path.write_text(json.dumps(report,indent=2)+'\n')
H=R/'records/history/ch04_before_noether_locator_20261206'
H.mkdir(exist_ok=False)
rels=['chapters/04_surface_reduction.tex','records/BUILD_REPORT.json']+[f'{s}.{e}' for s in ['TOME','TOME_WITH_HIS_TEXT'] for e in ['pdf','log','aux','toc','bbl']]
for rel in rels:
    out=H/rel;out.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(R/rel,out)
p=R/'chapters/04_surface_reduction.tex';s=p.read_text()
old="characteristic \\citep[VIII, Th.~3.6]{CH03-BlochSGA6Core1971}. Since"
new="characteristic \\citep[\\S1, p.~97; \\S7, p.~113]{BCE-BorelSerre1958}. Since"
assert s.count(old)==1
p.write_text(s.replace(old,new))
record={'utc':now,'change':'Replace the graded-K-theory-only SGA6 VIII3.6 locator for the full Chow-valued Noether formula by the opened original Borel–Serre 1958 §§1,7, pp.97,113.','mathematical_statement_changed':False,'public_source_sha256':sha(p),'preserved_baseline':str(H.relative_to(R)),'next_gate':'Fresh dual build, compare page rasters, inspect every changed page.'}
(R/'records/CH04_NOETHER_PRIMARY_LOCATOR_FIX_2026-12-06.json').write_text(json.dumps(record,indent=2)+'\n')
with (R/'REPORT.md').open('a') as f:
    f.write(f'\n## {now} — Surface and integral-extension visual review\n\nBoth 434/439-page editions pass the actual rendered-page inspection: 65 main and 64 reader pages, including every new page and the formerly overflowing locations. The final logs have no horizontal overflow above 2pt, no vertical overflow, no missing character and no unresolved reference. The Noether formula citation is separately corrected from the graded K-theory SGA6 locator to the opened original Borel–Serre statement; a fresh build and changed-page comparison follow. This is a layout and source-locator acceptance, not whole Chapter 4 admission.\n')
print(json.dumps(record))
