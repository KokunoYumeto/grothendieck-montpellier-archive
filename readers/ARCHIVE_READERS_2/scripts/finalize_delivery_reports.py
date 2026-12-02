#!/usr/bin/env python3
"""Certify current outputs and write TYPESETTING from actual audit/review evidence."""
import hashlib,json,csv
from datetime import datetime,timezone
from pathlib import Path
O=Path(__file__).resolve().parents[1];R=O/'reports'
def read(n):return json.loads((R/n).read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def nums(xs):return ', '.join(map(str,sorted(set(xs)))) or 'None'
books=read('BOOK_AUDIT.json');assert len(books)==32
build_started=datetime.fromisoformat(read('FINAL_BUILD_PLAN.json')['started_utc'])
issues=[];cert=[];visual={}
for actor in ['root','motives','topology','other']:
 f='VISUAL_REVIEW_FINAL_'+actor+'.json';x=read(f)
 records=x.get('reviews') if actor=='root' else [dict(v,edition=k) for k,v in x['editions'].items()]
 for r in records:
  name=r['edition'];h=r['pdf_sha256']
  if not (O/(name+'.pdf')).exists() or sha(O/(name+'.pdf'))!=h:continue
  direct=r.get('pages_looked_at',r.get('all_physical_pages_actually_viewed',r.get('physical_pages_viewed',[])))
  full=r.get('full_size_pages_viewed',r.get('full_size_physical_pages_actually_viewed',[]))
  if actor=='topology':
   direct=sorted({n for v in r['views'] for n in v['physical_pages']})
   full=sorted({n for v in r['views'] if v['kind']!='contact' for n in v['physical_pages']})
  carried=r.get('raster_identical_to_previously_viewed_pages',[])
  status=r.get('review_status',r.get('status',''))
  visual[name]={'report':'reports/'+f,'pdf_sha256':h,'direct_pages':sorted(set(direct)),'full_size_pages':sorted(set(full)),
       'identical_previously_viewed_pages':carried,'verified_pages':sorted(set(direct)|set(carried)),'status':status}
for b in books:
 name=b['edition'];pdf=O/(name+'.pdf');digest=sha(pdf)
 if not b['passed'] or b['pdf_sha256']!=digest:issues.append(name+': final PDF audit stale or failed')
 receipts=[]
 for p in (R/'compile_receipts').glob(name+'_*.json'):
  r=json.loads(p.read_text())
  if r['exit_code']==0 and r['passes']>=2 and datetime.fromisoformat(r['started_utc'])>=build_started and r.get('pdf_sha256')==digest and all(sha(O/k)==v for k,v in r['input_sha256'].items()):receipts.append((r,p))
 if not receipts:issues.append(name+': no successful current two-pass receipt');continue
 receipt,path=max(receipts,key=lambda x:x[0]['finished_utc'])
 v=visual.get(name)
 if not v:issues.append(name+': no matching visual review');continue
 status=v['status'].lower()
 if not (status in {'pass','reviewed'} or 'complete' in status) or any(t in status for t in ['pending','superseded','in progress']):issues.append(name+': visual review not complete')
 plan=read('visual_plan/'+name+'.json')
 if plan['pdf_sha256']!=digest:issues.append(name+': render plan stale')
 required={x['physical_page'] for x in plan['pages']}
 if not required<=set(v['verified_pages']):issues.append(name+': unviewed planned pages '+str(sorted(required-set(v['verified_pages']))))
 for r in plan['pages']:
  if not (O/r['render']).exists() or sha(O/r['render'])!=r['render_sha256']:issues.append(name+': missing or changed rendered image '+str(r['physical_page']))
 cert.append({'edition':name,'pdf_sha256':digest,'receipt':str(path.relative_to(O)),'passes':receipt['passes'],'finished_utc':receipt['finished_utc'],'physical_pages':b['physical_pages'],'scan_entries':b['source_pages'],'expected_marks':b['source_marks_expected'],'covered_marks':b['covered_source_marks'],'pdf_annotations':b['pdf_source_annotations'],'visual':v})
for n in ['CONTENT_INTEGRITY.json','CHECKER_COVERAGE.json','MASTER_INVARIANTS.json','NOTATION_ARGUMENT_FINAL.json','INPUT_SOURCE_INTEGRITY_FINAL.json']:
 if not read(n).get('passed'):issues.append(n+': failed')
masters=read('MASTER_INVARIANTS.json')
if masters['style_sha256']!=sha(O/'style.tex'):issues.append('Master invariant style hash is stale')
for book in masters['books']:
 for language in book['languages']:
  name=book['book']+'_'+language['language']+'_master.tex'
  if language['master_sha256']!=sha(O/name):issues.append('Master invariant hash is stale: '+name)
math=read('MATHEMATICAL_FIDELITY_SUMMARY.json')
if math['uncovered_or_mismatched_candidates'] or not math['input_hashes_rechecked_at_end']:issues.append('Mathematical fidelity summary has unresolved/stale evidence')
check=read('CHECKER_COVERAGE.json')
if sha(O/'REPORT.tsv')!=check['report_sha256']:issues.append('REPORT.tsv changed since unmodified checker run')
if sha(O/'REPORT_EXCEPTIONS.md')!=check['combined_exceptions_sha256']:issues.append('REPORT_EXCEPTIONS.md changed since coverage certification')
with (R/'CHECKER_FINAL_FILE_HASHES.tsv').open(newline='') as f:
 frozen=list(csv.DictReader(f,delimiter='\t'))
# Field layout is inspected explicitly; do not silently ignore unrecognized data.
if frozen:
 expected_fields=set(frozen[0]);required_fields={'page','French SHA256','English SHA256'}
 if not required_fields<=expected_fields:issues.append('Checker freeze hash columns require normalization: '+str(sorted(expected_fields)))
 else:
  for x in frozen:
   cote=x['page'].split('_scan')[0]
   if sha(O/'english_new'/cote/(x['page']+'.tex'))!=x['English SHA256']:issues.append('English changed after checker: '+x['page'])
summary={'recorded_utc':datetime.now(timezone.utc).isoformat(),'editions':len(cert),'physical_pdf_pages':sum(x['physical_pages'] for x in cert),'source_mark_instances':sum(x['expected_marks'] for x in cert),'covered_mark_instances':sum(x['covered_marks'] for x in cert),'pdf_source_annotations':sum(x['pdf_annotations'] for x in cert),'visually_verified_distinct_edition_pages':sum(len(x['visual']['verified_pages']) for x in cert),'issues':issues,'passed':not issues,'books':cert}
(R/'FINAL_DELIVERY_VALIDATION.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
if issues:
 print(json.dumps({'issues':issues},indent=2));raise SystemExit(1)
(R/'FINAL_COMPILE_RECEIPTS.json').write_text(json.dumps(cert,ensure_ascii=False,indent=2)+'\n')
(R/'FINAL_VISUAL_COVERAGE.json').write_text(json.dumps(visual,ensure_ascii=False,indent=2)+'\n')
lines=['# Typesetting and final PDF verification','',
'Every count below concerns the delivered PDF hash. All 32 editions compiled in two successful LuaLaTeX passes. The log checks cover horizontal and vertical boxes; the allowed excess is at most 2pt. All final PDFs have zero overfull boxes above that limit, zero missing characters, and zero recorded ink beyond the sheet.','',
'## How the evidence was collected','',
'`scripts/audit_books.py` reads actual PDF annotation objects and their scan URIs, source-ID metadata, all page ink bounding boxes, and the final build logs. A quarter-point tolerance allows for MuPDF analytical bounding-box rounding at a sheet edge. Reading-edition text and vector drawing colors were checked for grayscale, with a one-unit tolerance on an 8-bit RGB channel for MuPDF conversion rounding. The three AR142 spans that triggered exact-channel inequality were independently traced to DeviceGray operators in the PDF, as documented in the color-operator evidence report. The source-order and source-hash checks are recorded alongside these results.','',
'A mark can span several annotation rectangles; an inner mark can share a rectangle with its parent. Therefore the report gives both PDF annotation objects and unique expected/covered source marks. The reading denominator excludes source marks inside omitted deletions and nonprinting layout copies. Every scan entry, including each omission notice, has a scan link.','',
'Every source span with a local repair, including its continuation and apparatus pages, was rendered, along with front matter, five spread samples, end tables, and omission notices. The per-edition lists use physical PDF page numbers, starting at 1 for the title; these differ from the printed page counter and archive scan number. Rendering is not counted as looking: the review ledgers record actual image views. Where a late local repair rebuilt AR10, byte-identical rendered images of previously viewed pages are separately identified; every changed selected page received a new image review.','',
'## Before and after','',
'“Initial” refers to the first saved build log, retained under `logs/*.initial.log`. A partial or failed initial log contains only the problems reached before compilation stopped, so its counts are lower bounds rather than a complete inventory. “Late baseline” is the snapshot in `reports/FINAL_REBUILD_BASELINE_LOGS.json`; the completed AR12 English full baseline with four further overflows is retained separately in `AR12_EN_FINAL_REPAIRS_BASELINE.json`. Intermediate historical reports are not final acceptance evidence.','',
'| Edition | Initial build | Initial >2pt | Initial missing | Late baseline >2pt | Final >2pt | Final missing | Physical pages |','|---|---|---:|---:|---:|---:|---:|---:|']
late={x['edition']:x for x in read('FINAL_REBUILD_BASELINE_LOGS.json')}
for b in books:
 n=b['edition'];before=b['before'];l=late.get(n)
 initial='complete' if before.get('completed') else 'partial/failed' if before.get('exists') else 'not saved'
 prior=str(len(l['over2']))+(' (partial)' if not l['completed'] else '') if l else 'not captured'
 if n=='AR12_EN_full':prior='4 (completed later baseline)'
 lines.append(f"| {n} | {initial} | {len(before.get('over_2pt',[]))} | {len(before.get('missing_characters',[]))} | {prior} | {len(b['after']['over_2pt'])} | {len(b['after']['missing_characters'])} | {b['physical_pages']} |")
lines+=['', 'A later complete audit also found a 3.57381pt English AR142 scan056 array overflow and an off-sheet handwritten leader on French AR10 scan060. These intermediate failures are retained in `reports/BOOK_AUDIT_FINAL_READY3.json` and the dedicated repair/probe records. The array received a local row break; the complete inserted clause and its original leader were kept together. The final full-document checks and fresh views of the affected source spans confirm both repairs. These later failures are additional to the initial/late snapshot counts in the table.', '', '## Links and visual coverage','','| Edition | Scan entries | Expected marks | Covered marks | PDF annotations | Verified selected/extra pages |','|---|---:|---:|---:|---:|---:|']
for x in cert:lines.append(f"| {x['edition']} | {x['scan_entries']} | {x['expected_marks']} | {x['covered_marks']} | {x['pdf_annotations']} | {len(x['visual']['verified_pages'])} |")
lines+=['','The scan-entry columns repeat the same supplied pages in four forms. Across book groups there are 878 distinct supplied scan entries: 864 transcribed content entries and 14 linked omission notices for other-author or administrative printed sheets.','','## Local repairs and page sizes','',
'Repairs are recorded with exact match strings and reasons in `scripts/typesetting_patches.json`, with sheet changes in `page_layouts.json` and scoped wrappers in `local_wrappers.json`. They are applied only to generated book sources; the supplied French and aligned English page files keep their source text and line structure. Changes include valid TeX mode/group boundaries, local display breaks, diagram spacing, restored explicit path endpoints, short label moves, and long marginal notes moved into labeled text blocks. Raw cancellation graphics attached only to deleted content are full-only variants with bilingual matching IDs and apparatus descriptions.','',
'No blanket book scaling was applied. The additional local font reductions are from 11pt to 10pt (about 91%); source-specified drawing scales remain as transcribed. AR148 scan031 uses a 594×450mm landscape foldout for its first large diagram; AR148 scans027 and043 use A3 portrait sheets (scan043 only for the first diagram). AR10 scan087 and AR12 scan106 use A4 landscape; the long displays on AR10 scan194 and AR12 scan120 occupy local A4 landscape sheets. The PDFs therefore intentionally contain mixed sheet sizes.','',
'## Per-edition page evidence','']
for b in books:
 x=next(z for z in cert if z['edition']==b['edition']);v=x['visual'];plan=read('visual_plan/'+x['edition']+'.json')
 lines += ['### '+x['edition'],'',f"PDF SHA-256: `{x['pdf_sha256']}`.",'',f"Two-pass receipt: `{x['receipt']}`. Visual ledger: `{v['report']}`.",'',
 'Rendered plan pages: '+nums(r['physical_page'] for r in plan['pages'])+'.','',
 'Pages actually viewed from this final PDF: '+nums(v['direct_pages'])+'.','',
 'Additional full-size views within that set: '+nums(v['full_size_pages'])+'.','']
 if v['identical_previously_viewed_pages']:lines+=['Final rendered pages byte-identical to previously viewed images: '+nums(v['identical_previously_viewed_pages'])+'. Their prior PDF hash, image paths, and matching SHA-256 values are recorded in the root visual ledger.','']
 lines+=['Final log: '+str(len(b['after']['overfull']))+' total overfull diagnostics (all at most 2pt), zero missing characters. Source links: '+str(x['covered_marks'])+'/'+str(x['expected_marks'])+' expected marks covered in '+str(x['pdf_annotations'])+' actual annotation objects. No wrong scan URI, nonpositive link rectangle, uncovered scan, or ink outside the sheet was found.','']
lines+=['## Limits of this check','',
'This is a transcription/translation and typesetting verification, not a new reading of the manuscripts or a proof of every mathematical statement. The scans were not fetched or reread. Suspected readings remain unchanged in the books and are listed for the next scan pass. Mathematical check events are limited to the actual local checks described in `CHECK_EVENTS.tsv`. A visual sample can establish the inspected layouts; full-document log, annotation and sheet-boundary checks provide the separate automated coverage.','']
(O/'TYPESETTING.md').write_text('\n'.join(lines))
print(json.dumps({k:v for k,v in summary.items() if k!='books'},indent=2))
