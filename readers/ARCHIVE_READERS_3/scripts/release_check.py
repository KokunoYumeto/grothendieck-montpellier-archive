#!/usr/bin/env python3
"""Aggregate the final, independently recorded content and publication gates.

Uses the original attachment as ../source; it does not edit translations or PDFs.
Run after build/check_books and actual visual inspections. --draft keeps exit zero
while writing an honest incomplete gate report for work in progress.
"""
from pathlib import Path
import argparse,csv,hashlib,json,re,collections,datetime
import fitz
from check_books import analyze_log
from build import EXCLUDED
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,head,rows):
 with p.open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head);w.writerows(rows)
def section_pages(name,page,records,total):
 scans=[r for r in records if r['kind']=='scan'];sid=page.replace('_scan','-s')+'-s001'
 for i,r in enumerate(scans):
  if r['source_id']!=sid:continue
  begin=min(map(int,r['physical_pages'].split(',')))
  if i+1<len(scans):end=min(map(int,scans[i+1]['physical_pages'].split(',')))
  else:
   end=total+1
   with fitz.open(ROOT/(name+'.pdf')) as doc:
    for n in range(begin,total):
     t=' '.join(doc[n].get_text().split())
     if 'Omitted or absent pages' in t or 'Pages omises ou absentes' in t:end=n+1;break
  return set(range(begin,max(begin+1,end)))
 return set()
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--source',default=str(ROOT.parent/'source'));ap.add_argument('--draft',action='store_true');a=ap.parse_args();source=Path(a.source);issues=[]
 pages=read(source/'records/PAGES.tsv');books=read(source/'records/BOOKS.tsv');expected={r['page']:r for r in pages};names=[b['book']+'_'+s for b in books for s in ['FR_lecture','FR_complet','EN_reading','EN_full']]
 manifest=[]
 for r in read(source/'MANIFEST.tsv'):
  p=source/r['file'];ok=p.exists() and p.stat().st_size==int(r['bytes']) and sha(p).startswith(r['sha256 (16)']);manifest.append([r['file'],ok])
  if not ok:issues.append('Input manifest mismatch: '+r['file'])
 (ROOT/'validation/manifest_check_final.json').write_text(json.dumps({'files_checked':len(manifest),'mismatches':[r[0] for r in manifest if not r[1]]},indent=2)+'\n')
 fidelity=json.loads((ROOT/'validation/PAGE_FIDELITY.json').read_text()) if (ROOT/'validation/PAGE_FIDELITY.json').exists() else {}
 if not fidelity:issues.append('Missing PAGE_FIDELITY.json')
 elif fidelity.get('issues')!=0:issues.append('Independent page fidelity gate is not zero')
 report=read(ROOT/'REPORT.tsv');exceptions=read(ROOT/'CHECKER_EXCEPTIONS.tsv');ex={Path(r['page']).stem for r in exceptions};flagged={Path(r['page']).stem for r in report if r['result']!='OK'}
 if len(report)!=len(pages):issues.append('Original checker page coverage mismatch')
 if flagged-ex:issues.append('Undocumented original-checker flags: '+str(sorted(flagged-ex)))
 audit=json.loads((ROOT/'validation/AUDIT_SUMMARY.json').read_text())
 if audit['issues']:issues+=audit['issues']
 variants=[];coverage=[]
 for b in books:
  key=b['book'];pr=read(ROOT/('VARIANTS-'+key+'.tsv'));variants+=pr
  fr={r['source id'] for r in pr if r['language']=='FR'};en={r['source id'] for r in pr if r['language']=='EN'}
  if fr!=en:issues.append('French/English variant ID mismatch: '+key)
  cr=read(ROOT/'validation'/('SOURCE_COVERAGE-'+key+'.tsv'));coverage+=cr
  ids={r['page'] for r in pages if r['cote'] in b['cotes'].split()}
  for lang in ['FR','EN']:
   got=[r['page'] for r in cr if r['language']==lang]
   if set(got)!=ids or len(got)!=len(ids):issues.append('Source coverage mismatch: '+key+'/'+lang)
   master=ROOT/(key+'_'+lang+'_master.tex')
   if not master.exists():issues.append('Missing master: '+master.name);continue
   text=master.read_text();seen=re.findall(r'^% SOURCE (\S+) '+lang+r'$',text,re.M)
   if seen!=[r['page'] for r in sorted([x for x in pages if x['cote'] in b['cotes'].split()],key=lambda x:(b['cotes'].split().index(x['cote']),int(x['scan'])))]:issues.append('Master scan order mismatch: '+master.name)
   for form in (['lecture','complet'] if lang=='FR' else ['reading','full']):
    p=ROOT/(key+'_'+lang+'_'+form+'.tex')
    if not p.exists() or text not in p.read_text():issues.append('Edition does not embed exact current master: '+p.name)
   expected_first=sum('first reading' in r['state of the English'] or 'first reading' in r['base of the French'] for r in pages if r['page'] in ids)
   if len(re.findall(r'\\ARpage\{[^\n]+\}\{'+('première lecture' if lang=='FR' else 'first reading')+r'\}',text))!=expected_first:issues.append('First-reading notice mismatch: '+master.name)
 write(ROOT/'VARIANTS.tsv',['source id','page','line','language','kind','full form contents','reading form contents'],[[r[k] for k in ['source id','page','line','language','kind','full form contents','reading form contents']] for r in variants])
 write(ROOT/'validation/SOURCE_COVERAGE.tsv',['book','language','page','inclusion','source_sha256'],[[r[k] for k in ['book','language','page','inclusion','source_sha256']] for r in coverage])
 visual=[]
 for p in (ROOT/'audit').glob('*/VISUAL_REVIEW.tsv'):
  for r in read(p):
   if r['book'] not in names:continue
   r['audit file']=str(p.relative_to(ROOT));visual.append(r)
 vb=collections.defaultdict(dict)
 for r in visual:
  name=r['book'];page=int(r['PDF page']);key=(name,page)
  if page in vb[name]:issues.append('Duplicate canonical visual page: '+str(key))
  vb[name][page]=r
  if r['status']!='reviewed':issues.append('Selected page not yet visually inspected: '+str(key));continue
  if sha(ROOT/(name+'.pdf'))!=r['PDF sha256']:issues.append('Visual PDF hash stale: '+str(key))
  image=ROOT/r['image']
  if not image.exists() or sha(image)!=r['image sha256']:issues.append('Visual raster hash mismatch: '+str(key))
 pdfchecks={r['book']:r for b in books for r in (json.loads((ROOT/'validation'/('PDF_CHECKS-'+b['book']+'.json')).read_text()) if (ROOT/'validation'/('PDF_CHECKS-'+b['book']+'.json')).exists() else [])}
 results=[];historical=[];colorrows=[];repair_pages=collections.defaultdict(set)
 for p in [ROOT/'scripts/layout_repairs.json']+list((ROOT/'audit').glob('*/layout_repairs.json')):
  for r in json.loads(p.read_text()):
   for b in books:
    if r['page'].split('_scan')[0] in b['cotes'].split():repair_pages[b['book']].add(r['page'])
 for name in names:
  key=name.rsplit('_',2)[0];pdf=ROOT/(name+'.pdf');tex=ROOT/(name+'.tex');log=ROOT/'logs'/(name+'.current.log');bp=ROOT/'validation'/(name+'.build-inputs.json')
  if not all(p.exists() for p in [pdf,tex,log,bp]):issues.append('Missing final publication artifact(s): '+name);continue
  build=json.loads(bp.read_text())
  if build.get('requested_passes')!=2 or build.get('exit_codes')!=[0,0] or build.get('label')!='current':issues.append('Two current successful passes missing: '+name)
  if build.get('tex_sha256')!=sha(tex) or build.get('style_sha256')!=sha(ROOT/'style.tex'):issues.append('Compilation input hash mismatch: '+name)
  over,missing=analyze_log(log);bad=[r for r in over if r[3]>2]
  if bad or missing:issues.append('Final TeX log defect: '+name)
  pc=pdfchecks.get(name)
  if pc is None:issues.append('No final physical/link audit: '+name);continue
  if pc['sha256']!=sha(pdf):issues.append('Physical/link audit hash stale: '+name)
  for k in ['expected_not_executed','unexpected_executed','unlinked_markers','missing_annotation_ids','incorrect_scan_URLs','outside_sheet_items']:
   if pc[k]:issues.append(f'{name}: {k}={pc[k]}')
  if pc['marker_kinds'].get('scan')!=int(next(b['pages'] for b in books if b['book']==key)):issues.append('Runtime scan count mismatch: '+name)
  old_scans=set();before_stats=[]
  for old in (ROOT/'logs').glob(name+'.*.log'):
   ro,mi=analyze_log(old);record={'file':str(old.relative_to(ROOT)),'overfull_gt2':sum(r[3]>2 for r in ro),'max_overfull':max([r[3] for r in ro],default=0),'missing_characters':len(mi),'complete':bool(re.search(r'Output written on .*\.pdf',old.read_text(errors='replace')))};before_stats.append(record)
   historical.append([name,record['file'],record['complete'],record['overfull_gt2'],record['max_overfull'],record['missing_characters']])
   for r in ro:
    if r[3]>2 and '-scan' in r[1]:
     c,n=r[1].split('-scan');old_scans.add(c+'_scan'+str(int(n)).zfill(3))
  side=read(ROOT/'validation'/(name+'.ar-links.tsv'));needed=set()
  for scan in old_scans|repair_pages[key]:needed|=section_pages(name,scan,side,pc['pdf_pages'])
  selected=set(vb[name]);actual_reviewed={n for n,r in vb[name].items() if r['status']=='reviewed'}
  if needed-actual_reviewed:issues.append('Historical overflow/repair section pages not visually reviewed: '+name+' '+str(sorted(needed-actual_reviewed)))
  if len(actual_reviewed)<min(4,pc['pdf_pages']):issues.append('Insufficient distributed visual evidence: '+name)
  if name.endswith(('_reading','_lecture')):
   with fitz.open(pdf) as doc:
    for n,page in enumerate(doc,1):
     for draw in page.get_drawings():
      for k in ['color','fill']:
       c=draw.get(k)
       if c and max(c)-min(c)>.02:colorrows.append([name,n,'path '+k,str(c)])
     for block in page.get_text('dict')['blocks']:
      for line in block.get('lines',[]):
       for span in line['spans']:
        v=span['color'];rgb=((v>>16)&255,(v>>8)&255,v&255)
        if max(rgb)-min(rgb)>5:colorrows.append([name,n,'text',str(rgb)])
  results.append(dict(pc,final_overfull_gt2=len(bad),final_max_overfull=max([r[3] for r in over],default=0),final_missing_characters=len(missing),visual_pages=sorted(actual_reviewed),visual_count=len(actual_reviewed),historical_overflow_scans=sorted(old_scans),historical_logs=before_stats))
 if colorrows:issues.append('Chromatic ink remains in reading editions: '+str(len(colorrows)))
 write(ROOT/'validation/READING_COLOR_CHECK.tsv',['book','PDF page','kind','color'],colorrows)
 write(ROOT/'validation/HISTORICAL_LOG_COUNTS.tsv',['book','log','complete compilation','overfull >2pt','max excess pt','missing characters'],historical)
 if visual:
  head=list(visual[0]);write(ROOT/'validation/VISUAL_REVIEW.tsv',head,[[r.get(k,'') for k in head] for r in visual])
 result={'date':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'passed' if not issues else 'not complete','registered_pages':len(pages),'book_sets':len(books),'annotated_masters':len(books)*2,'editions_expected':len(names),'editions_checked':len(results),'PDF_pages':sum(r['pdf_pages'] for r in results),'source_coverage_rows':len(coverage),'variant_rows':len(variants),'first_reading_source_pages':sum('first reading' in r['state of the English'] or 'first reading' in r['base of the French'] for r in pages),'fully_omitted_third_party_sheets':len(EXCLUDED),'original_checker_flagged_pages':len(flagged),'documented_exception_rows':len(exceptions),'visual_pages_reviewed':sum(r['visual_count'] for r in results),'issues':issues,'books':results,'audit_counts':audit,'page_fidelity':fidelity}
 (ROOT/'validation/RELEASE_CHECKS.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k not in ['books','audit_counts','page_fidelity']},ensure_ascii=False))
 if issues and not a.draft:raise SystemExit(1)
if __name__=='__main__':main()
