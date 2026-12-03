#!/usr/bin/env python3
"""Verify generated books, source coverage, PDF links, logs and physical bounds."""
from pathlib import Path
import csv,re,json,collections,argparse,hashlib
import fitz
from pypdf import PdfReader
from source_markers import from_pdf_name
ROOT=Path(__file__).resolve().parents[1]
def write(name,head,rows):
 with open(ROOT/name,'w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head);w.writerows(rows)
def read_tsv(p):
 with open(p,encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def check_pdf(path):
 reader=PdfReader(path);uri_links=[];ids=set();other=0
 for n,p in enumerate(reader.pages,1):
  for ref in p.get('/Annots',[]):
   a=ref.get_object()
   if a.get('/Subtype')!='/Link':continue
   action=a.get('/A',{})
   if action and action.get('/S')=='/URI':
    uri_links.append([n,str(action.get('/URI','')),str(a.get('/NM',''))])
   else:other+=1
 doc=fitz.open(path);outside=[];edges=[];font_min=1000
 for i,page in enumerate(doc):
  # get_text coords are unrotated. This is the media box before landscape rotation.
  bounds=page.cropbox;w,h=bounds.width,bounds.height
  for block in page.get_text('dict',clip=fitz.Rect(-10000,-10000,10000,10000))['blocks']:
   if 'lines' not in block:continue
   for line in block['lines']:
    for span in line['spans']:
     if not span['text'].strip():continue
     x0,y0,x1,y1=span['bbox'];font_min=min(font_min,span['size'])
     if x0<-.5 or y0<-.5 or x1>w+.5 or y1>h+.5:
      outside.append([i+1,'text',str(tuple(round(x,2) for x in span['bbox'])),span['text'][:160]])
  for drawing in page.get_drawings():
   b=drawing['rect']
   if b.x0<-.5 or b.y0<-.5 or b.x1>w+.5 or b.y1>h+.5:
    outside.append([i+1,'path',str(tuple(round(x,2) for x in b)),''])
 doc.close()
 name=path.stem
 expected,suppressed=from_pdf_name(path)
 write('validation/'+name+'.pdf-links.tsv',['PDF page','URI','annotation name'],uri_links)
 write('validation/'+name+'.outside-sheet.tsv',['PDF page','kind','bounds','text'],outside)
 side=ROOT/'validation'/(name+'.ar-links.tsv')
 marks=read_tsv(side) if side.exists() else []
 unlinked=[r for r in marks if int(r['linked_runs'])==0]
 seen=set(r['source_id'] for r in marks)
 linked=set(r['source_id'] for r in marks if int(r['linked_runs'])>0)
 marker_kinds=collections.Counter(r['kind'] for r in marks)
 for pageno,url,nm in uri_links:
  if nm.startswith('AR'):
   for x in nm[2:].split(','):
    if x.isdigit():ids.add(int(x))
 emitted_ids={int(r['marker']) for r in marks if int(r['linked_runs'])>0}
 missing_annotations=emitted_ids-ids
 wrong_urls=[]
 source=ROOT.parent/'source/records/PAGES.tsv'
 if source.exists():
  registered={(r['cote'],str(int(r['scan']))):r["archive's viewer"] for r in read_tsv(source)}
  runtime_by_number={int(r['marker']):r for r in marks}
  for pageno,url,nm in uri_links:
   if nm.startswith('AR'):
    for number in nm[2:].split(','):
     if number.isdigit() and int(number) in runtime_by_number:
      mr=runtime_by_number[int(number)];correct=registered.get((mr['cote'],str(int(mr['scan']))))
      if url!=correct:wrong_urls.append([pageno,mr['source_id'],url,correct])
 write('validation/'+name+'.wrong-urls.tsv',['PDF page','source id','actual URI','registered URI'],wrong_urls)
 omitted_expected=set(expected)-seen
 extra_executed=seen-set(expected)
 status_rows=[]
 runtime={r['source_id']:r for r in marks}
 for sid,kind in expected.items():
  rr=runtime.get(sid,{})
  status='missing execution' if sid not in seen else 'unlinked' if sid not in linked else 'linked'
  status_rows.append([sid,kind,status,rr.get('linked_runs',0),rr.get('physical_pages','')])
 for sid,kind in suppressed.items():status_rows.append([sid,kind,'suppressed by reading selection',0,''])
 for sid in extra_executed:status_rows.append([sid,runtime[sid]['kind'],'unexpected execution',runtime[sid]['linked_runs'],runtime[sid]['physical_pages']])
 write('validation/'+name+'.source-markers.tsv',['source id','kind','status','linked runs','PDF pages'],status_rows)
 result={'book':name,'pdf_pages':len(reader.pages),'URI_annotations':len(uri_links),'other_links':other,'expected_source_markers':len(expected),'suppressed_source_markers':len(suppressed),'source_markers_executed':len(marks),'expected_not_executed':len(omitted_expected),'unexpected_executed':len(extra_executed),'source_markers_linked':len(linked),'unlinked_markers':len(unlinked),'missing_annotation_ids':len(missing_annotations),'incorrect_scan_URLs':len(wrong_urls),'outside_sheet_items':len(outside),'smallest_text_size_pt':round(font_min,3),'marker_kinds':dict(marker_kinds),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
 return result
def analyze_log(p):
 t=p.read_text(errors='replace');rows=[];page='frontmatter'
 for line in t.splitlines():
  m=re.search(r'AR-SOURCE\s+([^\s]+)',line)
  if m:page=m.group(1)
  m=re.search(r'Overfull \\([hv])box \(([\d.]+)pt too (wide|high)\)(.*)',line)
  if m:rows.append([p.stem,page,m.group(1),float(m.group(2)),m.group(4).strip()])
 return rows,[l for l in t.splitlines() if 'Missing character:' in l]
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--book');ap.add_argument('--label',default='current');ap.add_argument('--logs-only',action='store_true');a=ap.parse_args()
 logs=[];missing=[]
 for p in (ROOT/'logs').glob('*.'+a.label+'.log'):
  if a.book and not p.name.startswith(a.book+'_'):continue
  rows,miss=analyze_log(p);logs.extend(rows);missing.extend([[p.stem,x] for x in miss])
 tag='-'+a.book if a.book else ''
 write('validation/OVERFULL'+tag+'.tsv',['book','source page','box','pt','details'],logs)
 write('validation/MISSING_CHARACTERS'+tag+'.tsv',['book','warning'],missing)
 if not a.logs_only:
  results=[]
  for p in sorted(ROOT.glob('AR*.pdf')):
   if a.book and not p.name.startswith(a.book+'_'):continue
   r=check_pdf(p);results.append(r);print(json.dumps(r),flush=True)
  (ROOT/'validation'/('PDF_CHECKS'+tag+'.json')).write_text(json.dumps(results,indent=2)+'\n')
 print('Overfull >2pt:',sum(r[3]>2 for r in logs),'missing characters:',len(missing))
if __name__=='__main__':main()
