"""Render the final current surface expansion and affected dual-edition pages."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib, json, subprocess, unicodedata
import fitz
from PIL import Image

R=Path(__file__).resolve().parents[1]
OUT=R/'records/layout/ch03_checkpoint15';assert not OUT.exists();OUT.mkdir(parents=True)
report=json.loads((R/'records/BUILD_REPORT.json').read_text())
allrows=[]
for name in ['TOME','TOME_WITH_HIS_TEXT']:
    assert not report[name]['horizontal_overflows_above_2pt']
    assert not report[name]['vertical_overflows']
    assert not report[name]['missing_characters']
    assert not report[name]['unresolved_references']
    pdf=R/(name+'.pdf');doc=fitz.open(pdf)
    text=[' '.join(unicodedata.normalize('NFKC',p.get_text()).split()) for p in doc]
    def hit(needle):
        hits=[i+1 for i,t in enumerate(text) if needle in t];assert hits,needle
        return max(hits)
    start=hit('Status of the global assertions')
    end=hit('The integral Albanese conclusion makes')
    # Exact content searches locate paragraphs affected by earlier overflows.
    overflow_needles=['changes of strict representative',
        'It annihilates', 'When κ', 'The Albanese map is surjective',
        'The normalization can be read from the ordered',
        'The two explicit degrees','over its generic point removes']
    overflow_pages=[]
    for needle in overflow_needles:
        found=[i+1 for i,t in enumerate(text) if needle in t]
        assert found,needle
        overflow_pages.extend(found)
    positivity=hit('case of positivity is needed here.')
    findings=[i+1 for i,t in enumerate(text) if 'Surface constructions and the remaining global verification' in t]
    passages=[i+1 for i,t in enumerate(text) if 'Grothendieck, Montpellier archive' in t]
    pages=set(range(start,end+2))
    pages.update(overflow_pages)
    pages.update([1,40,80,120,160,200,positivity,positivity+1,len(doc)-3,len(doc)-2,len(doc)-1,len(doc)])
    for n in findings:pages.update([n,n+1,n+2])
    if name=='TOME_WITH_HIS_TEXT':
        for n in passages:pages.update([n,n+1])
    pages=sorted(n for n in pages if 1<=n<=len(doc))
    directory=OUT/name
    run=subprocess.run(['python',str(R/'code/render_review.py'),str(pdf),
       '--pages',','.join(map(str,pages)),'--output',str(directory)],check=True,text=True,capture_output=True)
    rr=json.loads(run.stdout)
    sheet=Image.open(directory/(name+'_contact.png'));parts=[]
    for k,y in enumerate(range(0,sheet.height,1575),1):
        p=directory/(name+f'_contact_part{k}.png')
        sheet.crop((0,y,sheet.width,min(y+1575,sheet.height))).save(p)
        parts.append(str(p.relative_to(R)))
    allrows.append({'edition':name,'sha256':rr['sha256'],'pages':len(doc),
       'rendered_pages':pages,'surface_start':start,'surface_end':end,
       'previous_overflow_pages':sorted(set(overflow_pages)),
       'positivity_page':positivity,'finding_pages':findings,
       'passage_starts':passages,'contact_parts':parts})
out={'rendered_utc':datetime.now(timezone.utc).isoformat(),'results':allrows,
     'inspection':'pending actual model viewing; rendering itself is not a visual review'}
(OUT/'PAGE_COMPARISON.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
