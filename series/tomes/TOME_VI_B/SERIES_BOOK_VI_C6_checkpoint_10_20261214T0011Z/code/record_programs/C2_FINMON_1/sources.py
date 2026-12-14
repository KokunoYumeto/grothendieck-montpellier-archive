"""FINMON source comparison, 2026-12-11. Run from workspace root.
GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C2, TOME_VI_B, blind31.
Fetch only the indicated Part C sources at the pinned commit. No source downloads retained.
"""
from pathlib import Path
from urllib.request import urlopen
import hashlib,re,csv,json,concurrent.futures,difflib,sys,time,datetime
pwd=Path(__file__).resolve().parent
read=lambda f: csv.DictReader(open('input/B/index/'+f+'.tsv'),delimiter='\t')
pkt={l.split('\t')[1]:l.split('\t')[0] for l in (pwd/'STATEMENTS.txt').read_text().splitlines() if l.startswith('B-')}
idx={r['eid']:r for r in read('ENTRIES_TOME') if r['eid'] in pkt}
def fromjson(k,j):
 d={}
 for i,line in enumerate(open('input/B/index/'+k+'.jsonl'),1):
  r=json.loads(line)
  if r[j] in pkt:d[r[j]]=(i,r)
 return d
lu=fromjson('LIBRARY_UNITS','id')
ag=fromjson('STACKS_INTEGRATION','eid')
rl={r['eid']:r for r in read('LIBRARY') if r['eid'] in pkt}
assert len(lu)==len(idx)==len(pkt)==21
def sha(d): return hashlib.sha256(d).hexdigest()
def norm(s):return re.sub(r'\s+','',str(s))
base=('https://raw.githubusercontent.com/KokunoYumeto/grothendieck-montpellier-archive/'
   'ae80d3c85be3f159306576e0911a4a28364ea0e0/raw/research_returns/'
   'FINMON_checkpoint_20_20261117T0241Z_unzipped/FINMON_work/sections/')
def get(path):
 for t in range(3):
  try:
   with urlopen(base+path,timeout=22) as f:return f.read()
  except Exception as e:
   fail=str(e)
   if '404' in fail: break
   time.sleep(1)
 print('FAILED',path,fail,flush=True)
 return b''
def excerpt(data,addr):
 n,a=addr.split('/')[-1].split(':')
 i,j=map(int,a.split('-'))
 return '\n'.join(data[n].decode().splitlines()[i-1:j])
def diff(a,b):
 return ' '.join(d for d in difflib.ndiff(a.split(),b.split()) if d[0] in '+-')[:340]
if __name__=='__main__':
 print(datetime.datetime.now(datetime.timezone.utc).isoformat())
 files=sorted({r['proof_at'].split('/')[-1].split(':')[0] for r in idx.values()})
 with concurrent.futures.ThreadPoolExecutor(5) as pool:data=dict(zip(files,pool.map(get,files)))
 rows=[]
 for eid,r in idx.items():
  line,u=lu[eid];al,a=ag.get(eid,('',{}))
  f=r['proof_at'].split('/')[-1].split(':')[0]
  st=excerpt(data,r['statement_at']);pr=excerpt(data,r['proof_at'])
  cp=re.sub(r'^\\begin\{proof\}(\[[^\]]*\])?|\\end\{proof\}$','',pr.strip()).strip()
  isame=norm(st)==norm(r['text']);lsame=norm(cp)==norm(u['proof'])
  print(pkt[eid],f,isame,lsame,al,norm(cp)==norm(a.get('proof')) if a else '-')
  if not lsame: print('L',diff(cp,u['proof']))
  if not isame: print('I',diff(st,r['text']))
  if a and norm(cp)!=norm(a['proof']):print('AG',diff(cp,a['proof']))
  rows.append({'row_id':pkt[eid],'eid':eid,'statement_at':r['statement_at'],'proof_at':r['proof_at'],
  'url':base+f,'source_sha256':sha(data[f]) if data[f] else '',
  'index_statement_matches_ignoring_whitespace':isame,'library_line':line,'library_model':u['model'],
  'library_record_date':u['date'],'library_run':u['run'],'library_proof_matches_ignoring_whitespace':lsame,
  'proof_sha256_LU':sha(u['proof'].encode()),'integration_line':al,'integration_id':a.get('id',''),
  'integrated_locators':' | '.join(p['locator'] for p in a.get('source',[])),
  'library_number':rl[eid]['library_number'],'library_url':rl[eid]['url']})
 if all(data.values()):
  with open(pwd/'RECEIPTS.tsv','w') as o:
   w=csv.DictWriter(o,list(rows[0]),delimiter='\t',lineterminator='\n')
   w.writeheader(); w.writerows(rows)
