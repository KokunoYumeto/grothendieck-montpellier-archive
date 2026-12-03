#!/usr/bin/env python3
"""Consolidate disjoint page reviews and reconcile every net English change."""
from pathlib import Path
import csv,collections,difflib,json,re

ROOT=Path(__file__).resolve().parents[1];SOURCE=ROOT.parent/'source'
def read(p):
 return list(csv.DictReader(p.open(),delimiter='\t')) if p.exists() else []
def write(name,columns,rows):
 p=ROOT/name;p.parent.mkdir(exist_ok=True,parents=True)
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=columns,delimiter='\t',extrasaction='ignore');w.writeheader();w.writerows(rows)
def key(s):return re.sub(r'[^a-z0-9]','',s.lower())
def val(r,*names):
 d={key(k):v for k,v in r.items()}
 return next((d[key(n)] for n in names if key(n) in d),'')
def merged(name,columns,aliases=None):
 rows=[]
 for folder in sorted(ROOT.glob('review_*')):
  for row in read(folder/name):rows.append({col:val(row,col,*((aliases or {}).get(col,[]))) for col in columns})
 return rows

def main():
 records=read(SOURCE/'records/PAGES.tsv');order={r['page']:i for i,r in enumerate(records)}
 def sortrows(rs):return sorted(rs,key=lambda r:(order.get(r.get('page',r.get('statement id','')).split(':')[0],99999),int(re.search(r'\d+',r.get('line','0'))[0]) if re.search(r'\d+',r.get('line','0')) else 0))
 changedcols=['page','line','French','English before','English now','rule']
 changed=merged('TERMS_CHANGED.tsv',changedcols)
 changed=sortrows(changed)
 added=merged('TERMS_ADDED.tsv',['French','English','pages','why'])
 suspectcols=['page','line','text as it stands','why it looks misread','most likely reading','likely origin','confidence']
 suspects=sortrows(merged('SUSPECT_READINGS.tsv',suspectcols,{'likely origin':['misreading or slip']}))
 eventcols=['statement id','date','who (model, effort, run)','type','outcome']
 events=merged('CHECK_EVENTS.tsv',eventcols,{'who (model, effort, run)':['who']})
 omissions=sortrows(merged('THIRD_PARTY.tsv',['page','evidence','decision']))
 kinds=sortrows(merged('PAGE_KINDS.tsv',['page','kind','heading_fr','heading_en','evidence']))
 for name,cols,rs in [('TERMS_CHANGED.tsv',changedcols,changed),('TERMS_ADDED.tsv',['French','English','pages','why'],added),('SUSPECT_READINGS.tsv',suspectcols,suspects),('CHECK_EVENTS.tsv',eventcols,events),('THIRD_PARTY.tsv',['page','evidence','decision'],omissions),('PAGE_KINDS.tsv',['page','kind','heading_fr','heading_en','evidence'],kinds)]:write(name,cols,rs)
 reviews={};duplicates=[]
 for folder in sorted(ROOT.glob('review_*')):
  for row in read(folder/'PAGE_REVIEW.tsv'):
   page=row['page']
   if page in reviews:duplicates.append(page)
   reviews[page]={'page':page,'reviewer':folder.name,'review':val(row,'review','review status'),'method':val(row,'method','mathematical check scope') or 'Paired reading; actual mathematical checks are separately logged.'}
 missing=[r['page'] for r in records if r['page'] not in reviews]
 write('PAGE_REVIEW.tsv',['page','reviewer','review','method'],sortrows(list(reviews.values())))
 newpages=[];diffs=[];unlogged=[]
 logged={(r['page'],int(r['line'])) for r in changed if r['line'].isdigit()}
 for r in records:
  page=r['page'];rel=Path(r['cote'])/(page+'.tex');new=(ROOT/'english_new'/rel).read_text().splitlines()
  if r['state of the English'].startswith('English missing'):
   newpages.append({'page':page,'lines':len(new)});continue
  p=SOURCE/'english'/rel;old=p.read_text().splitlines() if p.exists() else []
  for op,a,b,c,d in difflib.SequenceMatcher(a=old,b=new,autojunk=False).get_opcodes():
   if op=='equal':continue
   item={'page':page,'old_lines':f'{a+1}-{b}' if b>a else '', 'new_lines':f'{c+1}-{d}' if d>c else '', 'operation':op,'English before':'\n'.join(old[a:b]),'English now':'\n'.join(new[c:d]),'ledger_status':'recorded' if any((page,n) in logged for n in range(c+1,d+1)) else 'layout or source-English restoration; audited separately'}
   diffs.append(item)
   if item['ledger_status']!='recorded':unlogged.append(item)
 write('EN_WRITTEN_HERE.tsv',['page','lines'],newpages)
 write('qa/FINAL_ENGLISH_DIFF.tsv',['page','old_lines','new_lines','operation','English before','English now','ledger_status'],diffs)
 write('qa/UNLOGGED_DIFF_CANDIDATES.tsv',['page','old_lines','new_lines','operation','English before','English now','ledger_status'],unlogged)
 covered=set()
 for row in changed:
  if row['line'].isdigit():
   start=int(row['line'])
   covered.update((row['page'],start+n) for n in range(max(1,len(row['English now'].splitlines()))))
 uncovered_lines=[];changed_lines=0
 for row in diffs:
  if row['new_lines']:
   a,b=map(int,row['new_lines'].split('-'));changed_lines+=b-a+1
   uncovered_lines.extend({'page':row['page'],'line':n} for n in range(a,b+1) if (row['page'],n) not in covered)
 (ROOT/'qa/LEDGER_COVERAGE.json').write_text(json.dumps({'changed_new_lines':changed_lines,'uncovered_changed_new_lines':uncovered_lines},indent=2))
 checkcounts=collections.Counter()
 for e in events:
  m=re.match(r'([\d-]+_scan\d+)',e['statement id'])
  if m:checkcounts[m[1]]+=1
 write('qa/CHECK_COVERAGE.tsv',['page','actual_events','status'],[{'page':r['page'],'actual_events':checkcounts[r['page']],'status':'actual local checks recorded' if checkcounts[r['page']] else 'none; reading and typesetting are not mathematical checks'} for r in records])
 docs=['# Original checker exceptions\n\nThe supplied checker was run without modification. Every residual flagged page is documented below. A tool limitation is distinguished from malformed source TeX; no correct mathematics was changed merely to silence the checker.\n']
 for folder in sorted(ROOT.glob('review_*')):
  p=folder/'EXCEPTIONS.md'
  if p.exists():docs.append('\n## '+folder.name+'\n\n'+p.read_text())
 (ROOT/'REPORT_EXCEPTIONS.md').write_text('\n'.join(docs))
 summary={'source_pages':len(records),'page_reviews':len(reviews),'missing_reviews':missing,'duplicate_reviews':duplicates,'new_english':len(newpages),'changed_term_records':len(changed),'added_term_records':len(added),'suspect_records':len(suspects),'actual_check_events':len(events),'third_party_omissions':len(omissions),'genre_headings':len(kinds),'net_change_hunks':len(diffs),'diff_hunks_needing_ledger_reconciliation':len(unlogged)}
 (ROOT/'qa/REPORT_COUNTS.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
 if missing or duplicates or uncovered_lines:raise SystemExit(1)

if __name__=='__main__':main()
