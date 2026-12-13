"""Bind actual Chapter 5 page inspections to the final, unchanged PDFs."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

R=Path(__file__).resolve().parents[1]
W=R.parent/'work_analysis/incidence_order/final_visual'
NOW=datetime.now(timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
identity_path=W/'PAGE_IDENTITY_AND_PENDING_REVIEW.json'
identity=json.loads(identity_path.read_text())
root_path=W/'CC0_VISUAL_REVIEW.json'
assert not root_path.exists(), 'Actual-view receipts are immutable.'
v=identity['pdfs']['TOME']
assert v['total_pages']==188 and len(v['prior_identical_pages'])==129
assert len(v['contact_sheets'])==15
actual=[n for c in v['contact_sheets'] for n in c['physical_pages']]
assert actual==v['pending_new_page_views'] and len(actual)==59
for c in v['contact_sheets']:
    assert sha(R.parent/c['path'])==c['sha256']
assert sha(R/'TOME.pdf')==v['pdf_sha256']
root={'reviewed_at':NOW,
 'reviewer':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root',
 'pdf':'TOME.pdf','pdf_sha256':v['pdf_sha256'],'log_sha256':v['log_sha256'],
 'total_pages':188,'newly_actually_viewed_pages':actual,
 'contact_sheets_actually_viewed':v['contact_sheets'],
 'prior_identical_pages':v['prior_identical_pages'],
 'identity_receipt_sha256':sha(identity_path),
 'prior_review_sha256':identity['prior_review_sha256'],
 'prior_pixel_manifest_sha256':identity['prior_pixel_manifest_sha256'],
 'scope':'Root actually viewed each of the fifteen contact sheets in fifteen separate successful view_image outputs. An earlier combined call was truncated and contributes no inspection credit. The 129 other pages inherit only exact RGB pixel identity with the previously inspected pages.',
 'findings':'No clipped formulas, missing glyphs, collisions, unresolved printed references, or stranded headings were observed. The section-title line breaks on physical pages166 and171 are visible and nonblocking.',
 'approved':True}
save(root_path,root)
print(json.dumps({'root_receipt':str(root_path),'sha256':sha(root_path),'actually_viewed':59,'prior_identical':129}))
