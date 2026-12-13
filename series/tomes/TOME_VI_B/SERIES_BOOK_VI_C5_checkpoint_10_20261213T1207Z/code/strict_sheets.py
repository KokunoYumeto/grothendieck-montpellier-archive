"""Render the two actual editions for the chapter 4 page review."""
from pathlib import Path
import fitz,json,hashlib
from datetime import datetime,timezone
B=Path(__file__).resolve().parents[1]
dest=Path('/tmp/SERIES_BOOK_VI/root_production_review/v11')
dest.mkdir(parents=True,exist_ok=True)
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
result=dict(at_render=datetime.now(timezone.utc).isoformat(),before=audit['before_final_passes'],after=audit['final'],reviewed={})
for stem,tag,sl in [('TOME','c',[[1,3,4,8,11,32],[66,95,111,116,117,118],[119,120,121,122,123,124],[125,126,127,128,129,130],[131,132,133,134,135,136],[141,151,166,179,190,194]]),('TOME_WITH_HIS_TEXT','r',[[1,2,6,8,12,29],[76,109,113,121,124,125],[126,127,128,129,130,131],[132,133,134,135,136,137],[138,154,169,182,191,196]])]:
 f=B/(stem+'.pdf');d=fitz.open(f);assert hashlib.sha256(f.read_bytes()).hexdigest()==audit["final"][stem]['pdf_sha256']
 urls=[l['uri'] for p in d for l in p.get_links() if 'results-library' in l.get('uri','')]
 print(stem,len(d),len(urls),len(set(urls)))
 result['reviewed'][stem]=dict(length=len(d),physical_pages=sum(sl,[]),count=len(sum(sl,[])),results_library_annotations=len(urls),distinct_library_destinations=len(set(urls)))
 for k,ns in enumerate(sl):
  sheet=fitz.open();w,h=d[0].rect.width,d[0].rect.height
  pg=sheet.new_page(width=3*w+8,height=2*h+4)
  for i,n in enumerate(ns):
   x,y=i%3*(w+4),i//3*(h+4)
   pg.show_pdf_page(fitz.Rect(x,y,x+w,y+h),d,n-1)
  pg.get_pixmap(matrix=fitz.Matrix(.61,.61),alpha=False).save(dest/(tag+'s'+str(k)+'.png'))
 for n in ([111,124,130,134] if tag=='c' else [126,127,136]):
  d[n-1].get_pixmap(matrix=fitz.Matrix(.97,.97),alpha=False).save(dest/(tag+'n'+str(n)+'.png'))
(dest/'sheet_index.json').write_text(json.dumps(result,indent=2))

