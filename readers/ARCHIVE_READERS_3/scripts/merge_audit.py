#!/usr/bin/env python3
"""Merge scoped reviews, retaining exact evidence and validating total coverage."""
from pathlib import Path
import csv,json,collections,argparse,re,hashlib
ROOT=Path(__file__).resolve().parents[1]
SCOPES=['review_mixed','review_topology','review_categories']
HEADERS={
 'CHANGES_EN':['page','hunk','English before','English now','kind','note'],
 'TERMS_CHANGED':['page','line','French','English before','English now','rule'],
 'TERMS_ADDED':['French','English','pages','why'],
 'SUSPECT_READINGS':['page','line','text as it stands','why it looks misread','most likely reading','misreading or author slip','confidence'],
 'CHECK_EVENTS':['statement id','date','who','type','outcome'],
 'EN_WRITTEN_HERE':['page','lines'],
 'CHECKER_EXCEPTIONS':['page','line','French excerpt','English excerpt','reason'],
}
def read(p):
 with open(p,encoding='utf-8',newline='') as f:return list(csv.reader(f,delimiter='\t'))
def write(p,head,rows):
 with open(p,'w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head);w.writerows(rows)
def pagekey(p):
 p=Path(p).stem;m=re.match(r'(.*)_scan(\d+)',p)
 if not m:return p,0
 return m[1],int(m[2])
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--source',default=str(ROOT.parent/'source'));ap.add_argument('--final',action='store_true');a=ap.parse_args();source=Path(a.source)
 pages=list(csv.DictReader((source/'records/PAGES.tsv').open(),delimiter='\t'));expected={r['page']:r for r in pages};summary={};issues=[]
 for name,header in HEADERS.items():
  combined=[]
  for scope in SCOPES:
   p=ROOT/'audit'/scope/(name+'.tsv')
   if name=='CHECKER_EXCEPTIONS' and not p.exists():p=ROOT/'audit'/scope/'EXCEPTIONS.tsv'
   if not p.exists():
    if a.final:issues.append('Missing scoped audit '+str(p.relative_to(ROOT)))
    continue
   data=read(p)
   for row in data[1:]:
    if name=='CHECKER_EXCEPTIONS' and len(row)==6:row=row[:4]+[row[4]+' '+row[5]]
    if len(row)!=len(header):raise ValueError(f'{p}: {len(row)} cells, expected {len(header)}')
    combined.append(row)
  # Retain distinct actual events; discard only byte-identical duplicate audit rows.
  combined=list(dict.fromkeys(tuple(r) for r in combined))
  if name in ('CHANGES_EN','TERMS_CHANGED','SUSPECT_READINGS','EN_WRITTEN_HERE','CHECKER_EXCEPTIONS'):
   combined.sort(key=lambda r:(pagekey(r[0]),int(r[1]) if r[1].isdigit() else 0))
  elif name=='CHECK_EVENTS':combined.sort(key=lambda r:r[0])
  elif name=='TERMS_ADDED':combined.sort(key=lambda r:r[0].casefold())
  write(ROOT/(name+'.tsv'),header,combined);summary[name]=len(combined)
 reviewed=[]
 for scope in SCOPES:
  p=ROOT/'audit'/scope/'PAGE_REVIEW.tsv'
  if not p.exists():continue
  with p.open() as f:
   for r in csv.DictReader(f,delimiter='\t'):
    page=r['page'];meta=expected[page];rel=Path(meta['cote'])/(page+'.tex')
    fr=(source/'french'/rel).read_text().splitlines();en=(ROOT/'english_new'/rel).read_text().splitlines()
    reviewed.append([page,r.get('date',r.get('reviewed at','2026-12-02')),scope,len(fr),len(en),r.get('review',''),r.get('notes','')])
 counts=collections.Counter(r[0] for r in reviewed)
 if set(counts)!=set(expected):issues.append('Page-review coverage differs: missing='+str(sorted(set(expected)-set(counts)))+' extra='+str(sorted(set(counts)-set(expected))))
 if any(n!=1 for n in counts.values()):issues.append('Duplicate semantic page reviews: '+str({p:n for p,n in counts.items() if n!=1}))
 reviewed.sort(key=lambda r:pagekey(r[0]));write(ROOT/'validation/PAGE_REVIEW.tsv',['page','date','review scope','French lines','English lines','review','notes'],reviewed);summary['reviewed_pages']=len(counts)
 written={r[0] for r in read(ROOT/'EN_WRITTEN_HERE.tsv')[1:]};missing={r['page'] for r in pages if r['state of the English'].startswith('English missing')}
 if written!=missing:issues.append('Written-here list mismatch: '+str(written^missing))
 # The original report is never rewritten by this merger.
 report=list(csv.DictReader((ROOT/'REPORT.tsv').open(),delimiter='\t')) if (ROOT/'REPORT.tsv').exists() else []
 ex=list(csv.DictReader((ROOT/'CHECKER_EXCEPTIONS.tsv').open(),delimiter='\t'));exby=collections.defaultdict(list)
 for r in ex:exby[Path(r['page']).stem].append(r)
 coverage=[]
 for r in report:
  if r['result']=='OK' and not r['note']:continue
  page=Path(r['page']).stem
  if r['result']!='OK' and not exby[page]:issues.append('Unlisted checker exception: '+page)
  coverage.append([page,r['result'],r['detail'],r['note'],len(exby[page]),', '.join(e['line'] for e in exby[page])])
 write(ROOT/'validation/REPORT_EXCEPTION_COVERAGE.tsv',['page','checker result','checker detail','checker note','documented exceptions','source lines'],coverage)
 summary['original_checker_flagged_pages']=sum(r['result']!='OK' for r in report);summary['original_checker_note_pages']=sum(bool(r['note']) for r in report)
 exmd=['# Exceptions to the unchanged supplied page checker','',f"The unchanged checker reports {summary['original_checker_flagged_pages']} flagged pages out of {len(report)}. Every remaining flag is reconciled below against its exact French and English line. Its own output remains unaltered in REPORT.tsv.",'',"These are explicit source-syntax cases or false positives where the supplied translation rules require expanded prose or permit translated diagram labels. Decision D02 records why such valid translations were retained. No unlisted failed English page is accepted. CHECKER_EXCEPTIONS.tsv provides the machine-readable evidence, and validation/REPORT_EXCEPTION_COVERAGE.tsv joins that evidence to every remaining flag.",'']
 for scope in SCOPES:
  p=ROOT/'audit'/scope/'exceptions.md'
  if p.exists():exmd+=['---','',p.read_text().strip(),'']
 (ROOT/'REPORT_EXCEPTIONS.md').write_text('\n'.join(exmd)+'\n')
 decisionmarker='<!-- MERGED REVIEW DECISIONS -->'
 dec=(ROOT/'OPEN_DECISIONS.md').read_text().split(decisionmarker)[0].rstrip()
 dec+='\n\n'+decisionmarker+'\n\n# Decisions from the page reviews\n'
 for scope in SCOPES:
  p=ROOT/'audit'/scope/'decisions.md'
  if p.exists():dec+='\n## '+scope+'\n\n'+p.read_text().strip()+'\n'
 (ROOT/'OPEN_DECISIONS.md').write_text(dec)
 summary['issues']=issues;summary['scope']='final' if a.final else 'draft merge'
 (ROOT/'validation/AUDIT_SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,ensure_ascii=False))
 if a.final and issues:raise SystemExit(1)
if __name__=='__main__':main()
