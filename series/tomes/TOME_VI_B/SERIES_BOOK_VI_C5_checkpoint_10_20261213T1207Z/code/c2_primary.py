from c2_stage import *
from concurrent.futures import ThreadPoolExecutor
import subprocess
D=Path('input/primary');D.mkdir(exist_ok=True)
urls={}
for entry in (s/'extra.bib').read_text().split('@')[1:]:
 k=entry.split('{')[1].split(',')[0];u=re.search(r'url=\{([^}]+)\}',entry)
 if not u or k=='Stacks45':continue
 url=u[1].replace('arxiv.org/abs/','arxiv.org/pdf/')
 if 'numdam.org' in url and url.endswith('/'):url=url[:-1]+'.pdf'
 urls[k]=url
urls['MalSA42']='https://arxiv.org/pdf/1101.4144'
def fetch(pair):
 k,url=pair
 f=D/(k+'.pdf');p=D/(k+'.txt')
 if not p.exists():
  a=subprocess.run(['curl','-fsSL','--max-time','50',url,'-o',str(f)],capture_output=True)
  if a.returncode:return dict(key=k,url=url,status=a.stderr.decode().strip(),sha256='')
  if not f.read_bytes()[:8].startswith(b'%PDF'):return dict(key=k,url=url,status='other media',sha256='')
  subprocess.run(['pdftotext','-layout',str(f),str(p)],capture_output=True,check=True)
 return dict(key=k,url=url,status='PDF retrieved',sha256=digest(f))
with ThreadPoolExecutor(6)as ex:
 t=list(ex.map(fetch,urls.items()))
write(s/'primary.tsv',t)
print([x['key'] for x in t if not x['sha256']])
