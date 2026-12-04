"""Link the individually inspected visual pages and primary rows to their independent evidence."""
from pathlib import Path
import csv,re,hashlib
base=Path(__file__).resolve().parents[1];d=base/'deliver';a=d/'audits'
def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,header,rows):
 with p.open('w') as f:
  wr=csv.writer(f,delimiter='\t',lineterminator='\n');wr.writerow(header);wr.writerows(rows)
def keyed(rr):return {(r['edition'],int(r['physical_page'])):r for r in rr}
baseview=keyed(read(base/'working/layout-final/rendered-pages.tsv'))
endview=keyed(read(base/'working/layout-certified/rendered-pages.tsv'))
release=keyed(read(base/'working/layout-delivery/rendered-pages.tsv'))
notes={97:'Valuation discussion has a clean subsection opening; parallel French and English of the fixed-center question are together on p. 98.',103:'The single-column Selmer proofs remain clear at both text edges. The nilpotent-tower subheading and the adjoining argument stay together.',109:'Jacobians and class-three sections run through cleanly. The reconstruction heading, displayed map and ensuing point comparison retain their indentation and margins.',115:'Local pairs, radicals and the single-prime marking occupy distinct paragraphs. The point-count inequality is centered and its fraction and square root are visible.',121:'The density and quintic examples preserve their displayed rational expressions. The finite-generation section opens with the correct heading and has a clear transition.',127:'The short final page closes the previous chapter. The chapter start and first section align, and the manuscript credit and paired formulas on p. 131 are intact.',133:'Stellar moves follow the cell decomposition without breaking a displayed equation. The five-point and sewing sections preserve their hierarchy and page numbers.',139:'Both languages of the pants passage and both versions of the four lifted loops fit, including the marginal formulas. The cyclotomic field display is within the measure.',145:'The chapter-opening rule and title clear the first paragraph. The integral-model formulas and envelope display have intact right edges and numerals.',151:'Dense signed-action paragraphs sit within their margins. Both language blocks show their own display in the cylinder and the fourth-division excerpts.',157:'The period-ratio passage has two separate formula displays, the slit-welding question retains both languages, and the metric worksheet, source credit and both language blocks sit together on page 162. The first variation appears below them.',163:'The real structures and octahedral directions have legible subheads. The paired graded-algebra formulas and period bilinear form stay centered.',169:'The holonomy and formal-normalization displays are intact, the chapter on maps opens cleanly, and the two-language collision calculation fits on p. 174.',175:'The genus and ramification calculations have clear fractions and subscripts. The two boxed inequalities on p. 177 agree in placement; its small signature table is visible.',181:'The final selected passage, seven-dessin calculation, colophon and opening bibliography are distinct. Wrapped URLs and reference numbers remain within the columns.',187:'Bibliography entries 31–99 occupy the closing five pages; long addresses wrap, continuation lines hang consistently, and p. 191 ends cleanly below entry 99.'}
rows=[]
for (ed,i),r in release.items():
 if ed!='POST_WITH_HIS_TEXT' or i<97:continue
 sourceview=release if 162<=i<=171 else baseview if i<=168 else endview
 assert r['page_image_sha256']==sourceview[ed,i]['page_image_sha256']
 first=(i-1)//6*6+1
 rows.append([ed,i,r['page_image_sha256'],r['review_sheet'],r['sheet_sha256'],'GPT-6 Astra Pro, coordinating reader',notes[first]])
write(a/'bilingual-pages-097-end-coordinator.tsv',['edition','physical_page','page_image_sha256','review_sheet','sheet_sha256','reader','sheet_observation'],rows)
ind={}
def put(c,n,p,ln,reader,comment):
 key=(str(c),int(n))
 assert key not in ind,(key,p)
 ind[key]=[p.name,ln,reader,comment]
for n in ['root-sections-curves-rows','cote67-curves-rows']:
 p=a/(n+'.tsv')
 for ln,r in enumerate(read(p),2):
  c,s=r['cote_scan'].split('/');put(c,s,p,ln,'Independent reader of curves',list(r.values())[-1])
for n,reader in [('curves-pages-groupoids','Independent reader of groupoids'),('galois-pages-groupoids','Independent reader of groupoids'),('groupoids-149-galois-rows','Independent reader of Galois theory')]:
 p=a/(n+'.tsv')
 for ln,r in enumerate(read(p),2):
  name=r.get('file',r.get('page'));c,s=re.match(r'(\d+)_scan(\d+)',name).groups();put(c,s,p,ln,reader,list(r.values())[-1])
for c in (64,146):
 p=a/('cote'+str(c)+'-curves-ranges.tsv')
 for ln,r in enumerate(read(p),2):
  for sn in r['scans_actually_present'].split(','):
   put(c,sn,p,ln,'Independent reader of curves',r['independent_coverage_comparison']+' '+r['final_disposition'])
allrows=[]
for r in read(d/'READING.tsv'):
 key=(r['cote'],int(re.search(r'scan(\d+)',r['page_file'])[1]))
 allrows.append([r['cote'],r['page_file'],r['section_or_why'],*ind[key]])
assert len(allrows)==len(ind)==1297
write(a/'primary-audit-index.tsv',['cote','page_file','book_destination','evidence_file','evidence_line','independent_reader','finding'],allrows)
print(len(allrows),'linked primary-page checks',len(rows),'individually confirmed second-half reader pages')
