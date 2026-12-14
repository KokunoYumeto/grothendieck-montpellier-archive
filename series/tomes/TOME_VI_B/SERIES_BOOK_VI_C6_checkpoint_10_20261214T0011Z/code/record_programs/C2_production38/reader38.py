"""Verify the long edition's manifests, render selected pages and prepare review tables."""
from pathlib import Path
from datetime import datetime,timezone
import fitz,hashlib,json,re,sys
base=Path(__file__).resolve().parent
stem='TOME_WITH_HIS_TEXT'
def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
def table(header, rows):
    return '\n'.join(['| '+' | '.join(header)+' |','|'+'---|'*len(header)]+['| '+' | '.join(map(str,row))+' |' for row in rows])
meta=json.loads((base/(stem+'.json')).read_text())
p=base/meta['file']
assert sha(p)==meta['sha256']
doc=fitz.open(p)
assert len(doc)==meta['pages']
sheets=[]; details=set(); overall=[]
for item in meta['images']:
    f=base/item['file']
    assert sha(f)==item['sha256']
    if 'sample' in item:
        pages=', '.join(map(str,item['sample']))
        details.update(item['sample'])
    else:
        pages=str(item['start'])+'–'+str(item['end'])
        overall.extend(range(item['start'],item['end']+1))
    sheets.append((f.name,pages,item['sha256']))
assert set(f.name for f in base.glob(stem+'-*.jpg')) == set(r[0] for r in sheets)
assert overall==list(range(1,len(doc)+1))
labels={}
for k,n,pg in re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{(\d+)\}',(base/(stem+'.aux')).read_text()):
    if k.startswith('par:c006') or ':xiv-' in k or k in ('chap:xiv','thm:xiii-countable','par:xiii-zero','par:xiii-additive'):
        labels[k]=(n,int(pg))
start=next(v for k,v in meta['end_chapters'] if 'square' in k.lower())
finish=next(v for k,v in meta['end_chapters'] if k=='Notation')
offset=start-labels['chap:xiv'][1]
assert finish>start
results=[n for k,(n,pg) in labels.items() if ':xiv-' in k and k.split(':')[0] in ('thm','prop','ce','cor','lem')]
assert results==['37.'+str(i+1) for i in range(len(results))]
focus={pg+offset for k,(n,pg) in labels.items() if k.startswith('par:c006')}
assert focus
focus.update(labels['par:c006-'+x][1]+offset+1 for x in ('components','constant','endpoints'))
pages=sorted(set(range(labels['thm:xiii-countable'][1]+offset,finish+1)) | focus | {len(doc)})
if '--add' in sys.argv:
    pages=sorted(set(pages)|{int(x) for x in sys.argv[sys.argv.index('--add')+1:]})
renders=[]
for k in pages:
    q=doc[k-1]
    label=', '.join(key for key,(n,pg) in labels.items() if pg==k-offset)
    if not label: label='Chapter 37 continuation' if start<=k<finish else 'Chapter 36 continuation' if max(focus)<k<start else 'C2_006 continuation' if k<=max(focus) else 'Notation' if k==finish else 'Last page' if k==len(doc) else 'Additional sample'
    name=stem+'-view-%04d.png'%k
    file=base/name
    mat=fitz.Matrix(990/q.rect.height,990/q.rect.height)
    rendered=q.get_pixmap(matrix=mat,colorspace=fitz.csRGB,alpha=False).tobytes('png')
    digest=hashlib.sha256(rendered).hexdigest()
    if '--render' in sys.argv:
        file.write_bytes(rendered)
    assert sha(file)==digest
    renders.append([k,k-offset,label,digest])
print('Summary:',{key:meta[key] for key in ('file','sha256','pages','lines','num_labels','overfull','bad_log','missing_labels','no_text','violations')})
print('chapter37',start,finish-1,'offset',offset,'results',results)
print('Sheets',len(sheets),'detail',len(details),'extra',len(renders),'all above thumbnail',len(set(pages)|details),'overview only',len(doc)-len(set(pages)|details))
print('C2_006',sorted(focus))
print('Renders',pages)
if '--receipt' in sys.argv:
    target=base/'VISUAL_READER.md'
    intro=target.read_text().split('\n## Verified images\n')[0]
    stamp=datetime.now(timezone.utc).isoformat()
    appendix='\n## Verified images\n\nPDF and sheet checks repeated '+stamp+'.\n\n'+table(['Sheet','File pages','SHA-256'],sheets)
    appendix+='\n\n### Individual renders\n\nThe files are named TOME_WITH_HIS_TEXT-view-####.png, with the four-digit file page in place of the number signs. Rendered by PyMuPDF at nominal height 990 pixels in RGB. The integer pixel dimensions are rounded up by the renderer.\n\n'
    appendix+=table(['File page','Printed page','Locator','SHA-256'],renders)+'\n'
    target.write_text(intro.rstrip()+'\n'+appendix)
