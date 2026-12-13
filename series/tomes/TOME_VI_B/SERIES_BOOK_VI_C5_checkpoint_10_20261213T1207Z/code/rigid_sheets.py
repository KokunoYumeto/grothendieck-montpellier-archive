"""Render the two actual editions for the chapter 4 page review."""
from pathlib import Path
import fitz,json,hashlib
from datetime import datetime,timezone
B=Path(__file__).resolve().parents[1]
dest=Path('/tmp/SERIES_BOOK_VI/root_production_review/v14b')
dest.mkdir(parents=True,exist_ok=True)
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
result=dict(at_render=datetime.now(timezone.utc).isoformat(),before=audit['before_final_passes'],after=audit['final'],reviewed={})
for stem,tag,sl in [('TOME','c',[[1,4,17,56,103,145],list(range(192,198)),list(range(198,204)),list(range(204,210)),[210,215,222,243,256,269]]),('TOME_WITH_HIS_TEXT','r',[[1,6,18,57,106,151],list(range(195,201)),list(range(201,207)),list(range(207,213)),[213,219,226,246,259,272]])]:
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
  pg.get_pixmap(matrix=fitz.Matrix(.51,.51),alpha=False).save(dest/(tag+'s'+str(k)+'.png'))
 for n in ([197,198,203] if tag=='c' else [197,198,199]):
  d[n-1].get_pixmap(matrix=fitz.Matrix(.97,.97),alpha=False).save(dest/(tag+'n'+str(n)+'.png'))
(dest/'sheet_index.json').write_text(json.dumps(result,indent=2))




