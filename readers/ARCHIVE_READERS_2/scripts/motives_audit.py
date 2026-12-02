import json,csv,sys,difflib,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent));from motives_update import SRC,OUT,COTES,OVERRIDES,aligned,project
sys.path.insert(0,str(SRC/'tools'));import check_pages as ck
rows=[];auto=[]
for f in sorted((OUT/'reports/motives_drafts').rglob('*.tex')):
 page=f.stem;fr=(SRC/'french'/f.relative_to(OUT/'reports/motives_drafts')).read_text();en=f.read_text();bad=ck.compare(fr,en)
 if len(fr.split('\n'))!=len(en.split('\n')):bad.append(('lines',f'{len(fr.splitlines())} != {len(en.splitlines())}'))
 if bad:rows.append({'page':page,'bad':bad})
 oldp=SRC/'french_before'/f.relative_to(OUT/'reports/motives_drafts');ep=SRC/'english'/f.relative_to(OUT/'reports/motives_drafts')
 if not oldp.exists() or page in OVERRIDES.get('pages',{}):continue
 old=oldp.read_text();elines=aligned(old,ep.read_text(),page);a=old.splitlines();b=fr.splitlines();ee=en.splitlines()
 for tag,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
  if tag in ('equal','delete') or j-i!=l-k:continue
  for oi,ni in zip(range(i,j),range(k,l)):
   key=f'{page}:{ni+1}'
   if key in OVERRIDES.get('lines',{}):continue
   t,err=project(a[oi],b[ni],elines[oi]);
   if not err:auto.append({'key':key,'old':a[oi],'fr':b[ni],'en':ee[ni]})
(OUT/'reports/motives_checker.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2));(OUT/'reports/motives_auto.json').write_text(json.dumps(auto,ensure_ascii=False,indent=2))
print('FAILURES',len(rows),'AUTO',len(auto))
for r in rows:print(r)
