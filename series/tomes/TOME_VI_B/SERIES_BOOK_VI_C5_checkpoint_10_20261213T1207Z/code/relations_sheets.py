"""Render the two actual editions for the chapter 4 page review."""
from pathlib import Path
import fitz,json,hashlib
from datetime import datetime,timezone
B=Path(__file__).resolve().parents[1]
dest=Path('/tmp/SERIES_BOOK_VI/root_production_review/v15a')
dest.mkdir(parents=True,exist_ok=True)
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
result=dict(at_render=datetime.now(timezone.utc).isoformat(),before=audit['before_final_passes'],after=audit['final'],reviewed={})
for stem,tag in [('TOME','c'),('TOME_WITH_HIS_TEXT','r')]:
 f=B/(stem+'.pdf');d=fitz.open(f);assert hashlib.sha256(f.read_bytes()).hexdigest()==audit["final"][stem]['pdf_sha256']
 def pageof(needle):
  hits=[p.number+1 for p in d if needle in p.get_text()]
  assert hits,needle
  return hits[-1]
 start=pageof("Grothendieck’s unit criterion")
 middle=pageof("A telescope invisible to the tests")
 reader=pageof("The gap between the tests") if tag=='r' else start+3
 print(tag,start,middle,reader)
 sl=[[1,4,19,55,103,144],list(range(middle,middle+6)),[middle+6,middle+7,middle+8,middle+9,start-9,start-1],list(range(start,start+6)),[start+6,start+7,start+18,len(d)-31,len(d)-13,len(d)]]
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
 for n in [reader,start+3]:
  d[n-1].get_pixmap(matrix=fitz.Matrix(.97,.97),alpha=False).save(dest/(tag+'n'+str(n)+'.png'))
(dest/'sheet_index.json').write_text(json.dumps(result,indent=2))




