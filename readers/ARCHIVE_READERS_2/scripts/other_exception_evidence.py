import sys,json,re,collections,csv
from pathlib import Path
R=Path('archive_work');O=Path('final_work');sys.path.insert(0,str(R/'tools'));import check_pages as c
fails=json.loads((O/'reports/other_check_fails.json').read_text());rows=[];summary={}
for p,fail in fails.items():
 fr=(R/'french'/p.split('_')[0]/(p+'.tex')).read_text();en=(O/'english_new'/p.split('_')[0]/(p+'.tex')).read_text();f=c.clean(fr);e=c.clean(en);fd=c.masked(f)-c.masked(e);ed=c.masked(e)-c.masked(f);data=[]
 for lang,t,d in [('FR',f,fd),('EN',e,ed)]:
  for m in c.MATH.finditer(t):
   key=c.drop_words(re.sub(r'\s+','',m[0]))
   if d[key]:
    start=t[:m.start()].count('\n')+1;end=start+m[0].count('\n');rows.append([p,lang,start,end,key]);data.append([lang,start,end,key]);d[key]-=1
 summary[p]=data
with (O/'reports/other_CHECK_EXCEPTION_EVIDENCE.tsv').open('w') as f:w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['page','language','start_line','end_line','checker_masked_span']);w.writerows(rows)
(O/'reports/other_exception_evidence.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
for p,data in summary.items():
 print(p)
 for lang,a,b,key in data:print(lang,str(a)+'-'+str(b),key[:125])
