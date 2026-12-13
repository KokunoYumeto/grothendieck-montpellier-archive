"""Render the full new section, all reflowed pages, and a whole-book sample."""
from pathlib import Path
import datetime,hashlib,json,re,unicodedata
import fitz
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]
D=R/'records/layout/ch04_quaternionic_public_v1_20261206'
assert not D.exists()
D.mkdir(parents=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def norm(s):return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s).lower())
report={'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'Rendered, not yet visually inspected','editions':{}}
needles=['Balanced diagrams and algebraic coefficients','Including the intersection factor','Let A be a subspace of a nondegenerate Hermitian space']
for stem in ('TOME','TOME_WITH_HIS_TEXT'):
    pdf=R/(stem+'.pdf');doc=fitz.open(pdf);aux=(R/(stem+'.aux')).read_text()
    def phys(label):
        m=re.search(r'\\newlabel\{'+re.escape(label)+r'\}\{\{[^{}]*\}\{([^{}]*)\}',aux);assert m,label
        a=[i+1 for i,p in enumerate(doc) if p.get_label()==m.group(1)];assert len(a)==1
        return a[0]
    begin=phys('sec:ch04-quaternionic-cones')
    # The next section starts exactly after the new apolar proof.
    text=[norm(p.get_text()) for p in doc]
    axes=[i+1 for i,t in enumerate(text) if norm('Prescribed axes and their algebraic middle summand') in t and i+1>begin]
    assert axes
    end=min(axes)
    selected=set(range(begin,end+1))
    selected.update([1,3,9,50,100,150,200,250,300,350,len(doc)-1,len(doc)])
    matches={}
    for needle in needles:
        hit=[i+1 for i,t in enumerate(text) if norm(needle) in t and i+1>=begin]
        assert hit,needle
        selected.update(hit);matches[needle]=hit
    selected=sorted(selected);contacts=[]
    for start in range(0,len(selected),6):
        group=selected[start:start+6]
        canvas=Image.new('L',(1264,914*((len(group)+1)//2)),215)
        for j,pg in enumerate(group):
            p=doc[pg-1];pix=p.get_pixmap(matrix=fitz.Matrix(1.5,1.5),colorspace=fitz.csGRAY,alpha=False)
            im=Image.frombytes('L',(pix.width,pix.height),pix.samples);im.thumbnail((612,882))
            tile=Image.new('L',(632,914),255);tile.paste(im,((632-im.width)//2,26))
            ImageDraw.Draw(tile).text((12,8),f'{stem}: physical {pg}; printed {p.get_label()}',fill=0)
            canvas.paste(tile,((j%2)*632,(j//2)*914))
        p=D/f'{stem}_{start//6+1:02d}.png'
        canvas.quantize(colors=4,dither=Image.Dither.NONE).save(p,optimize=True)
        contacts.append({'path':str(p.relative_to(R)),'physical_pages':group,'bytes':p.stat().st_size,'sha256':sha(p)})
    report['editions'][stem]={'pdf_sha256':sha(pdf),'pages':len(doc),'new_section_physical_range':[begin,end],'selected_pages':selected,'needle_matches':matches,'contacts':contacts}
report['completed_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
(D/'RENDER_RECEIPT.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({stem:{'pages':d['pages'],'selected':len(d['selected_pages']),'contacts':len(d['contacts']),'png_bytes':sum(r['bytes'] for r in d['contacts'])} for stem,d in report['editions'].items()},indent=2))
