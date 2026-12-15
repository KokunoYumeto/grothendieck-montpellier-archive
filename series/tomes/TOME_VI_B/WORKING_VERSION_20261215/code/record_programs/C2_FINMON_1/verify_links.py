"""Verify result numbers, pointers and anchors by reading their actual public pages, 2026-12-11."""
import csv,sys,concurrent.futures,hashlib,re,datetime
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urljoin
import html
def unit(p,f):
 part=p.partition('id="'+f+'"')
 return part[2].partition('</section>')[0]
def visible(p): return html.unescape(' '.join(re.sub('<[^>]*>',' ',p).split()))
D=Path(__file__).resolve().parent
data=list(csv.DictReader(open(D/'EXTENDED.tsv'),delimiter='\t'))
def get(link):
 for _ in range(2):
  try:
   d=urlopen(link,timeout=22).read()
   return hashlib.sha256(d).hexdigest(),d.decode()
  except Exception as e:fail=str(e)
 raise RuntimeError(link+' '+fail)
links=sorted({r['library_url'].split('#')[0] for r in data})
with concurrent.futures.ThreadPoolExecutor(4) as pool:
 pages=dict(zip(links,pool.map(get,links)))
rows=[]
for r in data:
 url=r['library_url']
 s,f=url.split('#')
 h,page=pages[s]
 u=unit(page,f)
 if not u:print('MISSING',r['row_id'],f);continue
 ptr=''
 if not r['library_number']:
  l={'href':u.split('href="')[1].split('"')[0]}
  print(r['row_id'],visible(u)[:145],l['href'])
  ptr=h;url=urljoin(s,l['href'])
  s,f=url.split('#')
  h,page=get(s)
  u=unit(page,f)
  print(url,visible(u)[:680])
 if any(t in visible(u).split('Proof.')[0][:490] for t in ['Found in the cleanup','Fault','A gap','Warning','Found during']):
  print(r['row_id'],visible(u)[:460])
 label=visible(u.split('<h3>')[1].split('</h3>')[0])
 number=label.split()[0]
 if r['library_number']:assert number==r['library_number']
 rows.append(dict(row_id=r['row_id'],eid=r['eid'],library_number=number,library_url=url,page_sha256=h,redirect_page_sha256=ptr,heading=label))
with open(D/'LIBRARY_VERIFIED.tsv','w') as o:
 w=csv.DictWriter(o,list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
print(datetime.datetime.now(datetime.timezone.utc).isoformat(),len(rows),'checked')
