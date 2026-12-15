from pathlib import Path
import re,json,hashlib,datetime
from collections import Counter
H=Path('/tmp/SERIES_BOOK_VI');B=Path(__file__).resolve().parents[1];S=H/'source_b';V=B/'records/exactness22'
pat=[r'predimension',r'affine[\s~-]+equali[sz]er',r'quasi[\s~-]*filtered',r'five (?:support|arrows|edges|triples)',r'long amalgam',r'nonexact colimits',r'sparse (?:ordered |three.uniform )?hypergraphs',r'least (?:finite |strong )?support']
rx=[re.compile(p,re.I) for p in pat]
report={}
for n in ['field','library','our_papers','ours','draft']:
 count=Counter();matches=[]
 for p in sorted((S/n).rglob('*')):
  if not p.is_file() or p.suffix.lower() not in ['.tex','.txt','.md','.rst']:continue
  data=p.read_bytes();s=data.decode('utf-8','replace')
  count['files']+=1;count['bytes']+=len(data)
  hits={z.pattern:[s.count('\n',0,m.start())+1 for m in z.finditer(s)] for z in rx}
  hits={k:v for k,v in hits.items() if v}
  if hits:matches.append(dict(rel=str(p.relative_to(S)),sha256=hashlib.sha256(data).hexdigest(),lines=hits))
 report[n]=dict(counts=dict(count),matches=matches)
 print(n,count,len(matches))
(V/'lexical.json').write_text(json.dumps(dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),patterns=pat,report=report),indent=2)+'\n')

