"""Reconcile the unmodified supplied checker with specific reviewed exceptions."""
from pathlib import Path
import collections,csv,hashlib,importlib.util,json,re,sys,difflib
ROOT=Path('/workspace/scratch/11746215f628')
SRC=ROOT/'archive_work';OUT=ROOT/'final_work';R=OUT/'reports'
spec=importlib.util.spec_from_file_location('supplied_check_pages',SRC/'tools/check_pages.py')
checker=importlib.util.module_from_spec(spec);spec.loader.exec_module(checker)
PAGE_RE=re.compile(r'\d+(?:-\d+)?_scan\d{3}')
FRAGMENTS=['root_new10_REPORT_EXCEPTIONS.md','motives_REPORT_EXCEPTIONS.md','topology_REPORT_EXCEPTIONS.md','other_REPORT_EXCEPTIONS.md']

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def exceptions():
 result={}
 for name in FRAGMENTS:
  p=R/name;s=p.read_text()
  starts=[]
  for m in re.finditer(r'(?m)^(?:#{1,6}\s+[^\n]+|-\s+\*\*[^\n]+)',s):
   ids=PAGE_RE.findall(m.group())
   if ids:starts.append((m.start(),m.group(),ids))
  for j,(start,heading,ids) in enumerate(starts):
   end=starts[j+1][0] if j+1<len(starts) else len(s)
   for pg in ids:
    assert pg not in result,('duplicated exception entry',pg)
    result[pg]={'fragment':name,'heading':heading,'fragment_line':s[:start].count('\n')+1,'explanation':s[start:end].strip()}
 return result

def spans(text):
 t=checker.clean(text);out=[]
 for m in checker.MATH.finditer(t):
  raw=m.group();masked=checker.drop_words(re.sub(r'\s+','',raw))
  out.append({'line_start':t[:m.start()].count('\n')+1,'line_end':t[:m.end()].count('\n')+1,'raw':raw,'masked':masked})
 return out
def unmatched(a,b):
 ca=collections.Counter(x['masked'] for x in a);cb=collections.Counter(x['masked'] for x in b);diff=ca-cb
 return [{'masked':v,'excess_count':n,'occurrences':[x for x in a if x['masked']==v]} for v,n in diff.items()]
def main():
 report=R/'CHECKER_PREFREEZE.tsv'
 if '--final' in sys.argv:report=OUT/'REPORT.tsv'
 rows=list(csv.DictReader(report.open(),delimiter='\t',quoting=csv.QUOTE_NONE))
 ex=exceptions();alerts=[x for x in rows if x['result']!='OK'];actual={Path(x['page']).stem for x in alerts}
 assert actual==set(ex),(actual-set(ex),set(ex)-actual)
 evidence=[]
 for r in alerts:
  rel=Path(r['page']);f=(SRC/'french'/rel).read_text();e=(OUT/'english_new'/rel).read_text()
  sa,se=spans(f),spans(e)
  z={'page':rel.stem,'relative_file':str(rel),'result':r['result'],'checker_detail':r['detail'],**ex[rel.stem],'French_only':unmatched(sa,se),'English_only':unmatched(se,sa)}
  if 'diagrams' in r['result']:
   z['French_diagram_skeletons']=checker.skeleton(checker.clean(f));z['English_diagram_skeletons']=checker.skeleton(checker.clean(e))
  evidence.append(z)
 (R/'CHECKER_SPAN_EVIDENCE.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2))
 print('coverage',len(rows),'pages;',len(alerts),'alert pages;',len(ex),'specific exception entries; no absent or superfluous page entry.')
if __name__=='__main__':main()
