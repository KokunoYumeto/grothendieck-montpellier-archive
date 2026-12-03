#!/usr/bin/env python3
"""Final gate: complete inventories, synchronized masters and current PDFs."""
from pathlib import Path
import csv,hashlib,json,re,sys
from build_readers import Annotator,load_omissions
from audit_pdf import analyze

ROOT=Path(__file__).resolve().parents[1];SOURCE=ROOT.parent/'source'
def read(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def main():
 structure_only='--structure-only' in sys.argv
 records=read(SOURCE/'records/PAGES.tsv');books=read(SOURCE/'records/BOOKS.tsv');omit=load_omissions();issues=[];results=[];source_census=[]
 integrity=json.loads((ROOT/'qa/INTEGRITY.json').read_text())
 if integrity['issues']:issues.append({'integrity':integrity['issues']})
 counts=json.loads((ROOT/'qa/REPORT_COUNTS.json').read_text())
 if counts['missing_reviews'] or counts['duplicate_reviews'] or counts['diff_hunks_needing_ledger_reconciliation']:issues.append({'review_counts':counts})
 original=read(ROOT/'REPORT.tsv');exceptions=(ROOT/'REPORT_EXCEPTIONS.md').read_text()
 flagged=[r['page'] for r in original if r['result']!='OK']
 for page in flagged:
  if Path(page).stem not in exceptions:issues.append({'undocumented_checker_flag':page})
 if len(read(ROOT/'CHANGES_EN.tsv'))!=len(read(SOURCE/'changes/HUNKS.tsv')):issues.append({'change_hunk_count':'mismatch'})
 for book in books:
  selected=[r for cote in book['cotes'].split() for r in sorted([x for x in records if x['cote']==cote],key=lambda x:int(x['scan']))]
  expected=[r['page'] for r in selected];lang_ids={}
  for lang in ['fr','en']:
   masterpath=ROOT/f"{book['book']}_{lang.upper()}_master.tex"
   if not masterpath.exists():issues.append({'missing_master':masterpath.name});continue
   master=masterpath.read_text();sources=re.findall(r'^% SOURCE (\S+) SHA256 ([a-f0-9]{64})',master,re.M)
   if [p for p,h in sources]!=expected:issues.append({'master_scan_order':masterpath.name})
   hashes=dict(sources);required=set();allids=set();variants=set()
   for record in selected:
    page=record['page'];path=(SOURCE/'french' if lang=='fr' else ROOT/'english_new')/record['cote']/(page+'.tex')
    text=path.read_text();sha=hashlib.sha256(text.encode()).hexdigest()
    if hashes.get(page)!=sha:issues.append({'stale_source_in_master':masterpath.name,'page':page})
    ann=Annotator(page,lang);ann.parse(text)
    marks=ann.marks if page not in omit else [m for m in ann.marks if m['kind']=='scanpage']
    allids.update(m['source_id'] for m in marks)
    required.update(m['source_id'] for m in marks if m['kind'] in ['scanpage','mspage','unsure','illegible'])
    if page not in omit:variants.update(e['id'] for e in ann.entries)
    for mark in marks:source_census.append({'book':book['book'],**mark})
   actual=set(re.findall(r'\\ARsourceMark\{([^}]+)\}',master))
   if actual!=allids:issues.append({'master_marker_difference':masterpath.name,'missing':sorted(allids-actual),'extra':sorted(actual-allids)})
   lang_ids[lang]=allids
   for suffix,edition in ([('lecture','reading'),('complet','full')] if lang=='fr' else [('reading','reading'),('full','full')]):
    stem=book['book']+'_'+lang.upper()+'_'+suffix;texpath=ROOT/(stem+'.tex');pdfpath=ROOT/(stem+'.pdf')
    if not texpath.exists() or (not structure_only and not pdfpath.exists()):issues.append({'missing_edition':stem});continue
    expected_tex=master.replace(r'\providecommand\ARedition{full}',r'\def\ARedition{'+edition+'}',1)
    if texpath.read_text()!=expected_tex:issues.append({'master_edition_drift':stem})
    if structure_only:continue
    a=analyze(stem);results.append(a)
    for name in ['unlinked','missing_pdf_markers','wrong_urls','missing_scans','ink_outside_sheet','scale_below_floor']:
     if a[name]:issues.append({'edition':stem,'check':name,'details':a[name]})
    if not a['current_build_receipt']:issues.append({'stale_build':stem})
    for name in ['overfull_gt_2pt','missing_characters','errors']:
     if a['log'][name]:issues.append({'edition':stem,'log_check':name,'count':a['log'][name]})
    links=read(ROOT/'logs'/(stem+'.ar-links.tsv'));linked={r['source_id'] for r in links if int(r['linked_runs'])>0}
    if required-linked:issues.append({'edition':stem,'missing_required_source_links':sorted(required-linked)})
    a['required_source_links']=len(required);a['required_source_links_found']=len(required&linked);a['master_source_markers']=len(allids);a['source_variants']=len(variants)
  if lang_ids.get('fr')!=lang_ids.get('en'):issues.append({'unequal_language_source_ids':book['book']})
 out=ROOT/'qa'
 with (out/'READER_SOURCE_MARKS.tsv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=['book','page','language','line','kind','source_id'],delimiter='\t');w.writeheader();w.writerows(source_census)
 summary={'passed':not issues and (structure_only or len(results)==40),'structure_only':structure_only,'books':len(books),'masters':len(list(ROOT.glob('*_master.tex'))),'edition_pdfs':len(results),'source_pages':len(records),'retained_body_pages':len(records)-len(omit),'omission_notices':len(omit),'physical_pdf_pages':sum(r['pdf_pages'] for r in results),'original_checker_flags':len(flagged),'issues':issues}
 (out/('STRUCTURAL_READER_VALIDATION.json' if structure_only else 'FINAL_VALIDATION.json')).write_text(json.dumps(summary,indent=2))
 if not structure_only:(out/'ALL_PDF_AUDITS.json').write_text(json.dumps(results,indent=2))
 print('FINAL GATE',json.dumps(summary,indent=2));return not summary['passed']

if __name__=='__main__':sys.exit(main())
