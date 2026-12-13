"""Record actual page inspection and accept the stable prescribed-axis build."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

root=Path(__file__).resolve().parents[1]
now=datetime.now(timezone.utc).isoformat()
out=root/'records/CH04_AXES_FINAL_VISUAL_ACCEPTANCE_2026-12-06.json'
assert not out.exists()
base=json.loads((root/'records/layout/ch04_axes_final_20261206/RENDER_RECEIPT.json').read_text())
comparison_path=root/'records/layout/ch04_toc_final_number_spacing_20261206/RENDER_AND_COMPARISON_RECEIPT.json'
comparison=json.loads(comparison_path.read_text())
reportpath=root/'records/BUILD_REPORT.json';oldreport=reportpath.read_bytes()
report=json.loads(oldreport)
result={'actual_visual_acceptance_utc':now,
        'reviewer':'GPT-6 Astra (OpenAI), ChatGPT Pro mode, TOME_II_B; reasoning effort not separately exposed. No human check.',
        'status':'PASS at the present production scope',
        'editions':{},
        'mathematical_scope':'This closes the required typesetting and visual gate for the integrated prescribed-axis sections. Exact occurrence binding and whole Chapter 4 admission remain separate.',
        'actual_inspection':'Root actually displayed and inspected all 12 main and 13 reader original axis/spread contacts, and both final five-page contents contacts. Every new axis page in each edition was inspected. No statement that all pages were visually read is made.',
        'resolved_findings':['Long contents titles now have a separate page-number column.','Long subsection identifiers now have their own sufficient width.','All visible contents-title/identifier/page-number collisions are resolved.'],
        'comparison_receipt':str(comparison_path.relative_to(root)),
        'comparison_receipt_sha256':hashlib.sha256(comparison_path.read_bytes()).hexdigest()}
for name in ['TOME','TOME_WITH_HIS_TEXT']:
    c=comparison['editions'][name];checks=report[name]
    assert hashlib.sha256((root/(name+'.pdf')).read_bytes()).hexdigest()==c['pdf_sha256']
    assert hashlib.sha256((root/(name+'.log')).read_bytes()).hexdigest()==c['log_sha256']
    assert c['all_noncontents_pages_pixel_identical']
    assert not checks['horizontal_overflows_above_2pt']
    assert not checks['vertical_overflows']
    assert not checks['missing_characters']
    assert not checks['unresolved_references']
    result['editions'][name]={
        'page_count':c['page_count'],'pdf_sha256':c['pdf_sha256'],
        'log_sha256':c['log_sha256'],'aux_sha256':c['aux_sha256'],
        'actual_original_selected_pages':base['editions'][name]['selected_pages'],
        'actual_new_axis_pages':base['editions'][name]['axis_physical_pages'],
        'actual_final_contents_pages':c['contents_physical_pages'],
        'actual_final_contents_images':[x['path'] for x in c['contacts']],
        'all_noncontents_pages_pixel_identical':True,
        'unchanged_noncontents_pages':c['unchanged_pages'],
        'horizontal_overflows_above_2pt':0,'vertical_overflows':0,
        'missing_characters':0,'unresolved_references':0,
        'remaining_small_horizontal_overflows':checks['horizontal_overflows']}
    report[name]['visual_review']='PASS: actual root inspection and complete noncontents pixel identity; records/CH04_AXES_FINAL_VISUAL_ACCEPTANCE_2026-12-06.json'
history=root/'records/history/ch04_axes_final_build_before_visual_acceptance.json'
assert not history.exists();history.write_bytes(oldreport)
reportpath.write_text(json.dumps(report,indent=2)+'\n')
out.write_text(json.dumps(result,indent=2)+'\n')
with (root/'REPORT.md').open('a') as f:
    f.write(f'\n## {now} - Prescribed-axis dual build and actual visual acceptance\n\nThe integrated geometry, two orthogonal-monodromy proofs, common density-one-half selection, rational tensor extraction and separate Hodge/Tate transfers now pass the full production typesetting gate. The stable editions have 400 and 405 pages. Final counts in each edition: horizontal boxes above 2pt 0; vertical overflows 0; missing characters 0; unresolved references 0. Root actually inspected all 37 new axis pages per edition and the whole-book samples (71 main and 73 reader pages), then all ten final contents pages. All 795 noncontents pages are pixel-identical to the inspected production pair; this is a rendering comparison, not a claim that every page was manually read.\n\nActual inspection found crowded contents page numbers and subsection identifiers. The first margin trial had one 3.87451pt box per edition; the wider-identifier trial had two excessive boxes per edition, 2.51363pt and 9.34952pt. Their logs, source and PDFs are retained. The final source reserves both columns while preserving the original title-column start, and the final contents were actually viewed. The exact accepted PDF hashes and contacts are recorded in records/CH04_AXES_FINAL_VISUAL_ACCEPTANCE_2026-12-06.json. No Chapter 4 or full-tome admission follows from this layout acceptance.\n')
print(json.dumps({'at_utc':now,'editions':{k:{'pages':v['page_count'],'sha256':v['pdf_sha256']} for k,v in result['editions'].items()},'status':result['status']},indent=2))
