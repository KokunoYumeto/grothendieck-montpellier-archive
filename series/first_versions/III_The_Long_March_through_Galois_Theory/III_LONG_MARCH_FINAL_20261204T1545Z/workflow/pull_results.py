from pathlib import Path
import csv, json,re,urllib.request,concurrent.futures,hashlib
from html.parser import HTMLParser
root=Path(__file__).resolve().parents[1]
base=root/'working/web/result-pages'
base.mkdir(exist_ok=True)
tree=json.loads((root/'working/web/tree-results-library.json').read_text())
rows=list(csv.DictReader((root/'source/index/ANCHORS_III.tsv').open(),delimiter='\t'))
ch={v['lib_no'].split('.')[0] for v in rows if re.match(r'^[0-9]+[.]',v['lib_no'])}
pages=[t['path'] for t in tree['tree'] if t['path'].endswith('/index.html') and re.match(r'c/[0-9]+/',t['path']) and str(int(t['path'].split('/')[1])) in ch]
class T(HTMLParser):
 def __init__(self):super().__init__();self.parts=[]
 def handle_data(self,d):
  if d.strip():self.parts.append(d.strip())
def get(name):
 u=f'https://raw.githubusercontent.com/KokunoYumeto/results-library/{tree["sha"]}/{name}';n=name.replace('/','_');f=base/n
 for _ in range(3):
  try:
   data=f.read_bytes() if f.exists() else urllib.request.urlopen(u,timeout=14).read()
   f.write_bytes(data);h=T();h.feed(data.decode());f.with_suffix('.txt').write_text('\n'.join(h.parts));return name,u,hashlib.sha256(data).hexdigest()
  except Exception as e:last=e
 return name,u,str(last)
with concurrent.futures.ThreadPoolExecutor(8) as p:ret=list(p.map(get,pages))
with (root/'deliver/planning/result-pages-retrieved.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['page','address','sha256_or_error']);w.writerows(ret)
print('chapters',ch,'pages',len(ret),flush=True)
