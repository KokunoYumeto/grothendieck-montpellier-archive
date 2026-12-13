"""Render the two actual editions for the chapters 1 to 6 page review."""
from pathlib import Path
import fitz,json,hashlib
from datetime import datetime,timezone
B=Path(__file__).resolve().parents[1]
dest=Path('/tmp/SERIES_BOOK_VI/root_production_review/v20b')
dest.mkdir(parents=True,exist_ok=True)
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
result=dict(at_render=datetime.now(timezone.utc).isoformat(),before=audit['before_final_passes'],after=audit['final'],reviewed={})
for stem,tag in [('TOME','c'),('TOME_WITH_HIS_TEXT','r')]:
 f=B/(stem+'.pdf');d=fitz.open(f);assert hashlib.sha256(f.read_bytes()).hexdigest()==audit["final"][stem]['pdf_sha256']
 mt=d.get_toc()
 start=next(t[2] for t in mt if 'Finite categories as models' in t[1])
 sh=next(t[2] for t in mt if 'Strict higher categories and' in t[1])
 ps=[i+1 for i,p in enumerate(d) if '653.46' in p.get_text() or '653.52' in p.get_text()]
 select=sorted(set(list(range(sh,sh+12))+[start,start+3,start+8,start+13,start+18]+ps+[1,5,7,9,10,11,13,15,19,23,37,54,77,108,169,198,217,260,355,len(d)-8,len(d)-3,len(d)]))
 sl=[select[i:i+12] for i in range(0,len(select),12)]
 urls=[l['uri'] for p in d for l in p.get_links() if 'results-library' in l.get('uri','')]
 import csv
 ids=json.loads((B/'records/finite20/FINITE_RECEIPT.json').read_text())['original_changes']
 lib={a['url'] for a in csv.DictReader(open('/tmp/SERIES_BOOK_VI/source_b/index/LIBRARY.tsv'),delimiter='\t') if a['eid'] in ids}
 assert len(lib)==26 and not lib-set(urls)
 reg={x['library_number']:x['url'] for x in csv.DictReader(open('/tmp/SERIES_BOOK_VI/source_b/index/LIBRARY.tsv'),delimiter='\t') if x['library_number']}
 wanted={reg[x['library_number']] for x in csv.DictReader(open(B/'LIBRARY_LINKS.tsv'),delimiter='\t')}
 assert set(urls)==wanted and len(urls)==112 and len(wanted)==109
 text=''.join(p.get_text() for p in d)
 print('labels',text.count('AI-integrated Stacks'),'enlarged',ps)
 assert text.count('AI-integrated Stacks')==96
 if tag=='c':assert 'kokunoyumeto' not in text.lower()
 print(stem,len(d),len(urls),len(set(urls)))
 result['reviewed'][stem]=dict(integration_labels_found=96,all_result_destinations_matched=True,finite_chapter_link_targets_matched=len(lib),length=len(d),physical_pages=sum(sl,[]),count=len(sum(sl,[])),results_library_annotations=len(urls),distinct_library_destinations=len(set(urls)))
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







