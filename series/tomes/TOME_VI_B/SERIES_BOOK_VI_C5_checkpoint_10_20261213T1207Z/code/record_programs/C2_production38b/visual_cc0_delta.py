"""Compare the two reviews and render only changed high-resolution samples to disk."""
import concurrent.futures, hashlib, json, subprocess, sys
from pathlib import Path
import fitz
new = Path(__file__).resolve().parent
old = new.parent / 'C2_production38'
def digest(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
def validate(d):
    m=json.loads((d/'TOME.json').read_text())
    assert digest(d/'TOME.pdf') == m['sha256']
    assert m['pages']==1827 and not any(m[k] for k in ('overfull','bad_log','missing_labels','no_text','violations'))
    assert {x['file'] for x in m['images']}=={p.name for p in d.glob('TOME-*.jpg')}
    assert [i for x in m['images'] if 'sample' not in x for i in range(x['start'],x['end']+1)] == list(range(1,1828))
    assert all(x['sha256']==digest(d/x['file']) for x in m['images'])
    return m
def render(p):
    n=int(p.stem.split('-')[-1])
    data=subprocess.check_output(['pdftoppm','-f',str(n),'-l',str(n),'-r','108','-png','-singlefile',str(new/'TOME.pdf')])
    if data==p.read_bytes():
        return (n,False,digest(p))
    if '--verify' in sys.argv:
        assert (new/p.name).read_bytes()==data
    else:
        (new/p.name).write_bytes(data)
    return (n,True,hashlib.sha256(data).hexdigest())
def main():
    a,b=validate(old),validate(new)
    assert [x['file'] for x in a['images']]==[x['file'] for x in b['images']]
    delta=[v['file'] for u,v in zip(a['images'],b['images']) if u!=v]
    with fitz.open(old/'TOME.pdf') as x, fitz.open(new/'TOME.pdf') as y:
        assert len(x)==len(y)==1827
        changes=[i+1 for i in range(1827) if x[i].read_contents()!=y[i].read_contents()]
        text_changes=[i for i in changes if x[i-1].get_text()!=y[i-1].get_text()]
    print('Changed jpeg sheets',delta,'Changed page streams',len(changes),changes[:30],'Text changes among those pages',text_changes[:30],flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        pics=list(pool.map(render,sorted(old.glob('TOME-sample-*.png'))))
    print(len(pics),'samples. Changed', [s for s in pics if s[1]])
    assert delta==['TOME-all-1681-1827.jpg'] and changes==[1772] and text_changes==[1772]
    assert len(pics)==26 and [i for i,changed,_ in pics if changed]==[1772]
    zoom=new/'TOME-recheck-1772.png'
    data=subprocess.check_output(['pdftoppm','-f','1772','-l','1772','-r','180','-png','-singlefile',str(new/'TOME.pdf')])
    if '--verify' not in sys.argv:
        zoom.write_bytes(data)
    if '--verify' in sys.argv:
        assert zoom.read_bytes()==data
        record=(new/'VISUAL_CC0.md').read_text()
        assert digest(zoom) in record
        assert b['sha256'] in record and a['sha256'] in record
        assert all(x['sha256'] in record for x in b['images'])
        assert all(h in record for i,d,h in pics)
        print('All new digests recorded.')
if __name__=='__main__':
    main()
