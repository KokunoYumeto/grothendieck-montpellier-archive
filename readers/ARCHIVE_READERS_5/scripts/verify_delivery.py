#!/usr/bin/env python3
"""Verify page coverage, annotation parity, PDF links, logs and sheet bounds.
Uses supplied records without changing them. Writes exact findings under audit/.
"""
from pathlib import Path
import argparse,collections,csv,hashlib,json,re,sys
import fitz
ROOT=Path(__file__).resolve().parents[1]
def rows(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,head,data):
 with Path(p).open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head);w.writerows(data)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
ap=argparse.ArgumentParser();ap.add_argument('--source',default=str(ROOT.parent/'source'));ap.add_argument('--book',action='append');ap.add_argument('--skip-bounds',action='store_true');args=ap.parse_args()
source=Path(args.source);pages=rows(source/'records/PAGES.tsv');books=rows(source/'records/BOOKS.tsv')
errors=[];bounds=[];summaries=[];pageaudit=[];linkaudit=[];visible_failures=[]
by_page={p['page']:p for p in pages};expected={p['cote']+'/'+p['page']+'.tex' for p in pages};actual={str(p.relative_to(ROOT/'english_new')) for p in (ROOT/'english_new').rglob('*.tex')}
if expected!=actual:errors.append(('English inventory',sorted(expected-actual),sorted(actual-expected)))
for p in pages:
 fr=source/'french'/p['cote']/(p['page']+'.tex');en=ROOT/'english_new'/p['cote']/(p['page']+'.tex')
 if not en.exists():continue
 fn=len(fr.read_text().splitlines());nn=len(en.read_text().splitlines());same=fr.read_bytes()==en.read_bytes()
 if fn!=nn:errors.append(('line count',p['page'],fn,nn))
 if p['state of the English']=='already English' and not same:errors.append(('original English',p['page']))
 pageaudit.append((p['page'],fn,nn,same,sha(fr),sha(en)))
variants=rows(ROOT/'audit/VARIANTS.tsv') if (ROOT/'audit/VARIANTS.tsv').exists() else []
ids=collections.defaultdict(list)
for r in variants:ids[(r['book'],r['language'])].append((r['source id'],r['kind']))
for b in books:
 if args.book and b['book'] not in args.book:continue
 selected=[p for c in b['cotes'].split() for p in pages if p['cote']==c];ordered=[p['page'] for p in selected]
 if sorted(ids[(b['book'],'FR')])!=sorted(ids[(b['book'],'EN')]):errors.append(('variant id parity',b['book']))
 for lang in ['FR','EN']:
  master=ROOT/(b['book']+'_'+lang+'_master.tex');mt=master.read_text();seen=re.findall(r'^% SOURCE (\S+) ',mt,re.M)
  if seen!=ordered:errors.append(('master page order',master.name,len(seen),len(ordered)))
  for form in (['lecture','complet'] if lang=='FR' else ['reading','full']):
   name=b['book']+'_'+lang+'_'+form;path=ROOT/(name+'.pdf');tex=ROOT/(name+'.tex')
   if not path.exists():errors.append(('missing PDF',name));continue
   tt=tex.read_text()
   if re.findall(r'^% SOURCE (\S+) ',tt,re.M)!=ordered:errors.append(('book page coverage',name))
   if mt not in tt:errors.append(('master/book drift',name))
   log=(ROOT/'logs'/(name+'.log')).read_text(errors='replace')
   over=[float(x) for x in re.findall(r'Overfull \\[hv]box \(([\d.]+)pt too (?:wide|high)\)',log)]
   missing=log.count('Missing character:');bad=[x for x in over if x>2]
   if bad or missing or 'Fatal error' in log:errors.append(('PDF log',name,bad,missing))
   markers=rows(ROOT/(name+'.ar-links.tsv'));by_id={int(r['marker']):r for r in markers}
   for r in markers:
    if int(r['linked runs'])<1:errors.append(('unlinked source marker',name,r['source id']))
   source_mark_ids={sid for sid,kind in ids[(b['book'],lang)] if kind in {'doubt','illegible'}}
   pdf_mark_ids={r['source id'] for r in markers if r['kind'] in {'unsure','illegible'}}
   if source_mark_ids!=pdf_mark_ids:errors.append(('marker inventory',name,len(source_mark_ids),len(pdf_mark_ids)))
   doc=fitz.open(path);uris=0;named=0;covered=set();visible_covered=set();bad_uri=0
   for pn,pdfpage in enumerate(doc,1):
    box=pdfpage.mediabox
    for link in pdfpage.get_links():
     if link.get('kind')!=fitz.LINK_URI:continue
     uris+=1;xref=link.get('xref',0)
     key,value=doc.xref_get_key(xref,'NM') if xref else ('','')
     if key=='string' and value.startswith('AR'):
      named+=1;markerids=[int(x) for x in value[2:].split(',') if x];covered.update(markerids)
      if not any(by_id[i]['kind']=='scan' for i in markerids):
       visible_covered.update(markerids)
       for mid in markerids:
        parent=int(by_id[mid]['parent'])
        while parent and parent not in visible_covered:
         visible_covered.add(parent);parent=int(by_id[parent]['parent'])
      for mid in markerids:
       if mid not in by_id:errors.append(('unknown PDF marker',name,mid));continue
       r=by_id[mid];sp=r['cote']+'_scan'+r['scan'].zfill(3)
       expected_url=by_page[sp]["archive's viewer"]
       if link.get('uri')!=expected_url:bad_uri+=1;errors.append(('wrong URL',name,pn,mid,link.get('uri'),expected_url))
    if not args.skip_bounds:
     for block in pdfpage.get_text('dict',clip=fitz.INFINITE_RECT()).get('blocks',[]):
      for line in block.get('lines',[]):
       for span in line.get('spans',[]):
        r=fitz.Rect(span['bbox'])
        if r.x0<box.x0-1 or r.y0<box.y0-1 or r.x1>box.x1+1 or r.y1>box.y1+1:bounds.append((name,pn,'text',str(tuple(r)),str(tuple(box)),span['text']))
     for d in pdfpage.get_drawings():
      r=d['rect']
      if r.x0<box.x0-1 or r.y0<box.y0-1 or r.x1>box.x1+1 or r.y1>box.y1+1:bounds.append((name,pn,'drawing',str(tuple(r)),str(tuple(box)),d.get('type','')))
   uncovered=set(by_id)-covered
   # A nested marker can share its child's annotation, recorded by parent.
   changed=True
   while changed:
    changed=False
    for mid in list(covered):
     parent=int(by_id[mid]['parent'])
     if parent and parent not in covered:covered.add(parent);changed=True
   uncovered=set(by_id)-covered
   if uncovered:errors.append(('PDF annotation coverage',name,sorted(uncovered)))
   for mid,r in by_id.items():
    if r['kind'] in {'unsure','illegible'} and int(r['expansions'])>0 and mid not in visible_covered:
     visible_failures.append((name,r['source id'],r['kind'],r['expansions'],r['physical pages']))
     errors.append(('visible mark lacks a non-scan link',name,r['source id']))
   scan_count=sum(r['kind']=='scan' for r in markers)
   if scan_count!=len(selected):errors.append(('PDF scan count',name,scan_count,len(selected)))
   proxies=sum(r['scan proxy']=='true' for r in markers)
   summaries.append((name,len(doc),len(selected),len(source_mark_ids),len(markers),uris,named,len(covered),len(uncovered),proxies,len(over),len(bad),max(over,default=0),missing,bad_uri,sha(path)))
   for r in markers:linkaudit.append((name,r['source id'],r['kind'],r['linked runs'],r['physical pages'],r['scan proxy']))
   print(name,'pages',len(doc),'markers',len(markers),'links',uris,'overfull>2',len(bad),'missing',missing,flush=True)
   doc.close()
write(ROOT/'audit/PAGE_INTEGRITY.tsv',['page','French lines','English lines','byte-identical to French','French SHA256','English SHA256'],pageaudit)
write(ROOT/'audit/PDF_AUDIT.tsv',['book','PDF pages','source scans','source doubts and illegibles','registered markers','URI annotations','archive URI annotations','covered markers','uncovered markers','reading omitted-mark proxies','overfull boxes','overfull >2pt','maximum overfull pt','missing characters','wrong URI','PDF SHA256'],summaries)
write(ROOT/'audit/PDF_SHEET_BOUNDS.tsv',['book','physical page','type','bounds','sheet','text or drawing type'],bounds)
write(ROOT/'audit/PDF_LINK_COVERAGE.tsv',['book','source id','kind','linked runs','physical pages','scan proxy'],linkaudit)
write(ROOT/'audit/VISIBLE_MARK_LINK_CHECK.tsv',['PDF','source id','kind','expansions','physical pages'],visible_failures)
(ROOT/'audit/VERIFICATION.json').write_text(json.dumps({'errors':errors,'sheet_bound_candidates':len(bounds),'pages':len(pages),'PDFs':len(summaries)},ensure_ascii=False,indent=2)+'\n')
print('errors',len(errors),'sheet bound candidates',len(bounds))
if errors:sys.exit(1)
