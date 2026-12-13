"""Verify the revised short edition layout receipt and reproduce the new renders."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import sys,hashlib,json,subprocess,fitz
root = Path(__file__).resolve().parent
old = root.parent/'C2_production46'
def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
a,b=[json.loads((d/'TOME.json').read_text()) for d in [old,root]]
for doc,d in [(a,old),(b,root)]:
    assert sha(d/'TOME.pdf')==doc['sha256']
    assert all(not doc[k] for k in ['bad_log','missing_labels','violations','overfull','no_text'])
    assert doc['maximum_end']<doc['edge']+4
    assert sorted(x['file'] for x in doc['images'])==sorted(x.name for x in d.glob('TOME-*.jpg'))
    assert [i for x in doc['images'] if 'sample' not in x for i in range(x['start'],x['end']+1)]==list(range(1,doc['pages']+1))
    assert all(x['sha256']==sha(d/x['file']) for x in doc['images'])
assert a['pages']==b['pages']==1945
with fitz.open(old/'TOME.pdf') as u,fitz.open(root/'TOME.pdf') as v:
    assert len(u)==len(v)==1945
    changed=[i+1 for i in range(len(u)) if u[i].read_contents()!=v[i].read_contents()]
    assert changed==[68]+list(range(1892,1900))
    for i,num,suffix in [(1892,'573.11','300307'),(1895,'573.13','300309'),(1899,'573.14','300320')]:
        p=v[i-1]
        l,=[x for x in p.get_links() if x.get('uri','').endswith('0573/index.html#e-sa32-c-sa32-'+suffix)]
        assert num in p.get_textbox(l['from']+(-2,-2,2,2))
    for i,label in [(1890,'45.1'),(1892,'45.2'),(1893,'45.3'),(1895,'45.4'),(1897,'45.5'),(1898,'45.6'),(1899,'45.7')]:
        assert label in v[i-1].get_text()
def filename(i):return root/f'TOME-sample-{i:04d}.png'
def render(i):
    subprocess.run(['pdftoppm','-f',str(i),'-l',str(i),'-r','108','-singlefile','-png',str(root/'TOME.pdf'),str(filename(i).with_suffix(''))],check=True)
if '--verify' not in sys.argv and '--table' not in sys.argv:
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(render,changed))
rows=[]
def row(f,title):
    x,y=sha(old/f) if (old/f).is_file() else '—',sha(root/f)
    rows.append(f'| {f} | {title} | {x} | {y if x!=y else "identical"} |')
for f in ['TOME.pdf','TOME.aux','TOME.log','TOME.json','TOME.edges.tsv','TOME.labels.tsv','TOME.bbl','visual_delta_cc0.py']:
    row(f,'build or review')
for x,y in zip(a['images'],b['images']):
    z=x['file']
    assert all(x[k]==y[k] for k in x if k!='sha256')
    if x!=y:print(z)
    row(z,', '.join(map(str,x['sample'])) if 'sample' in x else f"{x['start']}–{x['end']}")
for i in changed:
    f=filename(i).name
    assert sha(old/f)!=sha(root/f)
    row(f,str(i))
if '--table' in sys.argv:
    with (root/'VISUAL_CC0.md').open('a') as f:
        print('\n| File | Physical page(s) or role | Pass 80 SHA-256 | Pass 82 SHA-256 |\n|---|---|---|---|',file=f)
        print(*rows,sep='\n',file=f)
if '--verify' in sys.argv:
    assert all(x in (root/'VISUAL_CC0.md').read_text() for x in rows)
    print('Delta hashes and changed page list verified')
print(changed)
