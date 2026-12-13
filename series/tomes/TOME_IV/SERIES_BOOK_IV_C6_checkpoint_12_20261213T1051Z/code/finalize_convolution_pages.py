"""Bind actual final page reviews, unchanged proofs and final shared numbers."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
R=Path(__file__).resolve().parents[1]
W=R.parent/'work_analysis/convolution_chapter'
V=W/'final_visual_bibliography'
A=R.parent/'work_analysis/convolution_root_independent'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text())
def save(p,v):p.write_text(json.dumps(v,indent=2)+'\n')
now=datetime.now(timezone.utc).isoformat()
dest=R/'records/CONVOLUTION_FINAL_PAGE_BINDING.json';assert not dest.exists()
ip=V/'PAGE_IDENTITY_AND_PENDING_REVIEW.json';ident=load(ip)
root_path=V/'CC0_VISUAL_REVIEW.json';reader_path=V/'READER_VISUAL_REVIEW.json'
root=load(root_path);reader=load(reader_path)
assert root['approved'] and reader['visual_layout_approved']
assert reader['bibliography_marker_correction_approved'] and not reader['remaining_visual_or_marker_defects']
assert root['identity_receipt_sha256']==reader['page_identity_manifest_sha256']==sha(ip)
assert root['newly_actually_viewed_pages']==ident['pdfs']['TOME']['pending_new_page_views']
assert reader['actual_new_page_numbers']==ident['pdfs']['TOME_WITH_HIS_TEXT']['pending_new_page_views']
assert root['prior_identical_pages']==ident['pdfs']['TOME']['prior_identical_pages']
assert reader['previously_viewed_identical_pages']==ident['pdfs']['TOME_WITH_HIS_TEXT']['prior_identical_pages']
build=load(R/'records/build/BUILD_CHECK.json');bounds=load(R/'records/build/PAGE_BOUNDS.json')
visual={'at':now,'scope':'Every final page has actual inspection coverage: six new bibliography pages in each edition and exact RGB identity to the complete prior views for 221 CC0 and224 reader pages. Actual-view receipts and the pixel-identification chain remain separate.','pdfs':{}}
for stem,receipt,p in [('TOME',root,root_path),('TOME_WITH_HIS_TEXT',reader,reader_path)]:
 v=ident['pdfs'][stem];b=build[stem]
 assert sha(R/(stem+'.pdf'))==v['pdf_sha256']==receipt['pdf_sha256']==b['pdf_sha256']
 assert sha(R/(stem+'.log'))==v['log_sha256']==receipt['log_sha256']==b['log_sha256']
 assert not b['log_problems'] and not b['overfull_above_2pt']
 assert not bounds[stem]['text_right_edge_above_4pt']
 assert bounds[stem]['pdf_sha256']==v['pdf_sha256']
 viewed=v['pending_new_page_views'];prior=v['prior_identical_pages']
 complete=sorted(viewed+[x['current_physical_page'] for x in prior])
 assert complete==list(range(1,v['total_pages']+1))
 for c in v['contact_sheets']:assert sha(R.parent/c['path'])==c['sha256']
 visual['pdfs'][stem]={'sha256':v['pdf_sha256'],'log_sha256':v['log_sha256'],
  'inspected_pdf_pages':complete,'newly_actually_viewed_pages':viewed,
  'prior_identical_page_mappings':prior,'actual_view_receipt':str(p.relative_to(R.parent)),
  'actual_view_receipt_sha256':sha(p),'prior_review_sha256':ident['prior_review_sha256'],
  'prior_pixel_manifest_sha256':ident['prior_pixel_manifest_sha256']}
audit_path=A/'CONVOLUTION_AUDIT_RECEIPT.json';audit=load(audit_path)
candidate_path=W/'CHAPTER_CANDIDATE_RECEIPT.json';candidate=load(candidate_path)
assert audit['approved_for_admission'] and candidate['numbers_final']
assert audit['candidate_receipt_sha256']==sha(candidate_path)
assert audit['chapter_sha256']==candidate['chapter_sha256']==sha(R/'chapters/06_convolution.tex')
assert candidate['aux_sha256']==sha(R/'TOME.aux')
vp=R/'records/build/VISUAL_REVIEW.json';save(vp,visual)
binding={'at':now,'approved':True,'frozen_mathematical_audit_sha256':sha(audit_path),
 'candidate_receipt_sha256':sha(candidate_path),'chapter_sha256':candidate['chapter_sha256'],
 'context_sha256':sha(W/'CHAPTER_STATEMENT_CONTEXTS.json'),'aux_sha256':sha(R/'TOME.aux'),
 'build_check_sha256':sha(R/'records/build/BUILD_CHECK.json'),
 'page_bounds_sha256':sha(R/'records/build/PAGE_BOUNDS.json'),'visual_review_sha256':sha(vp),
 'cc0_view_receipt_sha256':sha(root_path),'reader_view_receipt_sha256':sha(reader_path),
 'scope':'Final unchanged source, full mathematical/source/context audit, final shared theorem/page numbers, clean build logs, line bounds and every actual page-view chain. This binding creates no new mathematical check or source-read event.'}
save(dest,binding)
print(json.dumps(binding,indent=2))
