#!/usr/bin/env python3
"""Compare checkpoint10 page renderings and render checkpoint11's changed pages."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,subprocess,zipfile
import fitz
from PIL import Image
R=Path(__file__).resolve().parents[1]
OUT=R/'records/layout/ch03_checkpoint11'
assert not OUT.exists()
OUT.mkdir(parents=True)
archive=R.parent/'TOME_II_B_checkpoint_10.zip'
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='91714c41fc1a4eb749eab6c634c53205e7a2b2fe9ba83dd0a452f0acab94a9aa'
oldreview=json.loads((R/'records/layout/ch03_checkpoint10/VISUAL_REVIEW.json').read_text())
results=[]
with zipfile.ZipFile(archive) as z:
 for name in ['TOME','TOME_WITH_HIS_TEXT']:
    members=[m for m in z.namelist() if m.endswith('/'+name+'.pdf') or m==name+'.pdf']
    assert len(members)==1
    oldbytes=z.read(members[0]);old=fitz.open(stream=oldbytes,filetype='pdf')
    path=R/(name+'.pdf');new=fitz.open(path)
    assert len(old)==len(new)
    changed=[];same=[]
    for i in range(len(new)):
        oldpix=old[i].get_pixmap(matrix=fitz.Matrix(1,1),alpha=False)
        newpix=new[i].get_pixmap(matrix=fitz.Matrix(1,1),alpha=False)
        a=hashlib.sha256(oldpix.samples).hexdigest();b=hashlib.sha256(newpix.samples).hexdigest()
        if a==b:same.append(i+1)
        else:changed.append(i+1)
    spread=[1,10,40,80,120,160,190,len(new)]
    overflows=[228] if name=='TOME' else [123,232]
    pages=sorted(set(changed+spread+overflows))
    output=OUT/name
    run=subprocess.run(['python',str(R/'code/render_review.py'),str(path),'--pages',','.join(map(str,pages)),'--output',str(output)],check=True,capture_output=True,text=True)
    rendered=json.loads(run.stdout)
    sheet=Image.open(output/(name+'_contact.png'))
    parts=[]
    for n,y in enumerate(range(0,sheet.height,1575),1):
        p=output/(name+f'_contact_part{n}.png')
        sheet.crop((0,y,sheet.width,min(y+1575,sheet.height))).save(p)
        parts.append(str(p.relative_to(R)))
    earlier=next(v for v in oldreview['pdfs'] if v['pdf']==name+'.pdf')
    assert earlier['sha256']==hashlib.sha256(oldbytes).hexdigest()
    results.append({'edition':name,'new_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'old_sha256':earlier['sha256'],'pages':len(new),'pixel_comparison':'Full RGB page raster at 72dpi; exact byte hashes, same renderer','changed_pages':changed,'unchanged_pages':same,'prior_inspected_pages_unchanged':[p for p in earlier['visually_inspected_physical_pages'] if p in same],'new_rendered_pages':pages,'contact_parts':parts,'render_receipt':str((output/(name+'_render.json')).relative_to(R))})
record={'at_utc':datetime.now(timezone.utc).isoformat(),'actor':'/root; TOME_II_B','prior_visual_review':'records/layout/ch03_checkpoint10/VISUAL_REVIEW.json','results':results,'visual_review':'Pending actual inspection of the newly rendered contact parts and overflow pages.'}
(OUT/'PAGE_COMPARISON.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'at_utc':record['at_utc'],'results':[{k:v for k,v in q.items() if k not in ['unchanged_pages','prior_inspected_pages_unchanged']}for q in results]},indent=2))

