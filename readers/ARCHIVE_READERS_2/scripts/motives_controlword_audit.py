"""Independent exact TeX control-word audit, including all editorial wrappers."""
import json,csv,hashlib,collections,re
from pathlib import Path
from motives_update import controlwords,SRC,OUT
rows=[];pagecounts=[]
for p in sorted((OUT/'reports/motives_drafts').rglob('*.tex')):
 rel=p.relative_to(OUT/'reports/motives_drafts');fr=(SRC/'french'/rel).read_text();en=p.read_text();f=fr.splitlines();e=en.splitlines()
 assert len(f)==len(e),(p,len(f),len(e))
 pagecounts.append({'page':p.stem,'physical_lines':len(f),'French_control_words':sum(controlwords(fr).values()),'English_control_words':sum(controlwords(en).values())})
 for n,(a,b) in enumerate(zip(f,e),1):
  ca,cb=controlwords(a),controlwords(b)
  if ca!=cb:rows.append({'page':p.stem,'line':n,'French missing in English':dict(ca-cb),'English extra':dict(cb-ca),'French':a,'English':b})
path=OUT/'reports/motives_CONTROLWORD_CANDIDATES.json'
path.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(OUT/'reports/motives_CONTROLWORD_PAGE_COUNTS.json').write_text(json.dumps(pagecounts,ensure_ascii=False,indent=2)+'\n')
print('Compared',len(pagecounts),'pages;',sum(x['physical_lines'] for x in pagecounts),'physical lines;',len(rows),'candidate lines')
for x in rows:
 print(x['page']+':'+str(x['line']),x['French missing in English'],x['English extra'])
if __name__=='__main__':pass
