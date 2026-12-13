"""Render the two actual editions for the Stiefel chapter and earlier page review."""
from pathlib import Path
import fitz,json,hashlib
from datetime import datetime,timezone
B=Path(__file__).resolve().parents[1]
dest=Path('/tmp/SERIES_BOOK_VI/root_production_review/v40d')
dest.mkdir(parents=True,exist_ok=True)
audit=json.loads((B/'build/BUILD_AUDIT.json').read_text())
result=dict(at_render=datetime.now(timezone.utc).isoformat(),before=audit['before_final_passes'],after=audit['final'],reviewed={})
for stem,tag in [('TOME','c'),('TOME_WITH_HIS_TEXT','r')]:
 f=B/(stem+'.pdf');d=fitz.open(f);assert hashlib.sha256(f.read_bytes()).hexdigest()==audit["final"][stem]['pdf_sha256']
 mt=d.get_toc()
 a,b,c,e=[next(t[2] for t in mt if t[0]<3 and t[1].startswith(s)) for s in ('Coinvariants, averages','Homotopy Kan extensions','When a sequence computes','Levy')]
 m0=next(t[2] for t in mt if 'the bottom letter' == t[1].lower().strip() and t[0]==2)
 b=next(t[2] for t in mt if t[0]==1 and 'Notation' in t[1] and t[2]>m0)
 import re
 start=next(t[2] for t in mt if 'the unrestricted size question' in t[1].lower() and t[0]==2)
 excerpts=['An alternative comparison by relative','A shorter range for the differential','A direct sphere on the iterated','the weight-one','We print selected manuscript passages','The fourth suspension and the Stiefel attachment','A sphere of order four','The universal Moore product','The two bar filtrations','The operation test fails','What remains of the extension question','Cartan sums on both sides','Coevaluation gives the','mixed fifth differential']
 flat=[' '.join(p.get_text().split()) for p in d]
 loci=[[i+1 for i,t in enumerate(flat) if k.lower() in t.lower()] for k in excerpts]
 print('anchors',loci)
 ps=sorted(set(list(range(m0-2,b+1))+list(range(49,61))+list(range(start-1,start+6))+[k for ll in loci for n in ll for k in (n-1,n,n+1)]))
 import csv
 back=[z['locator'] for z in csv.DictReader(open(B/'records/independent_S2C36/LINKS.tsv'),delimiter='\t') if z['source']=='library']
 wanted_back={z['url'] for z in csv.DictReader(open('/tmp/SERIES_BOOK_VI/source_b/index/LIBRARY.tsv'),delimiter='\t') if z['library_number'] in back}
 back_pages={l['uri']:p.number+1 for p in d for l in p.get_links() if l.get('uri','') in wanted_back}
 assert len(wanted_back)==len(back_pages)==16
 result[stem+'_backlinks']=back_pages
 ps=sorted(set(ps)|set(back_pages.values()))
 result[stem+'_insertions']=loci
 print('start and finish',m0,b)
 select=sorted(set([1,8,20,34,85,151,a+13,301,389,461,c+3,c+17,e-1,len(d)-3,len(d)-1]+ps))
 sl=[select[i:i+12] for i in range(0,len(select),12)]
 urls=[l['uri'] for p in d for l in p.get_links() if 'results-library' in l.get('uri','')]
 import csv
 ids=json.loads((B/'records/averaging24/AVERAGING_RECEIPT.json').read_text())['original_changes']

 ids.update(json.loads((B/'records/reachability24/REACH_RECEIPT.json').read_text())['original_changes'])
 ids.update(json.loads((B/'records/towers25/TOWERS_RECEIPT.json').read_text())['original_changes'])
 for h in ['assembly25/ASSEMBLY','cuts25/CUTS','companion26/COMPANION','hulls26/HULLS','orders26/ORDERS','words26/WORDS','weights26/WEIGHTS','endpoint27/ENDPOINT','acts27/ACTS','weak27/WEAK','coefficients28/COEFFICIENTS','paths29/PATHS','galois29/GALOIS','stable30/STABLE','fibrations30/FIBRATIONS','spectral30/SPECTRAL','hot30/HOT','tower31/TOWER','supplement31/SUPPLEMENT','reconstruct31/RECONSTRUCT','strata32/STRATA','moduli33/MODULI','linear33/LINEAR','bisite34/BISITE','rectify34/RECTIFY','spheres35/SPHERES','bare35/BARE','indlocal35/INDLOCAL','poles35/POLES','higher36/HIGHER','constant36/CONSTANT','compress36/COMPRESS','cones36/CONES','topology36/TOPOLOGY','count37/COUNT','squares38/SQUARES','components37/COMPONENTS','operations38/OPERATIONS','orders38/ORDERS','stable38/STEM','fibres39/FIBRES','counit39/COUNIT','spheres39/SPHERES','primary40/PRIMARY','hopf40/HOPF','stiefel40/STIEFEL']:ids.update(json.loads((B/('records/'+h+'_RECEIPT.json')).read_text())['original_changes'])
 lib={a['url'] for a in csv.DictReader(open('/tmp/SERIES_BOOK_VI/source_b/index/LIBRARY.tsv'),delimiter='\t') if a['eid'] in ids}
 assert len(lib)==150 and not lib-set(urls)
 reg={x['library_number']:x['url'] for x in csv.DictReader(open('/tmp/SERIES_BOOK_VI/source_b/index/LIBRARY.tsv'),delimiter='\t') if x['library_number']}
 wanted={reg[x['library_number']] for x in csv.DictReader(open(B/'LIBRARY_LINKS.tsv'),delimiter='\t')}
 assert set(urls)==wanted and len(urls)==435 and len(wanted)==432
 text=''.join(p.get_text() for p in d)
 print('labels',text.count('AI-integrated Stacks'),'enlarged',ps)
 assert text.count('AI-integrated Stacks')==388
 assert 'https://kokunoyumeto.github.io/results-library/c/0628/index.html#e-der-localizers-c-raw-gate' in urls
 if tag=='c':assert 'kokunoyumeto' not in text.lower()
 assert 'https://kokunoyumeto.github.io/results-library/c/0618/index.html#e-bisite-f-18' in urls
 assert 'https://kokunoyumeto.github.io/results-library/c/0615/index.html#e-galois-b-14' in urls
 assert ('simplement regarder,' in text)==(tag=='r')
 assert 'slide at 76:38' in text or '76:38' in text
 print(stem,len(d),len(urls),len(set(urls)))
 result['reviewed'][stem]=dict(integration_labels_found=388,all_result_destinations_matched=True,new_chapter_link_targets_matched=len(lib),length=len(d),physical_pages=sum(sl,[]),count=len(sum(sl,[])),results_library_annotations=len(urls),distinct_library_destinations=len(set(urls)))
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
















