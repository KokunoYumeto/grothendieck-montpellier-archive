"""Render the two actual editions for the chapters 3 and 4 page review."""
from pathlib import Path
import fitz,json,hashlib
from datetime import datetime,timezone
B=Path(__file__).resolve().parents[1]
dest=Path('/tmp/SERIES_BOOK_VI/root_production_review/v18')
dest.mkdir(parents=True,exist_ok=True)
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
result=dict(at_render=datetime.now(timezone.utc).isoformat(),before=audit['before_final_passes'],after=audit['final'],reviewed={})
for stem,tag in [('TOME','c'),('TOME_WITH_HIS_TEXT','r')]:
 f=B/(stem+'.pdf');d=fitz.open(f);assert hashlib.sha256(f.read_bytes()).hexdigest()==audit["final"][stem]['pdf_sha256']
 mt=d.get_toc()
 start=next(t[2] for t in mt if 'The comparison on a whole' in t[1])
 end=next(t[2] for t in mt if 'theorem and reversible primary acyclicity' in t[1])
 a=next(t[2] for t in mt if 'Replacing one map at the size' in t[1])
 b=next(t[2] for t in mt if 'remaining question about proper' in t[1])
 ps=[i+1 for i,p in enumerate(d) if 'A single object can have' in p.get_text() or 'The one-object base and the two' in p.get_text()]
 print('new',start,end,ps)
 select=sorted(set(list(range(start-1,end+1))+list(range(a-1,b+2))+[1,5,7,9,10,11,13,15,19,77,108,169,198,217,260,len(d)-14,len(d)-3,len(d)]))
 sl=[select[i:i+12] for i in range(0,len(select),12)]
 urls=[l['uri'] for p in d for l in p.get_links() if 'results-library' in l.get('uri','')]
 print(stem,len(d),len(urls),len(set(urls)))
 result['reviewed'][stem]=dict(length=len(d),physical_pages=sum(sl,[]),count=len(sum(sl,[])),results_library_annotations=len(urls),distinct_library_destinations=len(set(urls)))
 for k,ns in enumerate(sl):
  sheet=fitz.open();w,h=d[0].rect.width,d[0].rect.height
  pg=sheet.new_page(width=4*w+12,height=3*h+8)
  for i,n in enumerate(ns):
   x,y=i%4*(w+4),i//4*(h+4)
   pg.show_pdf_page(fitz.Rect(x,y,x+w,y+h),d,n-1)
  pg.get_pixmap(matrix=fitz.Matrix(.343,.343),alpha=False).save(dest/(tag+'s'+str(k)+'.png'))
 for n in set([k for u in ps for k in [u-1,u]]):
  d[n-1].get_pixmap(matrix=fitz.Matrix(.97,.97),alpha=False).save(dest/(tag+'n'+str(n)+'.png'))
(dest/'sheet_index.json').write_text(json.dumps(result,indent=2))






