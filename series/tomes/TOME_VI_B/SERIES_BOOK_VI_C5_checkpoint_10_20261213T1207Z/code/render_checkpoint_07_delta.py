"""Render the complete twelve-statement delta of the two final editions."""
from pathlib import Path
import hashlib, json, re
import fitz
from PIL import Image, ImageDraw

b = Path(__file__).resolve().parents[1]
out = Path('/tmp/SERIES_BOOK_VI/preview_checkpoint_07')
out.mkdir(exist_ok=True)
audit = json.loads((b/'build/BUILD_AUDIT.json').read_text())
assert audit['build_success'] and audit['typesetting_log_gate']
result = {}
for stem in ['TOME', 'TOME_WITH_HIS_TEXT']:
    pdf = b/(stem+'.pdf')
    sha = hashlib.sha256(pdf.read_bytes()).hexdigest()
    assert sha == audit['final'][stem]['pdf_sha256']
    doc = fitz.open(pdf)
    hits = {}
    for i,p in enumerate(doc):
        t = p.get_text()
        if '2.7 Adjunction strings for finite ordinal diagrams' in t and 'Theorem 2.16' in t:
            hits['adjoints'] = i+1
        if '3 Interval generators and their obstructions' in t and 'Conventions and the elementary' in t:
            hits['chapter3'] = i+1
        if 'Proposition 4.14' in t and 'Higher connecting maps' in t:
            hits['transport'] = i+1
        if '5 Levy' in t and 'Connective closure and Levy' in t:
            hits['chapter5'] = i+1
        if 'Lemma 5.37' in t and 'Reconstruction from the zero space' in t:
            hits['reconstruction'] = i+1
        if 'Bibliography' in t and '[1]' in t and i > 100:
            hits.setdefault('bibliography', i+1)
    # Exact labels have a stable physical offset, read from PDF page labels.
    aux=(b/(stem+'.aux')).read_text()
    def printed(label):
        return int(re.search(r'\\newlabel\{'+re.escape(label)+r'\}\{\{[^}]*\}\{(\d+)\}',aux).group(1))
    def physical(n):
        matches=[i+1 for i,p in enumerate(doc) if p.get_label()==str(n)]
        if len(matches)==1:return matches[0]
        return n+9
    starts=[physical(printed(x)) for x in ['prop:editorial-ordered-categories','lem:comma-precomposition-adjunction','prop:hspace-desuspends-nullification-test']]
    # The following chapter and bibliography delimit the complete new proofs.
    chapter3=int(re.search(r'\\contentsline \{chapter\}\{\\numberline \{3\}.*?\}\{(\d+)\}',aux).group(1))
    chapter5=int(re.search(r'\\contentsline \{chapter\}\{\\numberline \{5\}.*?\}\{(\d+)\}',aux).group(1))
    bib=next(i+1 for i,p in enumerate(doc) if i+1>starts[2] and p.get_text().lstrip().startswith('Bibliography'))
    ranges=[list(range(starts[0],physical(chapter3))),list(range(starts[1],physical(chapter5))),list(range(starts[2],bib))]
    pages=sorted(set([4,7,8,9,16,36,56,86]+sum(ranges,[])+[bib]))
    sheets=[]
    for j in range(0,len(pages),4):
        group=pages[j:j+4]
        thumbs=[]
        for n in group:
            pix=doc[n-1].get_pixmap(matrix=fitz.Matrix(1.45,1.45),alpha=False)
            im=Image.frombytes('RGB',[pix.width,pix.height],pix.samples)
            im.thumbnail((920,1230))
            thumbs.append((n,im))
        canvas=Image.new('RGB',(1880,1290*((len(group)+1)//2)), 'white')
        draw=ImageDraw.Draw(canvas)
        for k,(n,im) in enumerate(thumbs):
            x=20+(k%2)*940;y=40+(k//2)*1290
            draw.text((x,y-25),f'{stem}: physical page {n}',fill='black')
            canvas.paste(im,(x,y))
        path=out/f'{stem}_{j//4+1}.png';canvas.save(path)
        sheets.append(str(path))
    result[stem]={'pdf_sha256':sha,'page_count':len(doc),'physical_pages':pages,'full_delta_page_ranges':ranges,'contact_sheets':sheets}
(out/'RENDERED_PAGES.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
