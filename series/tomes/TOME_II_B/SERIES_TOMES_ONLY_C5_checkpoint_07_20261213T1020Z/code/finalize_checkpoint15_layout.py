"""Join actual dual-edition visual receipts without widening either review scope."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib, json
R=Path(__file__).resolve().parents[1]
out=R/'records/layout/ch03_checkpoint15/VISUAL_REVIEW.json';assert not out.exists()
mp=out.parent/'MAIN_VISUAL_REVIEW.json';rp=out.parent/'READER_VISUAL_INSPECTION_RECEIPT_2026-12-05.json'
m=json.loads(mp.read_text());r=json.loads(rp.read_text())
assert not m['layout_defects_observed']
assert not r['visual_result']['blocking_layout_defects_observed']
pdfhash={'TOME':m['pdf_sha256'],'TOME_WITH_HIS_TEXT':r['pdf']['sha256']}
assert all(hashlib.sha256((R/(n+'.pdf')).read_bytes()).hexdigest()==h for n,h in pdfhash.items())
reportpath=R/'records/BUILD_REPORT.json';before=reportpath.read_bytes();build=json.loads(before)
for n in build:
    assert build[n]['auxiliary_bytes_stable']
    assert all(not build[n][k] for k in ['horizontal_overflows_above_2pt','vertical_overflows','missing_characters','unresolved_references'])
    build[n]['visual_review']='passed bounded rendered-page inspection; exact pages/actors/limits in records/layout/ch03_checkpoint15/VISUAL_REVIEW.json'
    build[n]['pdf_sha256']=pdfhash[n]
    build[n]['physical_pages']=335 if n=='TOME' else 340
    build[n]['visual_distinct_pages']=51 if n=='TOME' else 67
now=datetime.now(timezone.utc).isoformat()
with (R/'records/BUILD_REPORT_HISTORY.jsonl').open('a') as f:
    f.write(json.dumps({'recorded_at_utc':now,'stage':'before completed checkpoint15 bounded visual review','report_sha256':hashlib.sha256(before).hexdigest(),'report':json.loads(before)})+'\n')
reportpath.write_text(json.dumps(build,indent=2)+'\n')
d={'created_utc':now,'root_acceptance':'The full reader report and its bounded coverage/result metadata were read; root separately viewed the main-edition pages. No all-pages or mathematical certification inferred.',
 'review_model':'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; no human check',
 'main':{'receipt':str(mp.relative_to(R)),'sha256':hashlib.sha256(mp.read_bytes()).hexdigest(),'pdf_sha256':pdfhash['TOME'],'physical_pages':335,'distinct_inspected_pages':51},
 'reader':{'receipt':str(rp.relative_to(R)),'sha256':hashlib.sha256(rp.read_bytes()).hexdigest(),'pdf_sha256':pdfhash['TOME_WITH_HIS_TEXT'],'physical_pages':340,'distinct_inspected_pages':67},
 'total_distinct_edition_pages_inspected':118,
 'blocking_layout_defects':[],
 'nonblocking_observations':r['visual_result']['nonblocking_observations'],
 'build_report_sha256':hashlib.sha256(reportpath.read_bytes()).hexdigest(),
 'mechanical_checker':{'log':'logs/tome_done_checkpoint15.txt','sha256':hashlib.sha256((R/'logs/tome_done_checkpoint15.txt').read_bytes()).hexdigest(),'result':'complete','limit':'Mechanical completion only. The whole book remains INCOMPLETE.'},
 'source_sha256':hashlib.sha256((R/'chapters/03_surface_zero_cycles.tex').read_bytes()).hexdigest(),
 'chapter_admission_performed':False}
out.write_text(json.dumps(d,indent=2)+'\n')
with (R/'REPORT.md').open('a') as f:
    f.write('\n## '+now+' — Surface placement and current dual layout\n\n'
      'The full surface argument is now in the separately headed final part of Chapter3. Four global statements are explicitly OPEN underD016;15 local declarations keep their precise checked or known-input scope. Three unsuccessful strict main attempts remain recorded. The three family methods and18 additional finding entries have been integrated, without deleting the earlier arguments. The known nested-Hilbert input is not advertised as a project finding.\n\n'
      'The expanded build first exposed a bibliography suffix failure after26 same-author/year works. A renamed licensed adaptation uses a, …, z, aa, …; actual BibTeX was checked on703 duplicate-author/year entries plus an unsuffixed singleton against independent lexical enumeration. The failed outputs and the transient shared-disk I/O failure are preserved separately. The successful final build uses3passes in each edition and stable auxiliary references. Main335pages: horizontal overflows1.78029,1.32959,0.92265pt; reader340pages additionally0.98972pt. Both have zero overflows above2pt, zero vertical overflows, zero missing characters and zero unresolved references. Earlier surface overflows12.60506,6.27803,4.28282 and2.1108pt were removed by the documented layout-only changes.\n\n'
      'Root viewed51distinct main-edition pages, including the complete proposed-surface section and full-size overflow/positivity pages; a separate same-model worker viewed67reader-edition pages, including all quotation starts,31full-size views and the extra final findings page. No blocking visible defect was found. Sparse final pages and compressed bibliography-note spacing remain nonblocking observations. Exact hashes, image paths and coverage are in records/layout/ch03_checkpoint15/VISUAL_REVIEW.json. The unmodified supplied checker printed complete; that result does not certify the complete tome. Chapter3 master application and admission remain separately recorded gates.\n')
print(json.dumps({'path':str(out.relative_to(R)),'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'build_sha256':d['build_report_sha256']},indent=2))
