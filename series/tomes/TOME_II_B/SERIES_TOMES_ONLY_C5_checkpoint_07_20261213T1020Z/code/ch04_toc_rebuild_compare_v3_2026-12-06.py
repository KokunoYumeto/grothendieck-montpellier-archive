"""Verify the contents-only reflow and render every revised contents page."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
import fitz
from PIL import Image, ImageDraw

root=Path(__file__).resolve().parents[1]
oldroot=root/'records/history/ch04_before_toc_spacing_20261206'
out=root/'records/layout/ch04_toc_final_number_spacing_20261206'
out.mkdir(exist_ok=False)
report=json.loads((root/'records/BUILD_REPORT.json').read_text())
result={'at_utc':datetime.now(timezone.utc).isoformat(),
        'method':'Compare all page pixels with the preserved complete editions at 1.0x grayscale. Render every changed contents page and the final contents page at 1.5x for actual visual inspection.',
        'visual_status':'pending actual root inspection of these contacts',
        'editions':{}}
for name in ['TOME','TOME_WITH_HIS_TEXT']:
    checks=report[name]
    assert not checks['horizontal_overflows_above_2pt']
    assert not checks['vertical_overflows']
    assert not checks['missing_characters']
    assert not checks['unresolved_references']
    oldpdf=oldroot/(name+'.pdf');newpdf=root/(name+'.pdf')
    old=fitz.open(oldpdf);new=fitz.open(newpdf)
    assert len(old)==len(new),(name,len(old),len(new))
    main=next(i for i,p in enumerate(new) if p.get_label()=='1')
    contents=next(i for i,p in enumerate(new) if p.get_text().strip().startswith('Contents'))
    toc=set(range(contents,main))
    comparisons=[];changed=[]
    for i,(before,after) in enumerate(zip(old,new)):
        assert before.get_label()==after.get_label()
        a=before.get_pixmap(matrix=fitz.Matrix(1,1),colorspace=fitz.csGRAY,alpha=False)
        b=after.get_pixmap(matrix=fitz.Matrix(1,1),colorspace=fitz.csGRAY,alpha=False)
        ha=hashlib.sha256(a.samples).hexdigest();hb=hashlib.sha256(b.samples).hexdigest()
        if ha!=hb:changed.append(i+1)
        comparisons.append({'physical_page':i+1,'printed_page':after.get_label(),
                            'old_pixel_sha256':ha,'new_pixel_sha256':hb,'equal':ha==hb})
    assert all(p-1 in toc for p in changed),changed
    contacts=[]
    selected=sorted(toc)
    for off in range(0,len(selected),6):
        group=selected[off:off+6]
        contact=Image.new('L',(1264,914*((len(group)+1)//2)),215)
        for j,i in enumerate(group):
            page=new[i]
            pix=page.get_pixmap(matrix=fitz.Matrix(1.5,1.5),colorspace=fitz.csGRAY,alpha=False)
            im=Image.frombytes('L',(pix.width,pix.height),pix.samples)
            im.thumbnail((612,882))
            tile=Image.new('L',(632,914),255)
            tile.paste(im,((632-im.width)//2,26))
            ImageDraw.Draw(tile).text((12,8),f'{name}: physical {i+1}; printed {page.get_label()}',fill=0)
            contact.paste(tile,((j%2)*632,(j//2)*914))
        p=out/f'{name}_contents_{off//6+1:02d}.png'
        contact.save(p,optimize=True)
        contacts.append({'path':str(p.relative_to(root)),'physical_pages':[i+1 for i in group],
                         'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
    result['editions'][name]={
        'page_count':len(new),'pdf_sha256':hashlib.sha256(newpdf.read_bytes()).hexdigest(),
        'old_pdf_sha256':hashlib.sha256(oldpdf.read_bytes()).hexdigest(),
        'aux_sha256':hashlib.sha256((root/(name+'.aux')).read_bytes()).hexdigest(),
        'log_sha256':hashlib.sha256((root/(name+'.log')).read_bytes()).hexdigest(),
        'contents_physical_pages':[i+1 for i in selected],
        'changed_physical_pages':changed,'unchanged_pages':len(new)-len(changed),
        'all_noncontents_pages_pixel_identical':True,
        'page_comparisons':comparisons,'contacts':contacts,'mechanical_checks':checks}
    print(json.dumps({'edition':name,'page_count':len(new),'changed_physical_pages':changed,
                      'all_noncontents_pages_pixel_identical':True}),flush=True)
(out/'RENDER_AND_COMPARISON_RECEIPT.json').write_text(json.dumps(result,indent=2)+'\n')
