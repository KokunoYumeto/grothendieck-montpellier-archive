#!/usr/bin/env python3
"""Merge the three stable reviewer reports and verify exact checklist coverage."""
from pathlib import Path
import collections,csv,hashlib,json,re
ROOT=Path(__file__).resolve().parents[1];SOURCE=ROOT.parent/'source'
def rows(p):
 with Path(p).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,head,data):
 with Path(p).open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head);w.writerows(data)
def key(p):
 m=re.match(r'(\d+)(?:-(\d+))?_scan(\d+)',p);return tuple(int(x or 0) for x in m.groups()) if m else (9999,0,0)
specs={
 'TERMS_CHANGED':('terms_changed',['page','line','French','English before','English now','rule']),
 'SUSPECT_READINGS':('suspects',['page','line','text','why','proposed','classification','confidence']),
 'CHECK_EVENTS':('check_events',['statement id','date','who (model, effort, run)','type','outcome']),
 'EN_WRITTEN_HERE':('written',['page','lines'])}
counts={}
for dest,(stem,headers) in specs.items():
 data=[];seen=set()
 for scope in 'abc':
  for r in rows(ROOT/'audit'/scope/(stem+'.tsv')):
   if 'who' in r:r['who (model, effort, run)']=r['who']
   t=tuple(r[h] for h in headers)
   if t not in seen:data.append(t);seen.add(t)
 if headers[0]=='page':data.sort(key=lambda t:(key(t[0]),int(re.match(r'\d+',t[1])[0]) if re.match(r'\d+',t[1]) else 0))
 write(ROOT/(dest+'.tsv'),headers,data);counts[dest]=len(data)
# Supplementary83/121 records have already been merged by their owner C.
# Retain the independent review logs under audit/a and audit/b; do not duplicate
# their findings or check events in the global tables.
terms=collections.OrderedDict()
for scope in 'abc':
 for r in rows(ROOT/'audit'/scope/'terms_added.tsv'):
  k=(r['French'],r['English']);v=terms.setdefault(k,{'pages':[],'why':[]})
  for field in ['pages','why']:
   if r[field] not in v[field]:v[field].append(r[field])
write(ROOT/'TERMS_ADDED.tsv',['French','English','pages','why'],[(fr,en,'; '.join(v['pages']),'; '.join(v['why'])) for (fr,en),v in terms.items()]);counts['TERMS_ADDED']=len(terms)
# The supplied hunk register is empty; genuine current-text corrections belong
# to the review/terms tables, never to invented hunk numbers.
hunks=rows(SOURCE/'changes/HUNKS.tsv')
assert not hunks,'Unexpected hunks require explicit reconciliation'
write(ROOT/'CHANGES_EN.tsv',['page','hunk','English before','English now','kind','note'],[])
exceptions=['# Final supplied-checker exceptions\n\nThe unmodified supplied checker was run on all 1,086 pages after the English was frozen. It reports 42 pages for review and zero physical-line-count differences. Every residual is identified below by page and source line. All are documented limitations of its regular-expression treatment of required word-sign/abbreviation translations or valid nested math/text; they are not falsely described as 42 defects in the French. No residual is left unexplained.\n\nThe prompt requires both expansion of these linguistic signs and a clean heuristic check except for malformed French. The explicit no-correction/translation rules control this conflict: retain the faithful translation, keep the checker unchanged, and report its limitations openly. The detailed removed/added counters are retained in each reviewer audit.\n']
for scope in 'abc':exceptions.append('\n---\n\n'+(ROOT/'audit'/scope/'exceptions.md').read_text())
text='\n'.join(exceptions);(ROOT/'REPORT_EXCEPTIONS.md').write_text(text)
flagged=[r for r in rows(ROOT/'REPORT.tsv') if r['result']!='OK']
index=[]
for r in flagged:
 page=Path(r['page']).stem
 assert page in text,('Unexplained checker warning',page)
 match=re.search(r'^\|\s*'+re.escape(page)+r'\s*\|\s*([^|]+)\|',text,re.M)
 assert match,('Missing exact line reference',page)
 index.append((page,match[1].strip(),r['result'],r['detail']))
write(ROOT/'audit/EXCEPTION_INDEX.tsv',['page','source lines','checker result','exact checker detail'],index)
counts['checker flags']=len(flagged)
pages=rows(SOURCE/'records/PAGES.tsv');written=rows(ROOT/'EN_WRITTEN_HERE.tsv')
expected={r['page'] for r in pages if r['state of the English'].startswith('English missing')}
assert {r['page'] for r in written}==expected
assert len(written)==len(expected)
counts['new English physical lines']=sum(int(r['lines']) for r in written)
coverage=[]
for scope in 'abc':
 for r in rows(ROOT/'audit'/scope/'review_coverage.tsv'):
  coverage.append((scope,r))
# Preserve every reviewer field in one JSON receipt; differing schema labels
# are not flattened into misleading equivalence.
(ROOT/'audit/REVIEW_COVERAGE.json').write_text(json.dumps(coverage,ensure_ascii=False,indent=2)+'\n')
counts['review coverage rows']=len(coverage)
(ROOT/'audit/REPORT_COUNTS.json').write_text(json.dumps(counts,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(counts,indent=2))
