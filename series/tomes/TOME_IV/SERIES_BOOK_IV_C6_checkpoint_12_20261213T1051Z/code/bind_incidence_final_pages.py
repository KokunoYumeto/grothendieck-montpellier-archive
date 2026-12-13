"""Join the two actual page-review receipts and bind the admission inputs."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json

R=Path(__file__).resolve().parents[1]
W=R.parent/'work_analysis/incidence_order'
V=W/'final_visual'
A=R.parent/'work_analysis/incidence_order_independent'
NOW=datetime.now(timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
target=R/'records/INCIDENCE_FINAL_PAGE_BINDING.json'
assert not target.exists(),'Final page bindings are immutable.'
identity_path=V/'PAGE_IDENTITY_AND_PENDING_REVIEW.json'
identity=json.loads(identity_path.read_text())
root_path=V/'CC0_VISUAL_REVIEW.json'
reader_path=V/'READER_VISUAL_REVIEW.json'
root=json.loads(root_path.read_text());reader=json.loads(reader_path.read_text())
assert root['approved'] is True and reader['coverage']['complete'] is True
assert not reader['visible_defects']
assert all(reader['binding_checks'].values())
assert reader['pdf']['sha256']==identity['pdfs']['TOME_WITH_HIS_TEXT']['pdf_sha256']
assert reader['identity_manifest']['sha256']==root['identity_receipt_sha256']==sha(identity_path)
assert reader['newly_inspected_physical_pages']==identity['pdfs']['TOME_WITH_HIS_TEXT']['pending_new_page_views']
assert reader['reused_page_mappings']==identity['pdfs']['TOME_WITH_HIS_TEXT']['prior_identical_pages']
assert root['newly_actually_viewed_pages']==identity['pdfs']['TOME']['pending_new_page_views']
assert root['prior_identical_pages']==identity['pdfs']['TOME']['prior_identical_pages']
prior=R.parent/'work_analysis/incidence_order/pre_chapter5_build'
assert sha(prior/'VISUAL_REVIEW.json')==identity['prior_review_sha256']
assert sha(prior/'APPROVED_PAGE_PIXELS.json')==identity['prior_pixel_manifest_sha256']
visual={'at':NOW,'scope':'Complete final page coverage:59 newly viewed pages per edition, plus129 CC0 and132 reader pages whose RGB pixels exactly match previously inspected pages. New and reused page sets are explicitly separated; no unseen page is credited from a render alone.','pdfs':{}}
for stem,receipt_path,fresh in [('TOME',root_path,root['newly_actually_viewed_pages']),('TOME_WITH_HIS_TEXT',reader_path,reader['newly_inspected_physical_pages'])]:
    v=identity['pdfs'][stem]
    reused=[x['current_physical_page'] for x in v['prior_identical_pages']]
    assert not set(fresh)&set(reused)
    assert sorted(fresh+reused)==list(range(1,v['total_pages']+1))
    assert sha(R/(stem+'.pdf'))==v['pdf_sha256']
    assert sha(R/(stem+'.log'))==v['log_sha256']
    visual['pdfs'][stem]={'sha256':v['pdf_sha256'],'log_sha256':v['log_sha256'],
      'inspected_pdf_pages':sorted(fresh+reused),'newly_actually_viewed_pages':fresh,
      'prior_identical_page_mappings':v['prior_identical_pages'],
      'actual_view_receipt':str(receipt_path.relative_to(R.parent)),
      'actual_view_receipt_sha256':sha(receipt_path),
      'prior_review_sha256':identity['prior_review_sha256'],
      'prior_pixel_manifest_sha256':identity['prior_pixel_manifest_sha256']}
save(R/'records/build/VISUAL_REVIEW.json',visual)
audit=A/'INCIDENCE_AUDIT_RECEIPT.json'
candidate=W/'CHAPTER_CANDIDATE_RECEIPT.json'
j=json.loads(candidate.read_text())
assert j['numbers_final'] is True and j['aux_sha256']==sha(R/'TOME.aux')
binding={'at':NOW,'approved':True,
 'frozen_mathematical_audit_sha256':sha(audit),'candidate_receipt_sha256':sha(candidate),
 'chapter_sha256':sha(R/'chapters/05_incidence_order.tex'),
 'context_sha256':sha(W/'CHAPTER_STATEMENT_CONTEXTS.json'),
 'aux_sha256':sha(R/'TOME.aux'),
 'build_check_sha256':sha(R/'records/build/BUILD_CHECK.json'),
 'page_bounds_sha256':sha(R/'records/build/PAGE_BOUNDS.json'),
 'visual_review_sha256':sha(R/'records/build/VISUAL_REVIEW.json'),
 'cc0_view_receipt_sha256':sha(root_path),'reader_view_receipt_sha256':sha(reader_path),
 'scope':'Final unchanged source, mathematical audit, independently approved candidates and contexts, final shared theorem/page numbers, clean builds, line bounds and all actual-page inspection coverage.'}
save(target,binding)
print(json.dumps(binding,indent=2))
