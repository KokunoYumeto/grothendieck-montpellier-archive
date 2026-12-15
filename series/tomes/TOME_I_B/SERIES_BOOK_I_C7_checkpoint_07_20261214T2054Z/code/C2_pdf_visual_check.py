"""Measure every rendered page and make page sheets for actual visual review."""
from pathlib import Path
from PIL import Image,ImageDraw
import fitz,hashlib,json,collections
B=Path(__file__).resolve().parents[1]
OUT=Path('/tmp/series_book_i_c2/visual_B')
OUT.mkdir(exist_ok=True)
docs={n:fitz.open(B/(n+'.pdf')) for n in ['TOME','TOME_WITH_HIS_TEXT']}
hashes={};geometry={}
for name,doc in docs.items():
    hashes[name]=[];bad=[];left_bad=[];ends=[]
    for i,page in enumerate(doc):
        pix=page.get_pixmap(matrix=fitz.Matrix(1,1),alpha=False)
        hashes[name].append(hashlib.sha256(pix.samples).hexdigest())
        pix.save(OUT/(name+f'_{i+1:03}.png'))
        edge=page.rect.width-28*72/25.4
        for b in page.get_text('dict')['blocks']:
            for line in b.get('lines',[]):
                ends.append(round(line['bbox'][2],1))
                if line['bbox'][2]>edge+4:
                    bad.append({'pdf_page':i+1,'right_end':line['bbox'][2],'edge':edge,'text':''.join(s['text'] for s in line['spans'])})
                if line['bbox'][0]<28*72/25.4-4:
                    left_bad.append({'pdf_page':i+1,'left_end':line['bbox'][0],'text':''.join(s['text'] for s in line['spans'])})
    geometry[name]={'pages':len(doc),'modal_right_edges':collections.Counter(ends).most_common(10),'lines_over_edge_plus_4pt':bad,
      'lines_left_of_edge_minus_4pt':left_bad,
      'pdf_sha256':hashlib.sha256((B/(name+'.pdf')).read_bytes()).hexdigest()}
changed=[i+1 for i,(a,b) in enumerate(zip(hashes['TOME'],hashes['TOME_WITH_HIS_TEXT'])) if a!=b]
for start in range(0,len(docs['TOME']),4):
    pages=[Image.open(OUT/f'TOME_{i+1:03}.png').convert('RGB') for i in range(start,min(start+4,len(docs['TOME'])))]
    w,h=pages[0].size;sheet=Image.new('RGB',(2*w,2*(h+24)), '#e3e3e3');draw=ImageDraw.Draw(sheet)
    for j,page in enumerate(pages):
        x=(j%2)*w;y=(j//2)*(h+24);draw.text((x+8,y+5),f'PDF page {start+j+1}',fill='black');sheet.paste(page,(x,y+24))
    sheet.save(OUT/f'sheet_{start//4+1:02}.png')
(B/'records/C2_INTEGRATION/PDF_VISUAL_GEOMETRY.json').write_text(json.dumps({'editions':geometry,'render_sha256':hashes,
 'reader_edition_pages_differing_from_main':changed,'render_scale':1,'images_outside_deliverable':str(OUT),
 'visual_review_record':'VISUAL_REVIEW.md records pages actually inspected; rendering alone is not visual review.'},indent=2)+'\n')
print('Rendered pages',sum(len(x) for x in docs.values()),'reader differences',changed)
