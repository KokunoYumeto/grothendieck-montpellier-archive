from urllib.request import Request,urlopen
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json
base=Path('working/web')
pairs=[('grhtree','lsernau/grh-lean','grh'),('recovery','KokunoYumeto/grothendieck-montpellier-archive','research'),('wbregistry','KokunoYumeto/mathematics-workbenches','registry'),('workbenches','KokunoYumeto/mathematics-workbenches','works'),('publicrepos','KokunoYumeto','@'),('LMnotes','KokunoYumeto/grothendieck-longue-marche','notes')]
def go(item):
 k,r,d=item;u=f'https://api.github.com/repos/{r}/contents/{d}' if d!='@' else f'https://api.github.com/users/{r}/repos?per_page=100'
 try:
  data=urlopen(Request(u,headers={'User-Agent':'book-source-verification'}),timeout=12).read();(base/(k+'.json')).write_bytes(data)
  print(k,', '.join(x['name'] for x in json.loads(data))[:7400],flush=True)
 except Exception as e:print(k,str(e),flush=True)
with ThreadPoolExecutor(6) as pool:list(pool.map(go,pairs))
