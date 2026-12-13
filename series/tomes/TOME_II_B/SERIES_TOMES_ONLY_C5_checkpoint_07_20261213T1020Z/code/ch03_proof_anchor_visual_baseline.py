"""Freeze page pixels/text before a label-only dual-edition rebuild."""
from pathlib import Path
from datetime import datetime,timezone
import fitz,json,hashlib,shutil
r=Path(__file__).resolve().parents[1]
out=r/'records/layout/ch03_admission_proof_anchors';out.mkdir(parents=True,exist_ok=False)
h=r/'records/history/ch03_before_proof_anchor_rebuild';h.mkdir(exist_ok=False)
result={'at_utc':datetime.now(timezone.utc).isoformat(),'dpi':72,'pixel_format':'RGB alpha=False, annotations=True','editions':{}}
for name in ['TOME','TOME_WITH_HIS_TEXT']:
 p=r/(name+'.pdf');shutil.copy2(p,h/p.name)
 for ext in ['aux','log']:
  q=r/(name+'.'+ext)
  if q.exists():shutil.copy2(q,h/q.name)
 doc=fitz.open(p);pages=[]
 for i,page in enumerate(doc):
  pix=page.get_pixmap(matrix=fitz.Matrix(1,1),colorspace=fitz.csRGB,alpha=False,annots=True)
  pages.append({'physical_page':i+1,'pixel_sha256':hashlib.sha256(pix.samples).hexdigest(),'width':pix.width,'height':pix.height,'text_sha256':hashlib.sha256(page.get_text().encode()).hexdigest()})
 result['editions'][name]={'pdf_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'pages':pages,'count':len(pages)}
with (out/'BASELINE.json').open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps({'baseline':str(out/'BASELINE.json'),'pages':{n:v['count'] for n,v in result['editions'].items()}},indent=2))
