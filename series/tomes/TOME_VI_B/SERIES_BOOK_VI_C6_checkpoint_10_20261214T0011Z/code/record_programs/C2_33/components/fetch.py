from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
import sys,hashlib,csv,json,urllib.request as web,re
out=Path('input/rescd');out.mkdir(exist_ok=True)
pin='0a67baefdb41dc2778c50d6d171ed2c46dfc882b'
repo='KokunoYumeto/grothendieck-derivateurs'
T=json.loads(Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else web.urlopen('https://api.github.com/repos/'+repo+'/git/trees/'+pin+'?recursive=1').read());assert T['sha']==pin
base='https://raw.githubusercontent.com/'+repo+'/'+pin+'/'
files={}
for i in T['tree']:
 path=i['path']
 if i['type']!='blob':continue
 pref='raw/pro_returns/8_RESIDUE/RESIDUE/'
 if path.startswith(pref) and path[len(pref):] in ('sections/C.tex','sections/D.tex','sections/D_root.tex','RESIDUE_results.csv','RESIDUE_report.md','RESIDUE_references.bib','sections/BC_agent_report.md','sections/BC_agent_results.json','code/BC/verify_counterexamples.py','code/BC/verification_output.json','code/root/finite_categories.py','code/root/verify_D.py','code/root/verify_coverings.py','code/root/D_output.json','code/root/coverings_output.json','tables/D_BISITE_B15.csv','sections/root_report.md'):files[path.split('/')[-1]]=(path,i['sha'])
def get(k):
 path,expected=files[k];url=base+path;f=out/k
 try:
  b=f.read_bytes() if f.exists() else __import__('subprocess').check_output(['curl','-fsSL','--retry','2',url]);assert hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()==expected
  if not f.exists():f.write_bytes(b)
  return k,url,expected,hashlib.sha256(b).hexdigest(),len(b),datetime.now(timezone.utc).isoformat()
 except Exception as e:return k,url,expected,str(e),0,datetime.now(timezone.utc).isoformat()
with ThreadPoolExecutor(max_workers=8) as pool:rows=list(pool.map(get,files))
with (Path(__file__).resolve().parent/'retrieval.tsv').open('w') as g:
 w=csv.writer(g,delimiter='\t');w.writerow(['key','url','git_blob','sha256_or_error','size','checked_at']);w.writerows(rows)
print(len(rows),'inputs. Missing',[(r[0],r[3]) for r in rows if not r[4]])
