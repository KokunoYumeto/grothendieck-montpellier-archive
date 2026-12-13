"""Render every new axis page and a spread sample of both complete editions."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,re
import fitz
from PIL import Image,ImageDraw

root=Path(__file__).resolve().parents[1]
out=root/'records/layout/ch04_axes_final_20261206';out.mkdir(exist_ok=False)
report=json.loads((root/'records/BUILD_REPORT.json').read_text())
result={'at_utc':datetime.now(timezone.utc).isoformat(),'visual_status':'pending actual root inspection',
 'method':'Every new prescribed-axis geometry/monodromy/transfer page in both editions, the revised contents and findings, chapter opening, whole-book paired spreads, and bibliography spreads. All previously excessive new-axis boxes fall within the completely rendered axis sections. Complete-edition logs independently pass.',
 'source_sha256':{str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [root/'chapters/04_axes_geometry.tex',root/'chapters/04_axes_monodromy.tex',root/'chapters/04_axes_transfer.tex']},'editions':{}}
for name in ['TOME','TOME_WITH_HIS_TEXT']:
    checks=report[name]
    assert not checks['horizontal_overflows_above_2pt'] and not checks['vertical_overflows'] and not checks['missing_characters'] and not checks['unresolved_references']
    pdf=root/(name+'.pdf');doc=fitz.open(pdf)
    aux=(root/(name+'.aux')).read_text()
    labels={m[1]:(m[2],m[3]) for m in re.finditer(r'\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}',aux)}
    page_index={page.get_label():i+1 for i,page in enumerate(doc)}
    start=page_index[labels['sec:ch04-prescribed-axes'][1]]
    bib=next(i+1 for i,p in enumerate(doc) if p.get_text().strip().startswith('Bibliography'))
    chstart=page_index[labels['ch:standard-conjectures'][1]]
    axis=list(range(start,bib))
    findings=[i+1 for i,p in enumerate(doc) if 'Prescribed algebraic classes in a Lefschetz axis.' in p.get_text()]
    sample={1,2,*range(3,11),*range(chstart,min(chstart+3,len(doc)+1))}
    for p in range(49,len(doc),50):sample.update([p,min(p+1,len(doc))])
    for p in findings:sample.update([max(1,p-1),p,min(p+1,len(doc))])
    for p in [bib,(bib+len(doc))//2,max(bib,len(doc)-1)]:sample.update([p,min(p+1,len(doc))])
    selected=sorted(set(axis)|sample);pages=[];contacts=[]
    for off in range(0,len(selected),6):
        group=selected[off:off+6]
        contact=Image.new('L',(1264,914*((len(group)+1)//2)),215)
        for j,number in enumerate(group):
            page=doc[number-1];pix=page.get_pixmap(matrix=fitz.Matrix(1.5,1.5),colorspace=fitz.csGRAY,alpha=False)
            im=Image.frombytes('L',(pix.width,pix.height),pix.samples)
            pixelhash=hashlib.sha256(pix.samples).hexdigest();im.thumbnail((612,882))
            tile=Image.new('L',(632,914),255);tile.paste(im,((632-im.width)//2,26))
            ImageDraw.Draw(tile).text((12,8),f'{name}: physical {number}; printed {page.get_label()}',fill=0)
            contact.paste(tile,((j%2)*632,(j//2)*914))
            pages.append({'physical_page':number,'printed_page':page.get_label(),'axis_section':number in axis,'full_render_pixel_sha256':pixelhash})
        p=out/f'{name}_contact_{off//6+1:02d}.png';contact.save(p,optimize=True)
        contacts.append({'path':str(p.relative_to(root)),'physical_pages':group,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
    result['editions'][name]={'page_count':len(doc),'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'log_sha256':hashlib.sha256((root/(name+'.log')).read_bytes()).hexdigest(),'axis_physical_pages':axis,'selected_pages':selected,'rendered':pages,'contacts':contacts,'mechanical_checks':checks}
(out/'RENDER_RECEIPT.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({n:{'page_count':v['page_count'],'axis_pages':len(v['axis_physical_pages']),'selected_pages':len(v['selected_pages']),'contacts':v['contacts']} for n,v in result['editions'].items()},indent=2))
