"""Render exact final checkpoint12 samples; inspection is a separate action."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, subprocess, unicodedata
import fitz
from PIL import Image

R=Path(__file__).resolve().parents[1]
OUT=R/'records/layout/ch03_checkpoint12'
assert not OUT.exists()
OUT.mkdir(parents=True)
results=[]
for name in ['TOME','TOME_WITH_HIS_TEXT']:
    pdf=R/(name+'.pdf'); doc=fitz.open(pdf)
    texts=[' '.join(unicodedata.normalize('NFKC',p.get_text()).split()) for p in doc]
    def hit(needle):
        found=[i+1 for i,t in enumerate(texts) if needle in t]
        assert found, needle
        return max(found)
    saturation=hit('Saturation at every endomorphism field')
    end=hit('Extent of the conclusion')
    trace=hit('Balanced correspondences and generic traces')
    passages=[i+1 for i,t in enumerate(texts) if 'Grothendieck, Montpellier archive' in t]
    findings=[i+1 for i,t in enumerate(texts) if any(s in t for s in [
       'Full Clifford saturation.', 'A balanced trace does not isolate',
       'A second construction of the surface cover', 'New findings'])]
    if name=='TOME':
        pages=set([1,40,80,120,160,190,len(doc)])
        pages.update(range(saturation,end+2))
        pages.update(range(trace,trace+3))
        for n in findings:pages.update([n,n+1])
    else:
        pages=set([1,80,120,160,190,saturation,saturation+10,end,trace,trace+1,len(doc)-1,len(doc)])
        for n in passages+findings:pages.update([n,n+1])
    pages=sorted(n for n in pages if 1<=n<=len(doc))
    directory=OUT/name
    result=subprocess.run(['python',str(R/'code/render_review.py'),str(pdf),
       '--pages',','.join(map(str,pages)),'--output',str(directory)],check=True,text=True,capture_output=True)
    rr=json.loads(result.stdout)
    sheet=Image.open(directory/(name+'_contact.png')); parts=[]
    for k,y in enumerate(range(0,sheet.height,1575),1):
        p=directory/(name+f'_contact_part{k}.png')
        sheet.crop((0,y,sheet.width,min(y+1575,sheet.height))).save(p)
        parts.append(str(p.relative_to(R)))
    results.append({'edition':name,'sha256':rr['sha256'],'pages':len(doc),
       'new_rendered_pages':pages,'contact_parts':parts,
       'all_passage_starts':passages,'saturation_start':saturation,
       'geometric_extent':end,'trace_correction':trace,'finding_hits':findings})
record={'rendered_utc':datetime.now(timezone.utc).isoformat(),'results':results,
        'visual_review':'pending actual viewing'}
(OUT/'PAGE_COMPARISON.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
