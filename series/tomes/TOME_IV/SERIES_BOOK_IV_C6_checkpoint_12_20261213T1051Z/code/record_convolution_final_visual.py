"""Record the six final CC0 bibliography pages actually viewed by root."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json
R=Path(__file__).resolve().parents[1]
W=R.parent/'work_analysis/convolution_chapter/final_visual_bibliography'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
ip=W/'PAGE_IDENTITY_AND_PENDING_REVIEW.json';ident=json.loads(ip.read_text());v=ident['pdfs']['TOME']
p=W/'CC0_VISUAL_REVIEW.json';assert not p.exists()
assert v['pending_new_page_views']==[219,220,222,223,224,227]
assert len(v['prior_identical_pages'])==221 and v['total_pages']==227
assert len(v['contact_sheets'])==2
assert [x for c in v['contact_sheets'] for x in c['physical_pages']]==v['pending_new_page_views']
for c in v['contact_sheets']:assert sha(R.parent/c['path'])==c['sha256']
assert sha(R/'TOME.pdf')==v['pdf_sha256'] and sha(R/'TOME.log')==v['log_sha256']
d={'reviewed_at':datetime.now(timezone.utc).isoformat(),
 'reviewer':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root',
 'pdf':'TOME.pdf','pdf_sha256':v['pdf_sha256'],'log_sha256':v['log_sha256'],
 'total_pages':227,'newly_actually_viewed_pages':v['pending_new_page_views'],
 'contact_sheets_actually_viewed':v['contact_sheets'],
 'prior_identical_pages':v['prior_identical_pages'],'identity_receipt_sha256':sha(ip),
 'prior_review_sha256':ident['prior_review_sha256'],
 'prior_pixel_manifest_sha256':ident['prior_pixel_manifest_sha256'],
 'scope':'Root actually viewed both contact sheets in two separate successful view_image outputs, reading all six changed bibliography pages. All other pages reuse only exact RGB identity with the complete earlier actual-view receipts.',
 'findings':'The seven new Verified notes state the recorded exact source scopes. No clipping, collision, missing glyph, unresolved reference or illegible line was observed. The HJ DOI is 10.1017/CBO9780511840371; the publisher identifier was verified and no DOI correction was needed.',
 'approved':True}
p.write_text(json.dumps(d,indent=2)+'\n')
print(json.dumps({'receipt':str(p),'sha256':sha(p),'newly_viewed':6,'identical':221}))
