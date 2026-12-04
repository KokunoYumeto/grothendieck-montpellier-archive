from pathlib import Path
import urllib.request,concurrent.futures,hashlib,json,subprocess
root=Path('sources_external/motives');f=Path('work/motives/source_receipts.json');records=json.loads(f.read_text())
extra=[('jannsen','Motives, numerical equivalence, and semi-simplicity','https://epub.uni-regensburg.de/26642/1/jannsen10.pdf','Theorem1, printed448-450'),('ziegler','Graded and filtered fiber functors on Tannakian categories','https://arxiv.org/pdf/1111.1981','Theorems4.13-4.14'),('mukai','Duality between D(X) and D(Xhat) with its application to Picard sheaves','https://www.math.kyoto-u.ac.jp/~mukai/paper/81FM.pdf','section1; Theorem2.2'),('deligneAH','Hodge cycles on abelian varieties','https://www.jmilne.org/math/Documents/Deligne82.pdf','Theorem2.11')]
def fetch(v):
 key,title,url,pages=v;p=root/(key+'.pdf')
 try:
  b=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=35).read()
  if not b.startswith(b'%PDF'):raise ValueError('not PDF')
  p.write_bytes(b)
  return {'key':key,'title':title,'url':url,'sha256':hashlib.sha256(b).hexdigest(),'pages_used':pages,'local_path':str(p.resolve()),'read_extent':'targeted passages pending read','status':'downloaded','bytes':len(b)}
 except Exception as e:return {'key':key,'title':title,'url':url,'pages_used':pages,'status':'failed','error':str(e)}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:new=list(pool.map(fetch,extra))
for x in new:
 records=[r for r in records if r['key']!=x['key']];records.append(x);print(x['key'],x['status'],x.get('error',''))
f.write_text(json.dumps(records,indent=2))
for p in root.glob('*.pdf'):
 subprocess.run(['pdftotext','-layout',str(p),str(p.with_suffix('.txt'))],capture_output=True)
