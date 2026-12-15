"""Stream new PDF pages into bounded contact sheets and geometric receipts.

Rendering is not itself visual inspection. The separate observer receipt
records the sheets/pages that were actually opened after this script.
"""
from pathlib import Path
import fitz,hashlib,json,datetime,math,argparse
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument('--output-name',default='visual_current')
args=parser.parse_args()
assert args.output_name.startswith('visual_') and '/' not in args.output_name
O=R/'records/C2_INTEGRATION'/args.output_name;O.mkdir(exist_ok=True)
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
all_results={}
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 p=R/(stem+'.pdf');doc=fitz.open(p);out=O/stem;out.mkdir(exist_ok=True)
 result={'pdf_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'page_count':len(doc),'page_geometry':[],'outside_page_words':[],'body_edge_excesses':[],'placeholder_pages':[],'contact_sheets':[],'rendered_not_yet_observer_reviewed':True}
 cols=3;rows=4;scale=.65;pw=math.ceil(doc[0].rect.width*scale);ph=math.ceil(doc[0].rect.height*scale);gap=12;label=22
 for start in range(0,len(doc),cols*rows):
  sheet=Image.new('RGB',(cols*(pw+gap)+gap,rows*(ph+label+gap)+gap),'#d8d8d8');draw=ImageDraw.Draw(sheet)
  pages=[]
  for offset in range(cols*rows):
   i=start+offset
   if i>=len(doc):break
   page=doc[i];pix=page.get_pixmap(matrix=fitz.Matrix(scale,scale),colorspace=fitz.csRGB,alpha=False)
   pageimg=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
   x=gap+(offset%cols)*(pw+gap);y=gap+(offset//cols)*(ph+label+gap)
   sheet.paste(pageimg,(x,y+label));draw.text((x,y+3),stem+' | PDF page '+str(i+1),fill='black');pages.append(i+1)
   words=page.get_text('words');w=page.rect.width;h=page.rect.height
   if words:
    box=[min(x[0] for x in words),min(x[1] for x in words),max(x[2] for x in words),max(x[3] for x in words)]
   else:box=None
   result['page_geometry'].append({'pdf_page':i+1,'size':[w,h],'word_box':box,'word_count':len(words)})
   for word in words:
    if word[0]<-.5 or word[1]<-.5 or word[2]>w+.5 or word[3]>h+.5:result['outside_page_words'].append({'page':i+1,'box':list(word[:4]),'text':word[4]})
   margin=28/25.4*72
   for block in page.get_text('dict')['blocks']:
    for line in block.get('lines',[]):
     b=line['bbox']
     if b[1]<45 or b[3]>h-55:continue
     excess=max(margin-b[0],b[2]-(w-margin),0)
     if excess>2.5:result['body_edge_excesses'].append({'page':i+1,'excess_pt':excess,'text':''.join(s['text'] for s in line['spans'])[:160],'bbox':list(b)})
   txt=page.get_text()
   if '[?]' in txt or '??' in txt:result['placeholder_pages'].append(i+1)
   del pageimg,pix
  path=out/f'sheet_{start//(cols*rows)+1:02d}.png';sheet.save(path)
  result['contact_sheets'].append({'path':str(path.relative_to(R)),'pages':pages,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
  del sheet
 all_results[stem]=result
(O/'GEOMETRY_AND_RENDER_RECEIPT.json').write_text(json.dumps({'at':NOW,'scale':.65,'all_pages_streamed':True,'per_sheet_max_pages':12,'results':all_results},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:{'pages':v['page_count'],'pdf_sha256':v['pdf_sha256'],'sheets':len(v['contact_sheets']),'outside_page_words':len(v['outside_page_words']),'body_edge_excesses':len(v['body_edge_excesses']),'placeholder_pages':v['placeholder_pages']} for k,v in all_results.items()},indent=2))
