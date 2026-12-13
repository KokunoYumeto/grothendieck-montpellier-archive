"""Render the two actual editions for the chapters 1 to 6 page review."""
from pathlib import Path
import fitz,json,hashlib
from datetime import datetime,timezone
B=Path(__file__).resolve().parents[1]
dest=Path('/tmp/SERIES_BOOK_VI/root_production_review/v25a')
dest.mkdir(parents=True,exist_ok=True)
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
result=dict(at_render=datetime.now(timezone.utc).isoformat(),before=audit['before_final_passes'],after=audit['final'],reviewed={})
for stem,tag in [('TOME','c'),('TOME_WITH_HIS_TEXT','r')]:
 f=B/(stem+'.pdf');d=fitz.open(f);assert hashlib.sha256(f.read_bytes()).hexdigest()==audit["final"][stem]['pdf_sha256']
 mt=d.get_toc()
 a,b,c,e=[next(t[2] for t in mt if t[0]<3 and t[1].startswith(s)) for s in ('Coinvariants, averages','Homotopy Kan extensions','When a sequence computes','Levy')]
 ps=[a,a+2,a+12,a+13,a+14,b-1,c,c+3,c+17,e-1,e]
 select=sorted(set([1,8,19,31,34,59,151,304,398,477,len(d)-5,len(d)-2]+[a+j for j in [0,1,3,6,8,12,13,14,17,19,23,28]]+[c+j for j in [0,1,2,3,4,6,10,13,14,15,17,18]]+[b-1,b,c-1,e-1,e]))
 sl=[select[i:i+12] for i in range(0,len(select),12)]
 urls=[l['uri'] for p in d for l in p.get_links() if 'results-library' in l.get('uri','')]
 import csv
 ids=json.loads((B/'records/averaging24/AVERAGING_RECEIPT.json').read_text())['original_changes']

 ids.update(json.loads((B/'records/reachability24/REACH_RECEIPT.json').read_text())['original_changes'])
 lib={a['url'] for a in csv.DictReader(open('/tmp/SERIES_BOOK_VI/source_b/index/LIBRARY.tsv'),delimiter='\t') if a['eid'] in ids}
 assert len(lib)==29 and not lib-set(urls)
 reg={x['library_number']:x['url'] for x in csv.DictReader(open('/tmp/SERIES_BOOK_VI/source_b/index/LIBRARY.tsv'),delimiter='\t') if x['library_number']}
 wanted={reg[x['library_number']] for x in csv.DictReader(open(B/'LIBRARY_LINKS.tsv'),delimiter='\t')}
 assert set(urls)==wanted and len(urls)==314 and len(wanted)==311
 text=''.join(p.get_text() for p in d)
 print('labels',text.count('AI-integrated Stacks'),'enlarged',ps)
 assert text.count('AI-integrated Stacks')==287
 if tag=='c':assert 'kokunoyumeto' not in text.lower()
 print(stem,len(d),len(urls),len(set(urls)))
 result['reviewed'][stem]=dict(integration_labels_found=287,all_result_destinations_matched=True,new_chapter_link_targets_matched=len(lib),length=len(d),physical_pages=sum(sl,[]),count=len(sum(sl,[])),results_library_annotations=len(urls),distinct_library_destinations=len(set(urls)))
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









