"""Verify the amended long edition against the visual record from production38."""
import fitz,hashlib,json,sys,re
from pathlib import Path
from datetime import datetime,timezone
here=Path(__file__).resolve().parent
prior=here.parent/'C2_production38'
name='TOME_WITH_HIS_TEXT'
def sha(x): return hashlib.sha256(x).hexdigest()
def check(d):
    m=json.loads((d/(name+'.json')).read_text())
    assert m['sha256']==sha((d/m['file']).read_bytes())
    doc=fitz.open(d/m['file'])
    assert len(doc)==m['pages']
    seen=set()
    for row in m['images']:
        assert sha((d/row['file']).read_bytes())==row['sha256']
        seen.add(row['file'])
    assert seen=={p.name for p in d.glob(name+'-*.jpg')}
    return m,doc
a,u=check(prior)
b,v=check(here)
assert len(u)==len(v)==1848 and a['end_chapters']==b['end_chapters']
assert len(a['images'])==len(b['images'])==15
rows=[]
for x,y in zip(a['images'],b['images']):
    assert {k:z for k,z in x.items() if k!='sha256'}=={k:z for k,z in y.items() if k!='sha256'}
    pages=', '.join(str(k) for k in y['sample']) if 'sample' in y else str(y['start'])+'–'+str(y['end'])
    rows.append([x['file'],pages,y['sha256'],'identical' if x['sha256']==y['sha256'] else 'changed'])
changes=[r[0] for r in rows if r[-1]=='changed']
print('Changed sheets',changes)
print('Production', {k:z for k,z in b.items() if k not in ('images','end_chapters')})
content=[i+1 for i in range(len(v)) if u[i].read_contents()!=v[i].read_contents()]
print('Drawing streams differing',content[:48],len(content))
prior_receipt=(prior/'VISUAL_READER.md').read_text()
diff=[]
renders=[]
def png(q,h):
    m=fitz.Matrix(h/q.rect.height,h/q.rect.height)
    return q.get_pixmap(matrix=m,colorspace=fitz.csRGB,alpha=False).tobytes('png')
for p in sorted(prior.glob(name+'-view-*.png')):
    i=int(p.stem.split('-')[-1])
    digest=sha(p.read_bytes())
    assert digest in prior_receipt
    if digest!=sha(png(v[i-1],990)): diff.append(i)
print('Prior individual PNGs differing',diff)
for i in sorted(set(diff+[1794])):
    page=v[i-1]
    new=png(page,1640)
    fn=name+'-high-%04d.png'%i
    dest=here/fn
    if '--render' in sys.argv: dest.write_bytes(new)
    assert dest.read_bytes()==new
    renders.append([fn,i,sha(new),'new'])
    print('New',renders[-1])
if '--receipt' in sys.argv:
    md=here/'VISUAL_READER.md'
    intro=md.read_text().split('\n## Checksums')[0].rstrip()
    info='\n\n## Checksums\n\nVerified '+datetime.now(timezone.utc).isoformat()+'.\n\n'
    info+='Prior PDF SHA-256 '+a['sha256']+'.\n\nFinal PDF SHA-256 '+b['sha256']+'.\n\n'
    info+='| Image | File positions | SHA-256 | Difference from 38 |\n|---|---|---|---|\n'
    info+=''.join('| '+' | '.join(map(str,r))+' |\n' for r in rows+renders)
    md.write_text(intro+info)
