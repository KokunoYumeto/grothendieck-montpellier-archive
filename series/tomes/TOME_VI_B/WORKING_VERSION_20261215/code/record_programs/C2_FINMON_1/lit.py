"""Read relevant primary files in memory only. Raw source texts are never written.
GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C2, TOME_VI_B, blind31.
"""
from pathlib import Path
from urllib.request import urlopen
import re,sys,subprocess,concurrent.futures,hashlib
P=Path(__file__).resolve().parent
base=('https://raw.githubusercontent.com/KokunoYumeto/grothendieck-montpellier-archive/'
 'ae80d3c85be3f159306576e0911a4a28364ea0e0/raw/research_returns/'
 'FINMON_checkpoint_20_20261117T0241Z_unzipped/FINMON_work/')
sources={'E':'https://arxiv.org/pdf/1706.01488','S':'https://arxiv.org/pdf/2502.05276v2',
 'B':'https://arxiv.org/pdf/2610.38760v1','K':'https://arxiv.org/pdf/math/0605536',
 'F':base+'FINMON_paper.pdf','B2':'https://borowiecki.dev/pdf/2610.38760',
 'CL':'https://arxiv.org/pdf/2009.05017', 'DI':'https://arxiv.org/pdf/1102.2577', 'CF':'https://arxiv.org/pdf/2611.09718v1'}
def load(key):
 url=sources[key]
 try:
  d=urlopen(url,timeout=22).read()
  pages=subprocess.run(['pdftotext','-','-'],input=d,capture_output=True,check=True).stdout.decode().split('\f')
  return key,hashlib.sha256(d).hexdigest(),pages
 except Exception as e:return key,str(e),[]
def scan(keys,rg):
 for key,sha,pgs in concurrent.futures.ThreadPoolExecutor(4).map(load,keys):
  if not pgs:print(key,sha);continue
  print(key,sha,' '.join(pgs[0].split())[:118])
  for i,s in enumerate(pgs):
   for l in s.splitlines():
    if re.search(rg,l,flags=re.I):print(i+1,l[:190])
if __name__=='__main__':
 scan(sys.argv[1].split(','),sys.argv[2])
