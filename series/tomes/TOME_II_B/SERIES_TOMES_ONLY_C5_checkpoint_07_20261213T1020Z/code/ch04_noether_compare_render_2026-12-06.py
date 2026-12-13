"""Compare all pages to the actually inspected baseline; render every changed page."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json
import fitz
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]
H=R/'records/history/ch04_before_noether_locator_20261206'
O=R/'records/layout/ch04_noether_locator_20261206';O.mkdir(exist_ok=False)
report=json.loads((R/'records/BUILD_REPORT.json').read_text())
result={'utc':datetime.now(timezone.utc).isoformat(),'actual_visual_review':'pending changed-page inspection','editions':{}}
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
    checks=report[stem]
    assert not any(checks[x] for x in ['horizontal_overflows_above_2pt','vertical_overflows','missing_characters','unresolved_references'])
    old=fitz.open(H/(stem+'.pdf'));new=fitz.open(R/(stem+'.pdf'))
    changed=[];same=[];rasters=[]
    for i,p in enumerate(new):
        pix=p.get_pixmap(matrix=fitz.Matrix(1.5,1.5),colorspace=fitz.csGRAY,alpha=False)
        h=hashlib.sha256(pix.samples).hexdigest()
        prior=old[i].get_pixmap(matrix=fitz.Matrix(1.5,1.5),colorspace=fitz.csGRAY,alpha=False) if i<len(old) else None
        identical=prior is not None and (pix.width,pix.height)==(prior.width,prior.height) and pix.samples==prior.samples
        (same if identical else changed).append(i+1)
        rasters.append({'physical_page':i+1,'printed_page':p.get_label(),'sha256':h,'identical_to_baseline':identical})
    contacts=[]
    for off in range(0,len(changed),6):
        group=changed[off:off+6];canvas=Image.new('L',(1264,914*((len(group)+1)//2)),215)
        for j,pg in enumerate(group):
            page=new[pg-1];pix=page.get_pixmap(matrix=fitz.Matrix(1.5,1.5),colorspace=fitz.csGRAY,alpha=False)
            im=Image.frombytes('L',(pix.width,pix.height),pix.samples);im.thumbnail((612,882))
            tile=Image.new('L',(632,914),255);tile.paste(im,((632-im.width)//2,26))
            ImageDraw.Draw(tile).text((12,8),f'{stem}: physical {pg}; printed {page.get_label()}',fill=0)
            canvas.paste(tile,((j%2)*632,(j//2)*914))
        path=O/f'{stem}_changed_{off//6+1:02d}.png'
        canvas.quantize(colors=16,dither=Image.Dither.NONE).save(path,optimize=True)
        contacts.append({'path':str(path.relative_to(R)),'physical_pages':group,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
    result['editions'][stem]={'old_pages':len(old),'pages':len(new),'pdf_sha256':hashlib.sha256((R/(stem+'.pdf')).read_bytes()).hexdigest(),'log_sha256':hashlib.sha256((R/(stem+'.log')).read_bytes()).hexdigest(),'changed_pages':changed,'identical_pages':same,'contacts':contacts,'full_page_rasters':rasters}
(O/'RENDER_RECEIPT.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({s:{k:v[k] for k in ['old_pages','pages','changed_pages','contacts']} for s,v in result['editions'].items()},indent=2))
