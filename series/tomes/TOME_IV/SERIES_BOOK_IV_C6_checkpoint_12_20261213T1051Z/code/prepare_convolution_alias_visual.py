"""Preserve complete actual page evidence before the annotation-only rebuild."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,fitz
R=Path(__file__).resolve().parents[1]
W=R.parent/'work_analysis/convolution_chapter';H=W/'pre_alias_build'
assert not H.exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
vp=R/'records/build/VISUAL_REVIEW.json';visual=json.loads(vp.read_text())
now=datetime.now(timezone.utc).isoformat();pixels={'at':now,'render_scale':1.3,
 'scope':'Exact page pixels whose complete actual-view chain is bound in the copied visual receipt; no new viewing is inferred.','pdfs':{}}
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 pdf=R/(stem+'.pdf');v=visual['pdfs'][stem];assert sha(pdf)==v['sha256']
 doc=fitz.open(pdf);assert v['inspected_pdf_pages']==list(range(1,len(doc)+1))
 pages=[]
 for i,page in enumerate(doc,1):
  pix=page.get_pixmap(matrix=fitz.Matrix(1.3,1.3),alpha=False)
  pages.append({'physical_page':i,'pixel_sha256':hashlib.sha256(pix.samples).hexdigest(),
   'width':pix.width,'height':pix.height,'channels':pix.n})
 pixels['pdfs'][stem]={'pdf_sha256':sha(pdf),'pages':pages}
H.mkdir();(H/'VISUAL_REVIEW.json').write_bytes(vp.read_bytes())
pixels['previous_visual_review_sha256']=sha(H/'VISUAL_REVIEW.json')
(H/'APPROVED_PAGE_PIXELS.json').write_text(json.dumps(pixels,indent=2)+'\n')
source=(R/'code/prepare_convolution_visual_review.py').read_text()
source=source.replace("H=W/'pre_chapter6_build'","H=W/'pre_alias_build'")
source=source.replace("O=W/'final_visual'","O=W/'final_visual_aliases'")
dest=R/'code/render_convolution_alias_changes.py';assert not dest.exists();dest.write_text(source)
print(json.dumps({'baseline_visual_sha256':sha(H/'VISUAL_REVIEW.json'),
 'baseline_pixels_sha256':sha(H/'APPROVED_PAGE_PIXELS.json'),'render_script':str(dest)},indent=2))
