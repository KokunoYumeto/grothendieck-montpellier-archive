"""Bind exact page-image identity to prior visual review and list new pages to view."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib
import json
import fitz
from PIL import Image,ImageDraw

R=Path(__file__).resolve().parents[1]
W=R.parent/'work_analysis/profinite_chapter'
H=W/'pre_reader_comment_build'
O=W/'final_visual_after_reader_comment'
O.mkdir(exist_ok=True)
before=json.loads((H/'APPROVED_PAGE_PIXELS.json').read_text())
prior=json.loads((H/'VISUAL_REVIEW.json').read_text())
out={'at':datetime.now(timezone.utc).isoformat(),'render_scale':1.3,
     'prior_review_sha256':hashlib.sha256((H/'VISUAL_REVIEW.json').read_bytes()).hexdigest(),
     'prior_pixel_manifest_sha256':hashlib.sha256((H/'APPROVED_PAGE_PIXELS.json').read_bytes()).hexdigest(),
     'scope':'Only exact RGB pixel identity reuses the actual earlier page-view receipt. Every unmatched current page remains explicitly pending a fresh visual inspection.',
     'pdfs':{}}
bounds={}
build=json.loads((R/'records/build/BUILD_CHECK.json').read_text())
assert all(not v['log_problems'] and not v['overfull_above_2pt'] for v in build.values())
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
    known={}
    pinfo=before['pdfs'][stem]
    assert pinfo['pdf_sha256']==prior['pdfs'][stem]['sha256']
    for item in pinfo['pages']:
        assert item['physical_page'] in prior['pdfs'][stem]['inspected_pdf_pages']
        key=(item['pixel_sha256'],item['width'],item['height'],item['channels'])
        known.setdefault(key,[]).append(item['physical_page'])
    doc=fitz.open(R/(stem+'.pdf'))
    same=[]; changed=[]; images=[]; violations=[]
    for number,page in enumerate(doc,1):
        right=page.rect.width-20*72/25.4
        for x0,y0,x1,y1,word,*_ in page.get_text('words'):
            if 45<y0 and y1<page.rect.height-40 and x1>right+4:
                violations.append({'page':number,'text':word,'excess_pt':round(x1-right,3)})
        pix=page.get_pixmap(matrix=fitz.Matrix(1.3,1.3),alpha=False)
        key=(hashlib.sha256(pix.samples).hexdigest(),pix.width,pix.height,pix.n)
        if key in known:
            same.append({'current_physical_page':number,'previous_physical_page':known[key][0],
                         'pixel_sha256':key[0]})
        else:
            path=O/f'{stem}_{number:03d}.png'
            pix.save(path)
            changed.append(number)
            images.append((number,path))
    contacts=[]
    for index,start in enumerate(range(0,len(images),4),1):
        sheet=Image.new('RGB',(1290,1850),'#d0d0d0')
        nums=[]
        for k,(number,path) in enumerate(images[start:start+4]):
            pic=Image.open(path).convert('RGB')
            pic.thumbnail((625,890))
            tile=Image.new('RGB',(645,925),'#d0d0d0')
            tile.paste(pic,((645-pic.width)//2,25))
            ImageDraw.Draw(tile).text((12,8),f'{stem} physical page {number}',fill='black')
            sheet.paste(tile,((k%2)*645,(k//2)*925))
            nums.append(number)
        path=O/f'{stem}_changed_contact_{index:03d}.png'
        sheet.save(path)
        contacts.append({'path':str(path.relative_to(R.parent)),'physical_pages':nums,
                         'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
    out['pdfs'][stem]={'pdf_sha256':hashlib.sha256((R/(stem+'.pdf')).read_bytes()).hexdigest(),
      'log_sha256':hashlib.sha256((R/(stem+'.log')).read_bytes()).hexdigest(),
      'total_pages':len(doc),'prior_identical_pages':same,'pending_new_page_views':changed,'contact_sheets':contacts}
    bounds[stem]={'pdf_sha256':out['pdfs'][stem]['pdf_sha256'],'pages':len(doc),'text_right_edge_above_4pt':violations,'render_scale':1.3,'visual_review':'Actual page viewing recorded separately.'}
(R/'records/build/PAGE_BOUNDS.json').write_text(json.dumps(bounds,indent=2)+'\n')
dest=O/'PAGE_IDENTITY_AND_PENDING_REVIEW.json'
assert not dest.exists()
dest.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({stem:{'total_pages':v['total_pages'],'identical_pages':len(v['prior_identical_pages']),
                       'pending_new_page_views':v['pending_new_page_views'],'contact_count':len(v['contact_sheets'])}
                  for stem,v in out['pdfs'].items()},indent=2))
